#!/usr/bin/env python3
"""Rebuild leak-sites.csv and the list in README.md. Standard library only.

The data comes from RansomLook (https://www.ransomlook.io), which visits the sites over
Tor and publishes the result under CC BY 4.0. RansomLook counts every page that loads as
active, including error pages and seizure notices, so those are filtered out here.
"""

from __future__ import annotations

import base64
import csv
import hashlib
import io
import os
import re
import sys
import time
import urllib.request
from datetime import date, datetime, timedelta, timezone
from itertools import groupby
from pathlib import Path
from typing import NoReturn
from urllib.parse import quote, urlsplit

ROOT = Path(__file__).resolve().parent
README = ROOT / "README.md"
CSV_FILE = ROOT / "leak-sites.csv"
FIELDS = ["group", "url", "online", "last_seen"]

RANSOMLOOK = "https://www.ransomlook.io"
USER_AGENT = "ransomware-groups/2 (+https://github.com/haxdoggy/ransomware-groups)"
PAUSE = 1.0  # seconds between requests, to go easy on RansomLook
RETRIES = (10, 60)  # seconds to wait before trying again

KEEP_DAYS = 7  # a site stays on the list this long after it last answered
MIN_SITES = 50  # fewer than this means that something is wrong with the source
MAX_IN_README = 5  # addresses shown per group in the README, the CSV has them all

SAFE_URL = re.compile(r"https?://[a-z0-9.-]+(:\d+)?([/?#][\w.~%!$&'()*+,;=:@/?#-]*)?", re.ASCII)
BROKEN_PAGE = re.compile(
    r"^\W*(error\W*)?[45]\d\d\b"
    r"|(site|domain|server|service)\b.*\bseized\b"
    r"|\b(not found|forbidden|access denied|bad gateway|gateway time-?out)\b"
    r"|welcome to nginx|\bdefault page\b|\bmaintenance\b",
    re.IGNORECASE,
)

Row = dict[str, str]


