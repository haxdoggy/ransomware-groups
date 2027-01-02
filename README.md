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
185 leak sites from 155 groups, updated 2027-01-02.

| Group | Last seen | Leak site |
| --- | --- | --- |
| [2027 dataleaks](https://www.ransomlook.io/group/2027%20dataleaks) | 2027-01-02 | `http://io5eso7g5lblpq5jq5qyfsqvt45s7t3hsvw2k3wj7rm6ftekn6fadgqd.onion/` |
| [3am](https://www.ransomlook.io/group/3am) | 2027-01-02 | `http://threeamkelxicjsaf2czjyz2lc4q3ngqkxhhlexyfcp2o6raw4rphyad.onion/` |
| [abyss-data](https://www.ransomlook.io/group/abyss-data) | 2027-01-02 | `http://3ev4metjirohtdpshsqlkrqcmxq6zu3d7obrdhglpy5jpbr7whmlfgqd.onion/` |
| [ailock](https://www.ransomlook.io/group/ailock) | 2027-01-02 | `http://dhnsppqjaaa22lsqxl2tfhji4ca43743kubltnodvsft3hkvai77p6ad.onion/` |
| [alduin](https://www.ransomlook.io/group/alduin) | 2027-01-02 | `http://lamz34cyea25fkfqhn5533gg4ghmf2jwardzhwb4qs453syjy46o3xyd.onion/` |
| [ammit](https://www.ransomlook.io/group/ammit) | 2027-01-02 | `http://ammitrdsqwbiql5ac2gcvgfrliwnt5tvdlorymzhiumdhspdlkm2bgyd.onion/` |
| [anubis](https://www.ransomlook.io/group/anubis) | 2027-01-02 | `http://anubisyfkh5rixydjpoo3jqucauajz2juybrbtuglcppjj2y3eg3y6ad.onion/`<br>`http://om6q4a6cyipxvt7ioudxt24cw4oqu4yodmqzl25mqd2hgllymrgu4aqd.onion/` |
| [aoqin leaks](https://www.ransomlook.io/group/aoqin%20leaks) | 2027-01-02 | `http://aoqinwwrizxbrwm3qb6l4jzgujgmcetp4jaug7fqylbf3xcwqwzvbuid.onion/` |
| [arachna leak](https://www.ransomlook.io/group/arachna%20leak) | 2027-01-01 | `http://ptyctpveqfevlukjw4hpdh6nb5oiemq6ek6tuuvxbtrfghvuutvscsid.onion/` |
| [arcus media](https://www.ransomlook.io/group/arcus%20media) | 2027-01-02 | `http://arcuufpr5xxbbkin4mlidt7itmr6znlppk63jbtkeguuhszmc5g7qdyd.onion/` |
| [atlas](https://www.ransomlook.io/group/atlas) | 2027-01-02 | `http://el662ez353zjlys34q4bexmqmflu2j67cpucwh523ghap6am6jwfdxad.onion/` |
| [aurora](https://www.ransomlook.io/group/aurora) | 2027-01-02 | `http://u6lieui2dakbctcjea2bz4r4q32r7t36nwljovqbv7mxs6o2smgxixid.onion/` |
| [azur group](https://www.ransomlook.io/group/azur%20group) | 2027-01-02 | `http://azurir2zeebfxsc7qh6scodaywvjlwkxft4tsfefybhxwoglhp5poiqd.onion/` |
| [barracuda](https://www.ransomlook.io/group/barracuda) | 2027-01-02 | `http://uvm6hk4wwstfddja5z5htgtlehmfyflffijz6iozsuqyacyibzxefkqd.onion/` |
| [bavacai](https://www.ransomlook.io/group/bavacai) | 2027-01-02 | `http://t33zoj4qwv455fog7qnb2azi5xcdxkixughmmduzbw2rtdgryqfbh6id.onion/` |
| [black nevas](https://www.ransomlook.io/group/black%20nevas) | 2027-01-02 | `http://ctyfftrjgtwdjzlgqh4avbd35sqrs6tde4oyam2ufbjch6oqpqtkdtid.onion/` |
| [black x](https://www.ransomlook.io/group/black%20x) | 2027-01-02 | `http://blackxppq2jvqyg4slyg3sbszv7ib2avaaycvhff5qipgdoepqi57xyd.onion/` |
| [blackledger](https://www.ransomlook.io/group/blackledger) | 2027-01-02 | `http://5i66o7lcfuwxus66qz2vsxuovf33qym3gds65iu75cjyzstz7uqj5rqd.onion/` |
| [blacklocks](https://www.ransomlook.io/group/blacklocks) | 2027-01-02 | `http://ybvjht7qcuhcml4pjcs7fgk57tzysplqtfq4i7yrwc6vjilin2dt2qad.onion/` |
| [blackout](https://www.ransomlook.io/group/blackout) | 2027-01-02 | `http://black3gnkizshuynieigw6ejgpblb53mpasftzd6pydqpmq2vn2xf6yd.onion/` |
| [bluewhale](https://www.ransomlook.io/group/bluewhale) | 2027-01-02 | `http://bluewh6bk2qt6wjib7qxdtplhgbwbi3p7cgofwnshfl5xo3xgwgstrid.onion/` |
| [booba team](https://www.ransomlook.io/group/booba%20team) | 2027-01-02 | `http://7t3zi3e7ki6iseun77ofqtr6wmbpgnpc2ada6gstcxp54lw6q2zb7jad.onion/` |
| [brain cipher](https://www.ransomlook.io/group/brain%20cipher) | 2027-01-02 | `http://vkvsgl7lhipjirmz6j5ubp3w3bwvxgcdbpi3fsbqngfynetqtw4w5hyd.onion/` |
| [bravox](https://www.ransomlook.io/group/bravox) | 2027-01-02 | `http://bravoxxtrmqeeevhl7gdh2yzvlrjxajr66d33c7ozosrccx4cz7cepad.onion/`<br>`http://bravoxxwcfz5qk43ychgveprpd5mw5hvxfs4a2uz2okx7mumiht4fzyd.onion/` |
| [cipherwolf](https://www.ransomlook.io/group/cipherwolf) | 2027-01-01 | `http://b63zgpxrwqttrr6ti3jvvezqdzahuirkkjuundu26gz4krtrrkncqjad.onion/` |
| [climax](https://www.ransomlook.io/group/climax) | 2027-01-02 | `http://climaxf4srk4qzr5g7smfodx6q5ocpiwmls5qujfl7g3j33us4cksdad.onion/` |
| [clop](https://www.ransomlook.io/group/clop) | 2027-01-02 | `http://clopofffr7tth6hsvxx3cys4qkshrbbiitnxfwts6hj64mtnaovjieyd.onion/`<br>`http://santat7kpllt6iyvqbr7q4amdv6dzrh6paatvyrzl7ry3zm72zigf4ad.onion/` |
| [cmd organization](https://www.ransomlook.io/group/cmd%20organization) | 2027-01-02 | `http://cmdnkiqjije2tllr3biee2sjgj3i4robg2cbtilbnytdhh2wy3syrlyd.onion/` |
| [contfr](https://www.ransomlook.io/group/contfr) | 2027-01-02 | `http://zprxx7sfc26rufggreanowmme5qqouqegr2efnko6erycquwvpq5egid.onion/` |
| [cry0](https://www.ransomlook.io/group/cry0) | 2027-01-02 | `http://cryoblogedawivdcknyd4jsjxkrx3xrqqltxla6wwjjnzm3f3jaxjzqd.onion/` |
| [crypto24](https://www.ransomlook.io/group/crypto24) | 2027-01-02 | `http://j5o5y2feotmhvr7cbcp2j2ewayv5mn5zenl3joqwx67gtfchhezjznad.onion/` |
| [cuckleaks](https://www.ransomlook.io/group/cuckleaks) | 2027-01-02 | `http://sdc3xmlcg3ujxmfgfsora3bm2z7ofjmyj37eeao3mbzgvepcpcnp3cad.onion/` |
| [daixin](https://www.ransomlook.io/group/daixin) | 2027-01-02 | `http://7ukmkdtyxdkdivtjad57klqnd3kdsmq6tp45rrsxqnu76zzv3jvitlqd.onion/` |
| [dark project](https://www.ransomlook.io/group/dark%20project) | 2027-01-02 | `http://darkprn3d3udnhpuxknsrhft3376lrz5tenhgkrxge5hxqe46pkbrwid.onion/` |
| [datakeeper](https://www.ransomlook.io/group/datakeeper) | 2027-01-02 | `http://dc4nwiijwiffwztwzj5fngmcoppedrxg4jqj2tq67ontbini6qmlguid.onion/` |
| [deadlock](https://www.ransomlook.io/group/deadlock) | 2027-01-02 | `http://deadblogdbdu5wprek7wa2o4ce7rnt6u6ntqeud3hzjjcveosgpsqqqd.onion/` |
| [direwolf](https://www.ransomlook.io/group/direwolf) | 2027-01-02 | `http://direwolfcdkv5whaz2spehizdg22jsuf5aeje4asmetpbt6ri4jnd4qd.onion/` |
| [doommageddon](https://www.ransomlook.io/group/doommageddon) | 2027-01-02 | `http://iacjvmxjb2ivqkxxzmde4w6g53gn6ym7c3g6mfifvejyhqtp4wrkypyd.onion/` |
| [eclipse](https://www.ransomlook.io/group/eclipse) | 2027-01-02 | `http://eclipse4g5kxfwsvpu4qx5sdcnrji6gxl5gt67bucjlgt35g7akvjoid.onion/`<br>`http://yecdjimqiaekprxza6wkqecma4bwt757qiyfjngsaxg7rkjv4xukpwad.onion/` |
| [emperador](https://www.ransomlook.io/group/emperador) | 2027-01-02 | `http://emprdr4p7iwlhpky33tswt3k2qdeljyjcdpoysabudmmrz4z32laexad.onion/` |
| [endzone](https://www.ransomlook.io/group/endzone) | 2027-01-02 | `http://endzonezgz3sqzmtqg4acp4z7ao7xc6vunfhezjsnfqrm2ksudsredyd.onion/` |
| [eraleign (apt73)](https://www.ransomlook.io/group/eraleign%20%28apt73%29) | 2027-01-02 | `http://bashe4aec32kr6zbifwd5x6xgjsmhg4tbowrbx4pneqhc5mqooyifpid.onion/`<br>`http://basheqtvzqwz4vp6ks5lm2ocq7i6tozqgf6vjcasj4ezmsy4bkpshhyd.onion/`<br>`http://basherq53eniermxovo3bkduw5qqq5bkqcml3qictfmamgvmzovykyqd.onion/`<br>`http://basherykagbxoaiaxkgqhmhd5gbmedwb3di4ig3ouovziagosv4n77qd.onion/`<br>`http://bashete63b3gcijfofpw6fmn3rwnmyi5aclp55n6awcfbexivexbhyad.onion/`<br>and 1 more in [leak-sites.csv](leak-sites.csv) |
| [everest](https://www.ransomlook.io/group/everest) | 2027-01-02 | `http://everestndkvzcibcje2cqxhre2hmmybl3rn2gwzwsblz7gx6uryn5rad.onion/` |
| [everstake](https://www.ransomlook.io/group/everstake) | 2027-01-02 | `http://everstakewfma6sxdpshoq4ebtnqamsxnajrtzu2cflai77kfup5kzyd.onion/` |
| [exfs team](https://www.ransomlook.io/group/exfs%20team) | 2026-12-27 | `http://fqn2t3mjt62j3sofi6rzyr7nxi6suckn64jcnijpytrkjrucqi2vx7qd.onion/` |
| [exitium](https://www.ransomlook.io/group/exitium) | 2027-01-02 | `http://m3ksukzn2glzfdvlusohril7n3iyk4z4fudf6mm22lwhpbpt5aiee5qd.onion/` |
| [exodus](https://www.ransomlook.io/group/exodus) | 2027-01-02 | `http://ddaztq2ky4enz7bh33zmza33iqov74ms6wsk3sayxwzbpr3c3cf4naqd.onion:5000/` |
| [falcon](https://www.ransomlook.io/group/falcon) | 2027-01-02 | `http://i7loab6thvz4lb7jdr3qoeumbvilwhbgnwsctnlfmvsv7g5s3vsiw6yd.onion/` |
| [fulcrumsec](https://www.ransomlook.io/group/fulcrumsec) | 2027-01-02 | `http://4e3p3in2bl67hxchuwza7qvnpe7pyeloyztr5fnh257fxkovfhappjyd.onion/` |
| [funksec](https://www.ransomlook.io/group/funksec) | 2027-01-01 | `http://funkiydk7c6j3vvck5zk2giml2u746fa5irwalw2kjem6tvofji7rwid.onion/`<br>`http://funknqn44slwmgwgnewne6bintbooauwkaupik4yrlgtycew3ergraid.onion/` |
| [genesis](https://www.ransomlook.io/group/genesis) | 2027-01-02 | `http://genesis6ixpb5mcy4kudybtw5op2wqlrkocfogbnenz3c647ibqixiad.onion/` |
| [global cybernetic collective](https://www.ransomlook.io/group/global%20cybernetic%20collective) | 2027-01-02 | `http://globalco44t2yl6ltgj74cwthr6b6olggl3srg7engqfhx72f6ni3cyd.onion/`<br>`http://globaldonejcrwbe7ujwuzptsummx3rvba54wcjoxrjvqgo37y4aqwid.onion/`<br>`http://globalrbweyhxxa5b65bjjsm5bfuqfs5ydizefupqcminoedzn6o2sqd.onion/` |
| [global secret group](https://www.ransomlook.io/group/global%20secret%20group) | 2027-01-02 | `http://3u2h3ingiz45yyiplgbuflp6jex4xd2wtubvgjdg44nlgllrjv6qxxid.onion/`<br>`http://b5gozwifyvy5bhys3bsiq5tedhpot345udggjyb54fsjd2m7nteftkad.onion/`<br>`http://ee2iit5piqlarwz3kxm6ctkpbpt2olsxadq7lclqwnhlzaafamfbpiid.onion/`<br>`http://hnkclceyxgwa2g5fxvvu37bvpejqhpup5vlybxfx45h6xloyjnvxuuyd.onion/`<br>`http://o5lsqyar7ox25z734k6zaxt2vf7bsyi4q5rturi5iyxzqo3ica7bjsad.onion/` |
| [gorgona](https://www.ransomlook.io/group/gorgona) | 2027-01-02 | `http://gorgona6rvmnbva6bpzkxhu2z3kwxzkw542mqpfncrrzrhgwbhyb7eqd.onion/` |
| [gptlocker](https://www.ransomlook.io/group/gptlocker) | 2026-12-28 | `http://agznlsyqig44nihyodfjay3fnk33ktjduynv2kwcbsm5nbyarc42q4ad.onion/` |
| [grep](https://www.ransomlook.io/group/grep) | 2027-01-01 | `http://grep3ql4yhlmpq5zy3en5bvenvfhrpzb6bgnkxeyse6basc7x4sqhgqd.onion/` |
| [gunra](https://www.ransomlook.io/group/gunra) | 2027-01-02 | `http://lgiil72vkmdtbc3qv4tyq6wedyjxqr2qd4ze7xl2cxgerdnymxj7soqd.onion/` |
| [h4x0r laab](https://www.ransomlook.io/group/h4x0r%20laab) | 2027-01-02 | `http://7vqintzesluik6z7wmn74gzhwdq4pihom5yfxpbm3sle72qjz424q2yd.onion/` |
| [handsome boy hacking club](https://www.ransomlook.io/group/handsome%20boy%20hacking%20club) | 2027-01-02 | `http://hbhcy4diiazfr6m2j6du7ishlfd3qlhr7end4sq67nfpfqovx5u6x7yd.onion/` |
| [helix](https://www.ransomlook.io/group/helix) | 2026-12-29 | `http://helixr2sncrd3ndsz5oho6mzqw3x5u7mvox5zcsngc5wm7v4l5k7oryd.onion/` |
| [hyflock](https://www.ransomlook.io/group/hyflock) | 2027-01-02 | `http://yhgphvfgaecacgtlbn67u7yfhafe6evnj4gs4s2oyb3hzjnlhq45azqd.onion/` |
| [iah647](https://www.ransomlook.io/group/iah647) | 2027-01-02 | `http://iah6477wcvisc45wl54u524fbrh4dnmtcctpg2fpe5epf3jbpkiwu4qd.onion/` |
| [inc ransom](https://www.ransomlook.io/group/inc%20ransom) | 2027-01-02 | `http://incbacg6bfwtrlzwdbqc55gsfl763s3twdtwhp27dzuik6s6rwdcityd.onion/`<br>`http://incblog4uttkxd6b4grii6k2qcj2tn5k37seep5xto3dlghyqla7u7qd.onion/` |
| [inception](https://www.ransomlook.io/group/inception) | 2027-01-02 | `http://incptbug3ziqym4rhgsj7h7hbpzt3v4ympcf42gsdb5haqq237fziaad.onion/` |
| [insomnia](https://www.ransomlook.io/group/insomnia) | 2027-01-02 | `http://i62huw7ve22rpyw6lnq3kmfump2dmsg4xpveec3ere73njwatrz74gad.onion/` |
| [interlock](https://www.ransomlook.io/group/interlock) | 2027-01-02 | `http://ebhmkoohccl45qesdbvrjqtyro2hmhkmh6vkyfyjjzfllm3ix72aqaid.onion/` |
| [ivy glimmer](https://www.ransomlook.io/group/ivy%20glimmer) | 2027-01-02 | `http://pondkdvgg3hphaoebns45c3w3rwwet3we2efetn3sijeshuvnr3rkrqd.onion/` |
| [kairos](https://www.ransomlook.io/group/kairos) | 2027-01-02 | `http://cvfgzmrcam5efoqx4lkdejv5nb6icocsla2tn2dzw4b7wlyf4luz7fyd.onion/` |
| [karma](https://www.ransomlook.io/group/karma) | 2027-01-02 | `http://2dmzkuruwpmgalhcn26kmvlg37ijqbzqo3orhxwvyf2nf3w4gfq6ikid.onion/` |
| [kazu](https://www.ransomlook.io/group/kazu) | 2027-01-02 | `http://6czlbd2jfiy6765fbnbnzuwuqocg57ebvp3tbm35kib425k4qnmiiiqd.onion/` |
| [kestra](https://www.ransomlook.io/group/kestra) | 2027-01-02 | `http://kestraaaa7bgmb5cqqq3tyf2oywjagwz7ibcixfefsmsmbdzuy7nfuyd.onion/` |
| [kn0tt](https://www.ransomlook.io/group/kn0tt) | 2027-01-02 | `http://knottqkzn5zrqwpwhw6ebolftmwupbzidtjjpx3femppas4hscx76cad.onion/` |
| [kodot](https://www.ransomlook.io/group/kodot) | 2027-01-02 | `http://kodot75oc47rngrtmv3ogty4ry2o27qtd26htegm2lraci3szfjdxeyd.onion/`<br>`http://kodotu64qla5kva3f4z7t4scpyqxbvhslffrp5ogzjsn74ytwwui43ad.onion/`<br>`http://kodotvnmhreb2idxb44mbtgbeydyccsumw4ri63avahrtqhriryufhyd.onion/`<br>`http://kodotzknxqvpdoysapkaubmaotcrzy5p5ll5dqoo6cbkg7hmuua4jqid.onion/` |
| [kotik](https://www.ransomlook.io/group/kotik) | 2027-01-02 | `http://kotikkkgwkvwbvsy7ipjn5jvpo4ir7cvqc5w4aiemmjl5hugx5rb5fid.onion/` |
| [krybit](https://www.ransomlook.io/group/krybit) | 2027-01-02 | `http://krybieodq754vlwufrsuxaswxb5zpxyibaawmed2jaduoz2e5m56hmid.onion/`<br>`http://krybitqsdzwmhnitvwuhvsntfgf2wrhxveyxroxpc44c6gkft2cqldyd.onion/`<br>`http://krybitx3fh5krdnhegyp2ob3lhizsaiadturtio3ginf7it5gsdgu2yd.onion/`<br>`http://krybitxdpxohsmjooeb3gbgpmdddreh6mnflzac6bnezz74b7yje67yd.onion/` |
| [lamashtu](https://www.ransomlook.io/group/lamashtu) | 2027-01-02 | `http://lamashtux5j74mcm7lwwgn5yrvuwtrpxjoyendif3v3hrztjesfoyayd.onion/` |
| [leaknet](https://www.ransomlook.io/group/leaknet) | 2027-01-02 | `http://nleakk6sejx45jxtk7x6iyt65hwvfrkifc5v7ertdlwm3gttbpvlvxqd.onion/` |
| [lockbit3](https://www.ransomlook.io/group/lockbit3) | 2027-01-02 | `http://lockbit3753ekiocyo5epmpy6klmejchjtzddoekjlnt6mu3qh4de2id.onion/` |
| [lockbit5](https://www.ransomlook.io/group/lockbit5) | 2027-01-02 | `http://lockbitapt67g6rwzjbcxnww5efpg4qok6vpfeth7wx3okj52ks4wtad.onion/` |
| [m3rx](https://www.ransomlook.io/group/m3rx) | 2027-01-02 | `http://4k6plf4h2cm2nco6ae3inrsxnmqgl6lllmwefydhnlcq4tuhwbj4qpad.onion/` |
| [majinahanashi](https://www.ransomlook.io/group/majinahanashi) | 2027-01-02 | `http://lthicpjqc7gkn5eq3epxndc2uig3yngvcbdya4u3m3byjod5km4yuwqd.onion/` |
| [memory hole](https://www.ransomlook.io/group/memory%20hole) | 2027-01-02 | `http://okoxtu56sdu3fe67psul637lesspv723sdmfei26xwg57m6i44qjfwad.onion/` |
| [metaencryptor](https://www.ransomlook.io/group/metaencryptor) | 2027-01-02 | `http://metacrptmytukkj7ajwjovdpjqzd7esg5v3sg344uzhigagpezcqlpyd.onion/`<br>`https://metacrpttdfpbm4qoxzcrqqgr6e6zafpazgxm72knmujw2mwvi34rwad.onion/` |
| [mimori](https://www.ransomlook.io/group/mimori) | 2027-01-02 | `http://mimori6ogybvtrk7txkrlmbbp753wgwrpt3vsc4gw5aaofrr7m5z2vqd.onion/` |
| [money message](https://www.ransomlook.io/group/money%20message) | 2027-01-02 | `http://blogvl7tjyjvsfthobttze52w36wwiz34hrfcmorgvdzb6hikucb7aqd.onion/` |
| [morpheus](https://www.ransomlook.io/group/morpheus) | 2027-01-02 | `http://izsp6ipui4ctgxfugbgtu65kzefrucltyfpbxplmfybl5swiadpljmyd.onion/` |
| [ms13-089](https://www.ransomlook.io/group/ms13-089) | 2026-12-29 | `http://msleakjir7pxbe6onlqe5uwgvdmy6nq4mnwfy7ojswbhnleenm77vgad.onion/` |
| [mydata](https://www.ransomlook.io/group/mydata) | 2027-01-02 | `http://mydatae2d63il5oaxxangwnid5loq2qmtsol2ozr6vtb7yfm5ypzo6id.onion/blog` |
| [n0n](https://www.ransomlook.io/group/n0n) | 2027-01-02 | `http://nongzecboljwv3yfndkggsybsglfrkffw7bvk2zemuteoxe6etpusnad.onion/` |
| [netrunner](https://www.ransomlook.io/group/netrunner) | 2027-01-02 | `http://netrunrsb3bivj5gnwajzxlig5qkteb6edgthxj7fmsvhkzxtwfxwaad.onion/` |
| [nightspire](https://www.ransomlook.io/group/nightspire) | 2027-01-01 | `http://nspirep7orjq73k2x2fwh2mxgh74vm2now6cdbnnxjk2f5wn34bmdxad.onion/` |
| [nitrogen](https://www.ransomlook.io/group/nitrogen) | 2027-01-02 | `http://nitrogenczslprh3xyw6lh5xyjvmsz7ciljoqxxknd7uymkfetfhgvqd.onion/` |
| [noname057](https://www.ransomlook.io/group/noname057) | 2027-01-02 | `http://nnmo57xxqhah6i2tydttlvjg7azar6ifek3odif2j5672mvhfq7ojnid.onion/` |
| [nullset](https://www.ransomlook.io/group/nullset) | 2027-01-02 | `http://nullsetmdwgetgxikfpxxqz63hxqdr6w5hf6ggkzdt2qalsacikmlxqd.onion/` |
| [obsoft](https://www.ransomlook.io/group/obsoft) | 2027-01-02 | `http://6hzpdc5pxt57jmjxyegwjyhcinr2z3ajucizndehykz7zfrtaptln5qd.onion/` |
| [onslaught](https://www.ransomlook.io/group/onslaught) | 2027-01-02 | `http://onpwnepzp6klxlbywsmynyfxsbfnm4jfksrcztni4dbngkzbf2nb3mqd.onion/` |
| [orova](https://www.ransomlook.io/group/orova) | 2027-01-02 | `http://mll5ddmdzgiq2siv3qnocmmqyiigfpajtc663xtf32qtp6weycyx2hyd.onion/` |
| [osiris2026](https://www.ransomlook.io/group/osiris2026) | 2027-01-02 | `http://osiris3cis6yty3tv3itsqw5ks6ovhqursfezkogmtian47synembtad.onion/` |
| [osyolorz collective](https://www.ransomlook.io/group/osyolorz%20collective) | 2027-01-02 | `http://hackerosyolorz77y7vwj57zobwdeuzydhctz3kuuzr52ylzayvxuqyd.onion/` |
| [panzer](https://www.ransomlook.io/group/panzer) | 2027-01-02 | `http://pnzruro7syvwvefx5mpo2fhzi4jftgquynsqf3vy5x3no57yp2iz4nyd.onion/` |
| [paradox](https://www.ransomlook.io/group/paradox) | 2027-01-02 | `http://paradxwr67n5awovr3y2lzbpxuyvucl42l3qpg2qpl6wf2agfulor7ad.onion/` |
| [payload](https://www.ransomlook.io/group/payload) | 2027-01-02 | `http://payloadrz5yw227brtbvdqpnlhq3rdcdekdnn3rgucbcdeawq2v6vuyd.onion/` |
| [payoutsking](https://www.ransomlook.io/group/payoutsking) | 2027-01-02 | `http://payoutsgn7cy6uliwevdqspncjpfxpmzgirwl2au65la7rfs5x3qnbqd.onion/` |
| [pear](https://www.ransomlook.io/group/pear) | 2027-01-02 | `http://peargxn3oki34c4savcbcfqofjjwjnnyrlrbszfv6ujlx36mhrh57did.onion/`<br>`http://pearsmob5sn44ismokiusuld34pnfwi6ctgin3qbvonpoob4lh3rmtqd.onion/` |
| [pixelleaks](https://www.ransomlook.io/group/pixelleaks) | 2027-01-02 | `http://pixelra2qbx7zhvb6mxdzxlo6rxm2mtouhbabqmdzyd4fesicvbz7bqd.onion/` |
| [play](https://www.ransomlook.io/group/play) | 2027-01-02 | `http://ipi4tiumgzjsym6pyuzrfqrtwskokxokqannmd6sa24shvr7x5kxdvqd.onion/`<br>`http://j75o7xvvsm4lpsjhkjvb4wl2q6ajegvabe6oswthuaubbykk4xkzgpid.onion/` |
| [qilin](https://www.ransomlook.io/group/qilin) | 2027-01-02 | `http://ijzn3sicrcy7guixkzjkib4ukbiilwc3xhnmby4mcbccnsd7j2rekvqd.onion/` |
| [qilin-securotrop](https://www.ransomlook.io/group/qilin-securotrop) | 2027-01-01 | `http://securo45z554mw7rgrt7wcgv5eenj2xmxyrsdj3fcjsvindu63s4bsid.onion/` |
| [ransomexx](https://www.ransomlook.io/group/ransomexx) | 2027-01-02 | `http://rnsm777cdsjrsdlbs4v5qoeppu3px6sb2igmh53jzrx7ipcrbjz5b2ad.onion/` |
| [ransomhouse](https://www.ransomlook.io/group/ransomhouse) | 2027-01-02 | `http://zohlm7ahjwegcedoz7lrdrti7bvpofymcayotp744qhx6gjmxbuo2yid.onion/` |
| [rebel](https://www.ransomlook.io/group/rebel) | 2027-01-02 | `http://rebeltx7cmlmqts6sxlolq7ahcejncovt2swcmvtyflpemvfnfxbihqd.onion/` |
| [red john](https://www.ransomlook.io/group/red%20john) | 2027-01-02 | `http://redjohndh7ggxwlmkclascdjoqpzkmsbmju2nf3wxb3bgvstyzv5nfyd.onion/claims` |
| [redact](https://www.ransomlook.io/group/redact) | 2027-01-02 | `http://neclc36yt4yaa5lv54kh4qbhvjcvuv6nnaurqowkellytpvj3afh4aid.onion/` |
| [redpipe](https://www.ransomlook.io/group/redpipe) | 2027-01-02 | `http://redpipeeytqqg3zwls7xw6rapist4pdsxmtx7m3poglmvbf4r62jbpyd.onion/` |
| [redwire](https://www.ransomlook.io/group/redwire) | 2027-01-02 | `http://redwire3iwww5itwrmuvwk7z4udog7nxcvmbididr4pulqup3uzea6id.onion/` |
| [rhysida](https://www.ransomlook.io/group/rhysida) | 2027-01-02 | `http://rhysidafc6lm7qa2mkiukbezh7zuth3i4wof4mh2audkymscjm6yegad.onion/`<br>`http://rhysidafohrhyy2aszi7bm32tnjat5xri65fopcxkdfxhi4tidsg7cad.onion/` |
| [rooklocker](https://www.ransomlook.io/group/rooklocker) | 2027-01-02 | `http://nm6wesaejdysih6oyr3qarle6wy36kcm4is6xnpvsfokrsh3qjvyloyd.onion/` |
| [run some wares](https://www.ransomlook.io/group/run%20some%20wares) | 2027-01-02 | `http://rnsmwareartse3m4hjsumjf222pnka6gad26cqxqmbjvevhbnym5p6ad.onion/` |
| [rx00rx](https://www.ransomlook.io/group/rx00rx) | 2027-01-01 | `http://gc2djqf4hpk3qe3f6qt3uhzdz4lkiec3537c42kz6unheglhfwcr4oad.onion/` |
| [safepay](https://www.ransomlook.io/group/safepay) | 2027-01-02 | `http://safepaypfxntwixwjrlcscft433ggemlhgkkdupi2ynhtcmvdgubmoyd.onion/` |
| [samurai](https://www.ransomlook.io/group/samurai) | 2026-12-29 | `http://samuraifvfvuxuch5ps2kdt3symnqjcqx5fylux5halwzpnel5in4fyd.onion/` |
| [sanguis](https://www.ransomlook.io/group/sanguis) | 2027-01-02 | `http://3l6udyjwn7oixuozl4j4m73r7dv4tnlonnwwwztnnfotzfpknyzbioqd.onion/` |
| [scarlettgroup](https://www.ransomlook.io/group/scarlettgroup) | 2026-12-29 | `http://scarlettgutttdlyxz6rdqfslpdvdqnnzuxvzfsqavys2hvtnd3aidyd.onion/` |
| [scattered lapsus$ hunters](https://www.ransomlook.io/group/scattered%20lapsus%24%20hunters) | 2027-01-02 | `http://shinypogk4jjniry5qi7247tznop6mxdrdte2k6pdu5cyo43vdzmrwid.onion/` |
| [secp0](https://www.ransomlook.io/group/secp0) | 2027-01-02 | `http://secponewsxgrlnirowclps2kllzaotaf5w2bsvktdnz4qhjr2jnwvvyd.onion/` |
| [securotrop](https://www.ransomlook.io/group/securotrop) | 2027-01-02 | `http://securo45z554mw7rgrt7wcgv5eenj2xmxyrsdj3fcjsvindu63s4bsid.onion/` |
| [settra](https://www.ransomlook.io/group/settra) | 2027-01-02 | `http://settra5ldqwgtw5q7z5awbsvlksakyfojuc5slgrz5lvapune4fantqd.onion/` |
| [shadowbyt3$](https://www.ransomlook.io/group/shadowbyt3%24) | 2027-01-02 | `http://sdwbyttda4uzwdffbt4m7niuodiwhcgmkyxqg5nly2bjxqa6xtbe3fyd.onion/` |
| [shard](https://www.ransomlook.io/group/shard) | 2027-01-02 | `http://au7cl4uhmcu4m4ewlesyjvvobaenjaiutnccs4rv2qbooz5hvi7g4lad.onion/` |
| [shiba](https://www.ransomlook.io/group/shiba) | 2027-01-02 | `http://shibaitobajtr6yctvrijfitnugfulkmprrqbmu2ysk3zyzx2ufe3yqd.onion/` |
| [shinyhunters](https://www.ransomlook.io/group/shinyhunters) | 2027-01-02 | `http://shinyazvxkdfoqmpht7xyqo2xa2vlqzzalkqqmkfq3nsfbinmkukhjad.onion/`<br>`http://shinypogk4jjniry5qi7247tznop6mxdrdte2k6pdu5cyo43vdzmrwid.onion/` |
| [silentvault](https://www.ransomlook.io/group/silentvault) | 2027-01-02 | `http://lnvpdjkv2bflmmotu3doqxhzks2m2svuiirdiizjfe7p3e5isfg4xqid.onion/` |
| [space bears](https://www.ransomlook.io/group/space%20bears) | 2027-01-02 | `http://5butbkrljkaorg5maepuca25oma7eiwo6a2rlhvkblb4v6mf3ki2ovid.onion/` |
| [spirals](https://www.ransomlook.io/group/spirals) | 2027-01-02 | `http://spiralstfe7rtbna7zlv6szdwmjvjszf2d64zkf6z5jykrwnw5jbgpyd.onion/` |
| [storm](https://www.ransomlook.io/group/storm) | 2027-01-02 | `http://yqhecvqtdvq6p7duqcgw2qca77spbgakxcoibtx6zpvfshltsbbbhfqd.onion/` |
| [sub-rosa](https://www.ransomlook.io/group/sub-rosa) | 2027-01-02 | `http://rosamujzs7nmgesuhdijcky3rksc5f7y5mlq6p7nv6cinse432vex3yd.onion/` |
| [syntax](https://www.ransomlook.io/group/syntax) | 2027-01-02 | `http://syntaxun5qjrkctaalxhrlibiczo7nke5latuukggyqte2oy5iwpn7qd.onion/` |
| [takahashi](https://www.ransomlook.io/group/takahashi) | 2027-01-02 | `http://h6eosgn6e2lcqwczsp4ktgww3uhmaqyylk75exsnhityjn6pcbd57sqd.onion/` |
| [takeover](https://www.ransomlook.io/group/takeover) | 2027-01-02 | `http://takeovermbi5fpbyxgdda2pj2arpk4al6pw3syrmqs52c2pwtydt37ad.onion/` |
| [team underground](https://www.ransomlook.io/group/team%20underground) | 2027-01-02 | `http://47glxkuxyayqrvugfumgsblrdagvrah7gttfscgzn56eyss5wg3uvmqd.onion/` |
| [team13](https://www.ransomlook.io/group/team13) | 2027-01-02 | `http://ywdgnifpexpd6s3mt37ym4zohg33msociqz7mcgy5quaacgee3o2mfyd.onion/` |
| [tempest](https://www.ransomlook.io/group/tempest) | 2027-01-02 | `http://kqbxsapxab55zxvxg5rlsb463tiudfxion722xl2jd4sxgi5lbueplqd.onion/` |
| [termite](https://www.ransomlook.io/group/termite) | 2027-01-02 | `http://termiteuslbumdge2zmfmfcsrvmvsfe4gvyudc5j6cdnisnhtftvokid.onion/` |
| [threatmarket](https://www.ransomlook.io/group/threatmarket) | 2027-01-02 | `http://hi6bo2aihmuzkaj6gi6sigmut5bcwvguqpma3hwxsjfbqsccnchmybid.onion/` |
| [titan](https://www.ransomlook.io/group/titan) | 2027-01-02 | `http://x4bccxlsmjsxlnnf3ocvndlshgfkagzytpqmsjnlfykceumnw6i4hkqd.onion/leaked` |
| [vantacore](https://www.ransomlook.io/group/vantacore) | 2027-01-02 | `http://3amqcwxzy6sys42zh6n6wd2f6mhczphztifv5w6bmbvmpkjm3xv5ccad.onion/` |
| [ven0m](https://www.ransomlook.io/group/ven0m) | 2027-01-02 | `http://34u6q7tpgeosxhpow4yso3r2oa5odaaafh4uuflc7lp7wamlyvbenaid.onion/` |
| [vexy](https://www.ransomlook.io/group/vexy) | 2027-01-02 | `http://vexytsr3chimdz6siwaqi2lvxxwfkxvffkpwyanr2llequ2hkm56jvqd.onion/` |
| [vortex](https://www.ransomlook.io/group/vortex) | 2027-01-02 | `http://zyz6phauvraxghujxmecpwzlg34gtogybb4wzcmw6pvps5m2nzvsriid.onion/` |
| [vulcan](https://www.ransomlook.io/group/vulcan) | 2027-01-02 | `http://dreadytofatroptsdj6io7l3xptbet6onoyno2yv7jicoxknyazubrad.onion/post/99fb65e2253ca3b34b83` |
| [vypr](https://www.ransomlook.io/group/vypr) | 2027-01-02 | `http://ftvvwyigat4ysm4rqrs43pzijvcbali6zgc6ubvqtocwipzbdldgqlyd.onion/`<br>`http://vyprblogkhfdeyrzgrdnnsrxv2bbuchcirrykkzw6upu2r5bydn3c3yd.onion/api/v1/posts` |
| [wallstreet](https://www.ransomlook.io/group/wallstreet) | 2027-01-02 | `http://4dwiv37h7hhuhjpvtn72hme4ylcv3qoe65arfc6mbweal7als6ma7pyd.onion/` |
| [wasp](https://www.ransomlook.io/group/wasp) | 2027-01-02 | `http://wasp7s3zs46vu5speix3okpm46u775nzzuf6li64w4jduvr4vy2gnlid.onion/` |
| [whitearmor](https://www.ransomlook.io/group/whitearmor) | 2027-01-02 | `http://whitearz6uvtfdefgsc4r3mzmyswtte65k5umcmv6cu6zhi4l5k4irad.onion/` |
| [x corp](https://www.ransomlook.io/group/x%20corp) | 2027-01-02 | `http://xcorp6y4jbk7jc6gfsczja7m5zts6p5or65davaiqq2rctmxdolzvhqd.onion/`<br>`http://xgroupxu6vahpc4edxedeznh5hxaqdcuyzblnkyug3uyqj6lk3ymzcqd.onion/` |
<!-- list:end -->

## Version 1

The first version of this list was written by hand and also had contact details for some groups. It is kept under the tag [v1](https://github.com/haxdoggy/ransomware-groups/tree/v1) and is no longer updated.

## License

This list is licensed under [CC BY 4.0](LICENSE). It is based on data from [RansomLook](https://www.ransomlook.io/), which is also licensed under CC BY 4.0 and has been filtered as described above.
