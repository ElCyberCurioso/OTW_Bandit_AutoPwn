<!-- markdownlint-disable MD033 MD041 -->
<p align="center">
  <img src="docs/screenshots/home-dark.png" alt="OTW Bandit AutoPwn — desktop GUI" width="820">
</p>

<h1 align="center">🐙 OTW Bandit AutoPwn</h1>

<p align="center">
  <b>Automate the entire OverTheWire <a href="https://overthewire.org/wargames/bandit/">Bandit</a> wargame — from your terminal or a modern desktop app.</b>
</p>

<p align="center">
  <a href="https://github.com/ElCyberCurioso/OTW_Bandit_AutoPwn/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/ElCyberCurioso/OTW_Bandit_AutoPwn/actions/workflows/ci.yml/badge.svg"></a>
  <img alt="Python" src="https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white">
  <img alt="GUI" src="https://img.shields.io/badge/GUI-CustomTkinter-3fb950">
  <img alt="Platform" src="https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-555">
  <img alt="License" src="https://img.shields.io/badge/license-MIT-green">
</p>

<p align="center">
  <a href="#-quick-start">Quick Start</a> •
  <a href="#-features">Features</a> •
  <a href="#-desktop-app-tour">GUI Tour</a> •
  <a href="#-command-line">CLI</a> •
  <a href="#-how-it-works">How It Works</a> •
  <a href="#-development">Development</a>
</p>

---

## 💡 What is it?