def main() -> None:
    oldest = datetime.now(timezone.utc).date() - timedelta(days=KEEP_DAYS)
    before = read_previous()
    try:
        sites = collect(oldest, before)
    except (OSError, ValueError) as error:
        fail(f"Could not fetch the list from RansomLook: {error}")
    if len(sites) < max(MIN_SITES, len(before) // 2):
        fail(f"Only {len(sites)} sites found, {len(before)} last time. Keeping the old list.")

    with CSV_FILE.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(sites)
    update_readme(sites)
    print(f"{len(sites)} leak sites, {len(before)} last time")


def collect(oldest: date, before: list[Row]) -> list[Row]:
    """Fetch the working leak sites, at most one address per group and onion host."""
    everything = fetch_csv("/groups.csv?status=all", "Name")
    names = sorted({row["Name"] for row in everything if is_working(row, oldest)})

    sites: list[Row] = []
    failed = 0
    for name in names:
        time.sleep(PAUSE)
        group = clean(name)
        try:
            # Only the list for a single group says what kind of site each address is.
            rows = fetch_csv(f"/group/{quote(name, safe='')}/urls.csv?status=all", "Type")
        except (OSError, ValueError) as error:
            warn(f"Keeping the old entries for {name}: {error}")
            sites += [row for row in before if row["group"] == group]
            failed += 1
            continue

        by_host: dict[str, list[Row]] = {}
        for row in rows:
            if row["Type"] == "DLS" and is_working(row, oldest):
                by_host.setdefault(host_of(row["URL"]), []).append(row)
        for same_host in by_host.values():
            sites.append(
                {
                    "group": group,
                    "url": min((tidy(row["URL"]) for row in same_host), key=lambda u: (len(u), u)),
                    "online": str(any(row["Status"] == "active" for row in same_host)).lower(),
                    "last_seen": max(row["Date"] for row in same_host),
                }
            )
    if failed > len(names) // 10:
        fail(f"{failed} of {len(names)} groups could not be fetched. Keeping the old list.")
    return sorted(sites, key=lambda row: (row["group"].casefold(), row["group"], row["url"]))


def fetch_csv(path: str, column: str) -> list[Row]:
    """Fetch a CSV from RansomLook that has the usual columns and the given one."""
    request = urllib.request.Request(RANSOMLOOK + path, headers={"User-Agent": USER_AGENT})
    for wait in (*RETRIES, None):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                text = response.read().decode("utf-8")
            break
        except OSError:
            if wait is None:
                raise
            time.sleep(wait)

    reader = csv.DictReader(io.StringIO(text), restval="")
    if not {column, "URL", "Status", "Date", "PageTitle"} <= set(reader.fieldnames or []):
        raise ValueError(f"{path} did not return the expected CSV")
    return list(reader)


def is_working(row: Row, oldest: date) -> bool:
    """True if a real page was recently served from a valid onion address."""
    try:
        last_seen = date.fromisoformat(row["Date"])
    except ValueError:  # "Never"
        return False
    return (
        last_seen >= oldest
        and is_onion_v3(host_of(row["URL"]))
        and SAFE_URL.fullmatch(tidy(row["URL"])) is not None
        and not BROKEN_PAGE.search(row["PageTitle"])
    )


def is_onion_v3(host: str) -> bool:
    """True if host is a v3 onion address with a correct checksum."""
    match = re.fullmatch(r"(?:[a-z0-9-]+\.)*([a-z2-7]{56})\.onion", host)
    if not match:
        return False
    raw = base64.b32decode(match[1].upper())
    key, checksum, version = raw[:32], raw[32:34], raw[34:]
    digest = hashlib.sha3_256(b".onion checksum" + key + version).digest()
    return version == b"\x03" and checksum == digest[:2]


def host_of(url: str) -> str:
    try:
        return urlsplit(url.strip()).hostname or ""
    except ValueError:
        return ""


def tidy(url: str) -> str:
    """Write the address the same way every time: lower case host, always a path."""
    parts = urlsplit(url.strip())
    return parts._replace(netloc=parts.netloc.lower(), path=parts.path or "/").geturl()


def clean(name: str) -> str:
    """Keep a name on one line and stop Excel from reading it as a formula."""
    return " ".join(name.split()).lstrip("=+-@ ")


def update_readme(sites: list[Row]) -> None:
    text = README.read_text(encoding="utf-8")
    block = re.compile(r"(<!-- list:start -->\n).*(<!-- list:end -->)", re.DOTALL)
    text, replaced = block.subn(lambda match: match[1] + render(sites) + match[2], text)
    if replaced != 1:
        fail("README.md must have one <!-- list:start --> and one <!-- list:end -->.")
    README.write_text(text, encoding="utf-8", newline="\n")


def render(sites: list[Row]) -> str:
    table = []
    for group, rows in groupby(sites, key=lambda row: row["group"]):
        # Newest first, so that the addresses most likely to work are the ones shown.
        newest = sorted(rows, key=lambda row: row["last_seen"], reverse=True)
        addresses = [f"`{row['url']}`" for row in newest[:MAX_IN_README]]
        if len(newest) > MAX_IN_README:
            more = len(newest) - MAX_IN_README
            addresses.append(f"and {more} more in [leak-sites.csv](leak-sites.csv)")
        link = f"[{escape(group)}]({RANSOMLOOK}/group/{quote(group, safe='')})"
        table.append(f"| {link} | {newest[0]['last_seen']} | {'<br>'.join(addresses)} |\n")

    updated = max(row["last_seen"] for row in sites)
    return (
        f"{len(sites)} leak sites from {len(table)} groups, updated {updated}.\n\n"
        "| Group | Last seen | Leak site |\n"
        "| --- | --- | --- |\n" + "".join(table)
    )


def escape(text: str) -> str:
    """Show the text as it is in Markdown."""
    return re.sub(r"([\\`*_{}\[\]<>|~#])", r"\\\1", text)


def warn(message: str) -> None:
    print(annotate("warning", message), file=sys.stderr)


def fail(message: str) -> NoReturn:
    print(annotate("error", message), file=sys.stderr)
    sys.exit(1)


def annotate(level: str, message: str) -> str:
    """On GitHub Actions, also show the message on the page of the run."""
    if os.environ.get("GITHUB_ACTIONS") != "true":
        return message
    for char, code in (("%", "%25"), ("\r", "%0D"), ("\n", "%0A")):
        message = message.replace(char, code)
    return f"::{level}::{message}"


def read_previous() -> list[Row]:
    if not CSV_FILE.exists():
        return []
    with CSV_FILE.open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


if __name__ == "__main__":
    main()
