# sete-cofres — the 7 GitHub repositories the FBI wishes it could ban

[![Seven Vaults — 7 GitHub repositories the FBI wishes it could ban](guia/assets/banner-en.jpg)](https://inematds.github.io/sete-cofres/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

If your laptop goes missing, your phone gets stolen, or someone close to you installs spyware, you want
your data to stay locked. This free guide brings together the 7 open-source GitHub projects that make
it hardest for someone to get in. For each one, it explains what it protects, where its limits are, and
what the company hands over when the police ask. It also tells you which one to use in your situation
and how to get started, and includes a Python kit that checks some of these protections on your computer
without installing anything. You can read the guide as is. To run the kit, you need Python 3.

## 📖 User guide

Full guide (landing page + step-by-step instructions): **https://inematds.github.io/sete-cofres/guia/en/**

---

The FBI itself has a table showing what it can get from each messaging app. The Signal column has
just two entries: the date the account was registered and the date it last connected. The U.S.
Department of Justice calls this kind of protection "warrant-proof encryption." This project brings
together the **7 open-source projects on GitHub** that make it hardest for someone to get into your
files, messages, or phone. It explains how each works, where its protection stops, and what the
company can hand over when police ask. It also includes a kit so you can check some of this on your
own computer.

> We found no record of the FBI asking GitHub to take down any of these projects. "Wishes it could
> ban" is our interpretation. In December 2024, the FBI and CISA themselves recommended encrypted
> messaging apps to Americans after Salt Typhoon breached telecommunications carriers.

This material is for education and for protecting **your** data if you lose a laptop, have your phone
stolen, or discover that someone close to you installed spyware. It also covers protecting
journalists’ sources and attorney-client confidentiality. Use it only on devices you own or have
permission to use.

## The 7

| # | Project | What it protects | Where protection stops | When police ask |
|---|---|---|---|---|
| 7 | [MVT](https://github.com/mvt-project/mvt) (Amnesty International) | Looks for signs of spyware (Pegasus, Predator, stalkerware) in a backup of your phone | A clean result only means no **known** indicators turned up | No company is involved. It runs on your computer |
| 6 | [Mullvad VPN](https://github.com/mullvad/mullvadvpn-app) | Hides the sites you visit from your ISP and the public Wi-Fi operator. Your account is just a number, with no email address | A VPN does **not** make you anonymous. You’re placing your trust in the VPN provider | On 18 April 2023, Swedish police arrived with a warrant and left without any customer data (according to Mullvad) |
| 5 | [OnionShare](https://github.com/onionshare/onionshare) | Sends files directly from your computer over Tor, without an intermediary server | Anyone with the address can open it. Your computer stays on until the other person downloads the file | There’s no third-party server to serve an order on |
| 4 | [VeraCrypt](https://github.com/veracrypt/VeraCrypt) | Provides an encrypted vault for files or a disk. The volume has no identifying signature and looks like noise | It can’t make up for a short or reused password | It keeps no copy of the key (BitLocker can store one in your Microsoft account) |
| 3 | [Tor](https://gitlab.torproject.org/tpo/core/tor) | Routes traffic through 3 volunteer-run relays, each of which knows only its neighbors | Its protection covers the route between the endpoints. In the 2015 Playpen case, the FBI gained access through the browser | No relay knows both who you are and where you’re going |
| 2 | [GrapheneOS](https://github.com/GrapheneOS) | Hardened Android that reboots after 18 hours locked, limits USB to charging while the screen is locked, and wipes everything when you enter the duress password | An already unlocked phone has no defense. Current official support is limited to Pixel devices | Leaked Cellebrite matrices (2024–2025) show that Pixels running up-to-date GrapheneOS were beyond its reach |
| 1 | [Signal](https://github.com/signalapp) | End-to-end encryption for messages, contacts, and groups | An already infected phone is exposed, and recipients can take screenshots | In Virginia in 2016, Signal handed over only the account registration date and the date it last connected |

**The code behind one of them held up against the FBI for 12 months.** In July 2008, Brazil’s Federal
Police seized 5 hard drives from banker Daniel Dantas in Operation Satiagraha. They were encrypted
with **TrueCrypt**, the predecessor to VeraCrypt. Brazil’s National Institute of Criminalistics
tried for about 5 months and the FBI for about 12. The drives were returned in April 2010 without
being decrypted. The password was what held up.

**It went the other way with ANOM.** The FBI secretly operated an "encrypted" phone called ANOM.
The operation covered more than 12,000 devices, more than 300 criminal groups, and more than 100
countries (Department of Justice), and collected 27 million messages (Europol). Nobody outside the
operation could read the code. All 7 projects here make their code available for anyone to read.

The sources for each claim are in [FONTES.md](FONTES.md). For how each project works and which
source files we checked, see [ANALISE.md](ANALISE.md).

## All 7 together: four layers

No single project covers everything. Each one protects a different part of your setup:

| Layer | Projects | What it covers |
|---|---|---|
| Data | VeraCrypt · OnionShare | your files at rest (the vault) and in transit (direct delivery without the cloud) |
| Communication | Signal | your chats and calls, with end-to-end encryption |
| Internet | Mullvad · Tor | who can see where you browse |
| Devices | GrapheneOS · MVT | the phone you use to access all of this. If it’s compromised, the other layers are exposed too |

**If you run servers and AI agents, here’s where to start:**

| Priority | Project | What to use it for |
|---|---|---|
| High | VeraCrypt | encrypt your backups, code, and intellectual property, and keep the key to yourself |
| High | MVT | look for signs of known spyware on the phones you use to approve access and control your systems |
| Medium | Signal | share sensitive information (access details, decisions) outside email and regular chat |
| Medium | OnionShare | send confidential files without going through a cloud service |
| Medium | GrapheneOS | dedicate a phone to managing your infrastructure (requires a compatible Pixel) |
| Low | Mullvad | improve your connection privacy (paid service; not anonymity) |
| Low | Tor | browse with more privacy (slower, and some sites block access) |

**A security caretaker.** When you give AI agents autonomy, you take on a new job: keeping track of
what each agent can access. A digital security caretaker checks five areas (credentials and secrets,
agent permissions, file integrity, encrypted backups, and connected devices), fixes only what it can
fix on its own at low risk, asks for human approval for the rest, and leaves a report for auditing.

**Two risks a vault can’t address:**

- Written rules for agents (`CLAUDE.md`, `AGENTS.md`) guide their behavior but don’t provide
  technical isolation between projects.
- An open vault is an open vault: when the VeraCrypt volume is mounted (unlocked with your password), an authorized agent can read
  the files just as you can.

The more autonomy you give your agents, the more important it is to use technical controls alongside
written rules to limit which resources, information, and credentials each agent can access.

## What we ran and what we read

- **What we ran.** The kit opened the header of a public VeraCrypt test volume from the hashcat
  project (password `hashcat`). The wrong password yielded noise, the right one yielded `VERA`,
  and each attempt took 0.16 s on one core. We downloaded the **20 public lists** MVT uses and
  counted **11,645 indicators** (1,549 for Pegasus and 6,086 for stalkerware). We also ran the
  code review checks on clones from 20 December 2026.
- **What we read.** We read the code and documentation for Mullvad, OnionShare, Tor, and Signal.
  GrapheneOS requires a Pixel, so we read its documentation.
- **We make no blanket claims** of security or anonymity. Each project addresses specific threats,
  and the table shows where its protection stops.

## One thing to do this week

If your Windows laptop uses BitLocker, go to **aka.ms/myrecoverykey**, sign in, and check whether
Microsoft stores your recovery key. In January 2026, Forbes and TechCrunch reported that Microsoft
handed over the keys for 3 laptops to the FBI in a case in Guam.

## How much it costs

The guide and the kit are free, and the kit doesn't charge for use. AI is optional: it uses the limit of the plan you already have. Of the 7 projects, Mullvad VPN is a paid service and GrapheneOS requires a compatible Pixel phone. Check the price on the official site.

- **🧠 AI:** Optional. If you paste the guide's prompt into your AI, it explains a project based on its code or runs the kit for you. This uses up your plan's limit.
- **⚙️ Software, no AI:** The kit's 6 commands run on your computer with Python 3, without using any AI: lista, escolher, ruido, vera, espiao, and conferivel.
- **🔌 External service:** The kit doesn't use a paid API or a key. Only the command that downloads the public spyware lists accesses the internet, and it's free.

## What’s in the kit

This kit helps you choose, among 7 open-source projects, where to start locking down your data, and check some of what they promise on your computer. Here’s what you get:

**What the program does**

- **[List of the 7 projects](kit/dados.py)**: shows what each project protects, where its protection ends, and what can be handed over when police ask.
- **[Choose by your situation](kit/escolher.py)**: tells you which of the 7 fit your case, from 7 ready-made situations, and gives you the first step.
- **[Noise test](kit/ruido.py)**: looks at the start of a file and tells you whether it reveals its own type or looks like noise, like an encrypted vault.
- **[Vault password test](kit/vera.py)**: tries passwords on a VeraCrypt vault that uses SHA-512 with AES and estimates how long it would take to try every password.
- **[Public spyware lists](kit/espiao.py)**: downloads and counts the lists MVT uses and searches for those names in a text of yours. It doesn't prove a phone is clean.
- **[Code X-ray](kit/conferivel.py)**: gives a score from 0 to 10 for how easy an already downloaded project is to verify. It doesn't say whether the project is secure.

**What's included**

- **[Practice files](exemplos)**: includes a public test vault, fictional notes, and a list of apps so you can try out the kit.
- **[Results already run](exemplos/raiox-7.txt)**: shows the X-ray of 6 of the 7 projects, the count of the spyware lists, and a password test.
- **[Analysis of the 7 (in Portuguese)](ANALISE.md)**: explains how each project works, with its limits and what was verified in the code.
- **[Sources for the facts (in Portuguese)](FONTES.md)**: gathers the links the facts came from and marks what was confirmed and what wasn't.
- **[Playbook to build your own (in Portuguese)](PLAYBOOK.md)**: teaches you to build the kit from scratch, step by step, with a ready-made prompt to copy into your AI.
- **[30 automated tests](tests/test_kit.py)**: checks whether the kit's functions respond as they should on your computer.

## The kit (Python only, with no automatic installation or mounting)

```bash
git clone https://github.com/inematds/sete-cofres && cd sete-cofres
pip install cryptography            # only for the vera command
python3 -m kit lista                # all 7: what they protect, their limits, what they hand over
python3 -m kit escolher notebook    # or: espiao, conversa, arquivo, wifi, celular, fonte
python3 -m kit ruido exemplos/volume-teste.vc exemplos/notas.zip
python3 -m kit vera exemplos/volume-teste.vc --senha 123456 --senha hashcat
python3 -m kit espiao baixar listas && python3 -m kit espiao contar listas
python3 -m kit espiao conferir listas meus-apps.txt
python3 -m kit conferivel <pasta-de-um-repositorio>
python3 -m unittest                 # 30 tests
```

| Command | What it does |
|---|---|
| `lista` | Lists all 7, what they protect, where that protection stops, and what they hand over when police ask |
| `escolher <situação>` | Suggests which project to use for your situation and how to get started |
| `ruido` | Checks whether the file gives away its format (ZIP, PDF, BitLocker…) or looks like noise (entropy from 0 to 8) |
| `vera` | Opens a VeraCrypt volume header according to the specification (SHA-512 + AES) and measures how long each password attempt takes |
| `espiao` | Downloads, counts, and checks the public spyware lists used by MVT. Use MVT itself to check your phone backup |
| `conferivel` | Scores how easy the code is to **verify** on a scale of 0 to 10 by looking at the license, tests, CI, audits, signed releases, reproducible builds, and telemetry |

The review from 20 December 2026 ([exemplos/raiox-7.txt](exemplos/raiox-7.txt)) scored VeraCrypt 10,
Mullvad 10, OnionShare 9, Signal 8, Tor 8, and MVT 7. The review omitted GrapheneOS because it spans
about 190 repositories. The score measures how easy it is to verify the code.

## The process from start to finish

| # | Step | Command | Who |
|---|---|---|---|
| 1 | Choose a project for your situation | `python3 -m kit escolher <situação>` | 🧠 you |
| 2 | Check the code before installing | `git clone --depth 1 <repo> && python3 -m kit conferivel <pasta>` | ⚙️ kit |
| 3 | Download only from the official site and verify the release signature | Each project’s download page | 🧠 you |
| 4 | See why the password matters in VeraCrypt | `python3 -m kit vera exemplos/volume-teste.vc --senha …` | ⚙️ kit |
| 5 | Check the spyware lists (and run MVT if you suspect spyware) | `python3 -m kit espiao baixar listas && … conferir listas arquivo.txt` | ⚙️ kit |
| 6 | Do this week’s task (BitLocker) | aka.ms/myrecoverykey | 🧠 you |
| 7 | Ask your AI to explain a project using its source code | Paste the prompt from the guide’s "Ask your AI" section | 🤖 your AI |

Build instructions (from an empty folder to a working kit) are in [PLAYBOOK.md](PLAYBOOK.md).

## License

The kit is licensed under MIT. The file `exemplos/volume-teste.vc` is hashcat’s public test volume
(password `hashcat`), used solely to check the specification. Each of the 7 projects has its own
license.