**OTW Bandit AutoPwn** is a learning companion for the [OverTheWire **Bandit**](https://overthewire.org/wargames/bandit/) wargame — the classic starting point for Linux, SSH and shell fundamentals.

Instead of re-typing the same commands every time you restart a level, AutoPwn drives the full exploitation chain over SSH for you, stores the recovered credentials in a tidy local vault, tracks your progress, and lets you review or export everything. It ships with **two front-ends that share the same engine**:

- 🖥️ A **modern desktop GUI** (CustomTkinter) with dark/light themes and English/Spanish.
- ⌨️ A scriptable **command-line interface** with an interactive menu and flags for automation.

> Perfect for learners who want to *understand* each level while skipping the repetitive typing, and for revisiting the wargame without losing hours re-solving what you already know.

---

## ✨ Features

| | |
|---|---|
| 🚀 **Automated exploitation** | Solves the full chain `bandit0 → bandit34` over SSH, step by step. |
| 🎯 **Targeted & range runs** | Jump to any level, or replay a specific range (`--from … TARGET`). |
| 🛑 **Cancellable & non-blocking** | Stop a run mid-way; the GUI stays responsive while it works. |
| 🔐 **Credential vault** | Passwords, SSH keys, notes, tags, temp folders and hints kept in a local JSON store. |
| 📊 **Progress tracking** | See solved vs. pending levels at a glance. |
| ✅ **Credential verification** | One click to re-check a stored password against the live server. |
| 📤 **Multi-format export** | PDF, Excel, JSON, CSV and Markdown. |
| 🌓 **Themes** | Polished dark & light modes, remembered between sessions. |
| 🌍 **Bilingual** | Full English 🇬🇧 / Spanish 🇪🇸 interface, switchable live. |
| 🧩 **Shared engine** | GUI and CLI call the exact same backend — no duplicated logic. |
| 🪟 **Cross-platform** | Pure-Python + paramiko; runs on Windows, Linux and macOS (no `pexpect` needed). |
| 🧪 **Tested & linted** | Unit-test suite + GitHub Actions CI (ruff + pytest on Python 3.10–3.12). |

---

## ⚡ Quick Start

```bash
# 1. Clone
git clone https://github.com/ElCyberCurioso/OTW_Bandit_AutoPwn.git
cd OTW_Bandit_AutoPwn

# 2. Install dependencies
pip install -r requirements.txt

# 3a. Launch the desktop app …
python main_gui.py

# 3b. … or use the command line
python main.py menu
```

**Requirements:** Python 3.10+ · an internet connection (to reach the Bandit SSH server) · the packages in `requirements.txt` (paramiko, pandas, CustomTkinter, …).

---

## 🖥️ Desktop App Tour

A clean, keyboard-friendly interface built with **CustomTkinter** — sidebar navigation, rounded controls and a "Terminal Refined" palette.

### 🎯 Hack — automated exploitation
Pick a target user (and optionally a starting level), hit **Start Hack**, and watch the chain run live in the output console. Stop any time.

<p align="center"><img src="docs/screenshots/hack-dark.png" alt="Hack view" width="760"></p>

### 📋 List — the credential vault
Browse everything you've recovered. Toggle exactly the columns you want, filter by user, and search.

<p align="center"><img src="docs/screenshots/list-dark.png" alt="List view" width="760"></p>

> 🔒 Passwords are masked in the screenshot above — the real app shows your captured values.

### 📊 Progress — know where you stand
A live summary of solved vs. pending levels across the whole wargame.

<p align="center"><img src="docs/screenshots/progress-dark.png" alt="Progress view" width="760"></p>

### ✏️ Edit & 📤 Export
Update passwords, SSH keys, temp folders and notes inline — or export your vault to **PDF, Excel, JSON, CSV or Markdown**.

<table>
  <tr>
    <td><img src="docs/screenshots/edit-dark.png" alt="Edit view" width="400"></td>
    <td><img src="docs/screenshots/export-dark.png" alt="Export view" width="400"></td>
  </tr>
</table>

### 🌓 Themes & 🌍 Languages
Switch between dark and light, English and Spanish — instantly, and remembered next time.

<table>
  <tr>
    <td align="center"><b>Dark</b><br><img src="docs/screenshots/settings-dark.png" alt="Settings — dark" width="400"></td>
    <td align="center"><b>Light</b><br><img src="docs/screenshots/settings-light.png" alt="Settings — light" width="400"></td>
  </tr>
</table>

---

## ⌨️ Command Line

The CLI exposes the same capabilities for scripting and quick edits.

```text
usage: main.py [-h] {menu,edit,delete,list,export,hack} ...

  menu      Interactive menu mode
  hack      Run the automated exploitation chain
  list      List stored user data
  edit      Edit stored user data
  delete    Delete stored user data
  export    Export stored user data
```

**Common examples:**

```bash
python main.py hack bandit10              # solve up to bandit10 (auto-detects the start)
python main.py hack bandit10 --from 5     # replay levels 5 → 10
python main.py list bandit3 -p -d         # show bandit3's password and hint
python main.py export -m report.md -f "user,password,tags"   # export to Markdown
python main.py edit bandit7 -p 'S3cr3t'   # set a password manually
```

<details>
<summary><b>Full argument reference</b> (click to expand)</summary>

```text
hack   [-f/--from LEVEL] [user]              run / range-run the chain
list   [-s -p -d -t -u -f -n] [user]         users, passwords, details, tags, urls, folders, notes
edit   [-p PASS -t FOLDER -n NOTE -s SSHKEY] user
delete [-p -t -n] user
export [-p PDF -e XLSX -j JSON -c CSV -m MD] [-f FIELDS] [user]
         fields: "user","password","details","tags","url","sshkey","temp_folder","notes"
```

</details>

See **[GUI_README.md](GUI_README.md)** for an in-depth guide to the desktop app.

---

## 🔧 How It Works

AutoPwn connects to the Bandit server over SSH with **paramiko** and, for each level, runs the exact commands needed to recover the next level's password — handling interactive shells, SFTP transfers, remote `git` clones, decompression chains and more. Recovered credentials flow into a local JSON vault that both front-ends read and write.

```
 ┌──────────────┐     ┌──────────────┐
 │  main_gui.py │     │   main.py    │     front-ends (GUI + CLI)
 │ (CustomTk UI)│     │  (argparse)  │
 └──────┬───────┘     └──────┬───────┘
        └────────┬───────────┘
                 ▼
        ┌──────────────────┐
        │  lib/ — shared    │  exploitation_chain · ssh/remote/local utils
        │      engine       │  data/export/json utils · constants
        └────────┬─────────┘
                 ▼
     SSH (paramiko) ───► OverTheWire Bandit   ◄───►   .info.json vault
```

<details>
<summary><b>Project structure</b></summary>

```text
OTW_Bandit_AutoPwn/
├── main.py                 # CLI entry point
├── main_gui.py             # GUI entry point
├── lib/                    # shared backend engine
│   ├── exploitation_chain.py   # the bandit0→34 logic
│   ├── ssh_utilities.py        # SSH / paramiko helpers
│   ├── remote_utilities.py     # remote git clone, temp dirs
│   ├── local_utilities.py      # local file helpers
│   ├── data_utilities.py       # vault read/update + progress
│   ├── export_utilities.py     # PDF/Excel/JSON/CSV/Markdown
│   ├── args_utilities.py       # CLI command handlers
│   └── constants.py
├── gui/                    # CustomTkinter UI
│   ├── main_window.py · themes.py · translations.py · widgets.py · dialogs.py
│   └── views/             # hack · list · progress · edit · delete · export · settings
├── utils/                 # data template + helper scripts
├── tests/                 # pytest suite
└── docs/screenshots/      # images used in this README
```

</details>

---

## 🧪 Development

```bash
pip install -r requirements-dev.txt   # runtime deps + pytest + ruff
pytest                                # run the unit-test suite
ruff check .                          # lint
```

Tests cover the pure helper logic and backend wiring with no network required; the live exploitation chain needs SSH access to the OverTheWire Bandit server. Every push and pull request runs the suite on **Python 3.10, 3.11 and 3.12** via GitHub Actions.

---

## ⚠️ Disclaimer

This tool targets **[OverTheWire Bandit](https://overthewire.org/wargames/bandit/)** — a free, legal wargame explicitly designed for learning security fundamentals. Use it there, or only against systems you own or are **explicitly authorized** to test. The authors take no responsibility for misuse. Please respect OverTheWire's rules and avoid publishing live level passwords.

---

## 📝 License

Released under the **MIT License** — free to use, study and modify.

---

## 👤 Author

Made with 🟢 by **ElCyberCurioso**

<p>
  <a href="https://github.com/ElCyberCurioso"><img alt="GitHub" src="https://img.shields.io/badge/GitHub-ElCyberCurioso-181717?logo=github"></a>
  <a href="https://twitter.com/ElCyberCurioso"><img alt="Twitter" src="https://img.shields.io/badge/Twitter-%40ElCyberCurioso-1DA1F2?logo=twitter&logoColor=white"></a>
  <a href="https://www.linkedin.com/in/sebastian-adrian-craciun-6164439a"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-Sebastian%20Adrian%20Craciun-0A66C2?logo=linkedin&logoColor=white"></a>
</p>

<p align="center"><sub>⭐ If this project helped you learn, consider starring the repo.</sub></p>
