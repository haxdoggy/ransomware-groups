# Ransomware groups

Ransomware and data extortion groups with their leak sites on Tor, for threat intelligence research.

The [list](#leak-sites) is rebuilt every day. A site is only included if it has answered in the last 7 days, so dead links drop out by themselves and come back if the site does.

## How it works

The data comes from [RansomLook](https://www.ransomlook.io/), which visits the sites over Tor. [update.py](update.py) fetches their list every day and keeps an address if:

- RansomLook lists it as a leak site, not as a chat, an admin panel or a file server
- it is a valid v3 onion address
- it has answered in the last 7 days
- it shows a real page, not an error message or a seizure notice

For victims, statistics and more about each group, see [RansomLook](https://www.ransomlook.io/recent) and [ransomware.live](https://www.ransomware.live/).

## Use the list in your own tools

The same list is available as a CSV file, with one row per site:

```text
https://raw.githubusercontent.com/haxdoggy/ransomware-groups/main/leak-sites.csv
```

| Column | Content |
| --- | --- |
| `group` | Name of the group, as written by RansomLook |
| `url` | Address of the leak site |
| `online` | `true` if the site answered at the last check, otherwise `false` |
| `last_seen` | Date when the site last answered |

## Disclaimer

This content is provided solely for security researchers, IT professionals, and those interested in cybersecurity education. Its purpose is to raise awareness of ransomware threats and to help users understand, defend against, and mitigate such risks.

**Please note:**

- The sites contain stolen data. Downloading or sharing it may be illegal.
- Illegal activities, including the deployment or distribution of ransomware, are criminal offenses and carry severe legal penalties.
- This repository does not condone hacking or unauthorized access but aims to offer educational insights into cybersecurity threats.
- By proceeding, you agree to use this information responsibly and in accordance with all applicable laws.

## Leak sites

The addresses are not clickable, so that nobody opens one by mistake.

<!-- list:start -->
The list is added the first time update.py runs.
<!-- list:end -->

## Version 1

The first version of this list was written by hand and also had contact details for some groups. It is kept under the tag [v1](https://github.com/haxdoggy/ransomware-groups/tree/v1) and is no longer updated.

## License

This list is licensed under [CC BY 4.0](LICENSE). It is based on data from [RansomLook](https://www.ransomlook.io/), which is also licensed under CC BY 4.0 and has been filtered as described above.
