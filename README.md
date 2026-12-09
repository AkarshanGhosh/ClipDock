<div align="center">

<img src="docs/logo.png" alt="ClipDock logo" width="110" height="110">

# ClipDock

**Your clipboard, with a memory.**
Clipboard history that docks above your taskbar and pastes exactly where your cursor is.

<p>
  <img alt="Version" src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FAkarshanGhosh%2FClipDock%2Fmain%2Fversion.json&query=%24.latest&label=version&color=4f8cff&style=for-the-badge">
  <img alt="Platform" src="https://img.shields.io/badge/Windows-10%20%7C%2011-0078D4?style=for-the-badge&logo=windows&logoColor=white">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img alt="Price" src="https://img.shields.io/badge/price-free-3ddc97?style=for-the-badge">
  <img alt="No sign-up" src="https://img.shields.io/badge/no%20sign--up-%E2%9C%93-8b5cf6?style=for-the-badge">
  <img alt="Hosted on Cloudflare" src="https://img.shields.io/badge/hosted%20on-Cloudflare-F38020?style=for-the-badge&logo=cloudflare&logoColor=white">
</p>

[**Download**](#download) &nbsp;·&nbsp; [Features](#features) &nbsp;·&nbsp; [Install](#install) &nbsp;·&nbsp; [Shortcuts](#shortcuts) &nbsp;·&nbsp; [Update](#updating) &nbsp;·&nbsp; [Troubleshooting](#troubleshooting) &nbsp;·&nbsp; [For maintainers](#maintainers)

<br>

<img src="docs/banner.jpg" alt="ClipDock website" width="900">

</div>

<br>

## ✨ What is ClipDock?

Copy something, copy something else, then realise you needed the first one. ClipDock remembers
**everything you copy** (text, images and files) in a small window above the Windows taskbar. Press a
hotkey from any app, pick an item, and it is pasted **right where your text cursor is**.

No account. No cloud. No tracking. Just your clipboard, with a memory.

<div align="center">
  <img src="docs/app-preview.png" alt="ClipDock docked window pasting into a notepad" width="520">
</div>

<a id="features"></a>

## 🚀 Features

### Daily-use speed

| | Feature | What it does |
|---|---|---|
| ⌨️ | **Global hotkey** | `Ctrl + Alt + V` shows or hides ClipDock from any app (you can change it). |
| 🎹 | **Keyboard mode** | `↑ ↓` + `Enter` to paste, `1`–`9` for the top items, just type to search, `Esc` to close. |
| ✨ | **Smart paste** | Right-click an item: paste as UPPERCASE, lowercase, Title Case, one line, plain text… |
| 🧪 | **Smart badges** | Links, e-mails, JSON and colours are recognised. Open the link, write the e-mail, pretty-print or minify JSON. |
| 📚 | **Paste stack** | Copy several things in a row, then paste them back in order with `Ctrl + Alt + N`. |
| 🖼️ | **Images & files** | Screenshots and copied files are kept with thumbnails and paste back exactly as they were. |
| 🧩 | **Snippets** | Reusable text with variables such as `{date}`, `{time}` and `{clipboard}`, grouped in folders. |
| 🏷️ | **Names, search & app filter** | Name any item, search by text or name, and filter by the app it came from. |
| 🧮 | **Smart copy** | Copy a range from Excel or a selection from Word; paste it back and the table or formatting is still there. |

### Feels like a real app

| | Feature | What it does |
|---|---|---|
| ⚙️ | **Settings panel** | Hotkeys, theme, accent colour, opacity, text size and history size. |
| 🔔 | **Tray icon** | Hide ClipDock without closing it. Right-click the icon for quick actions. |
| 🚀 | **Start with Windows** | One toggle. |
| 🌗 | **Day / night mode** | Plus seven accent colours. Remembered between runs. |
| ↔️ | **Move & resize freely** | Drag from anywhere, stretch from any edge or corner. |
| ☁️ | **Backup & sync** | Export / import a backup, or pick a OneDrive folder to share history between PCs. |

| 📤 | **Export** | Save History, Pinned, Snippets or the paste Stack as a CSV, Excel, Word or plain-text file. |
| ✉️ | **Send feedback** | One click e-mails the developer directly (Gmail or your mail app), or opens a pre-filled GitHub issue. |
| 🆕 | **What's new & one-click update** | See the release notes after an update. "Install now" downloads, verifies and installs the new version. |
| 🔒 | **Private by design** | History stays on your PC unless you choose a sync folder. |
| 🔐 | **Encrypted download** | The app ships bundled and encrypted, not as plain, readable .py files. |

<div align="center">
  <img src="docs/features.jpg" alt="ClipDock feature overview" width="820">
</div>

<a id="download"></a>

## ⬇️ Download

Get the latest version from the website: **https://YOUR-SITE-ADDRESS** (the *Download for Windows* button),
or from the [GitHub Releases](https://github.com/AkarshanGhosh/ClipDock/releases) page, where every release lists its SHA-256 checksums.

> The download button always points to `downloads/ClipDock-latest.zip`, so it is always the newest version.
> Older versions are kept in [`downloads/`](downloads/) as `ClipDock-vX.Y.Z.zip`.

<a id="install"></a>

## ⚡ Install in about a minute

<div align="center">
  <img src="docs/how-it-works.jpg" alt="Three install steps" width="820">
</div>

1. **Unzip** the download (right-click → *Extract All*).
2. Double-click **`install_shortcut.bat`**. It does everything for you:
   - 🐍 **No Python? It installs it** (the official one, downloaded through the terminal window, about 1–2 minutes, no admin rights needed).
   - ♻️ **Already have ClipDock? It removes the old version first** and installs the latest in its place. Your history and settings are kept.
   - 🔗 Adds **ClipDock** to your Desktop and Start menu and starts it.
3. **Copy** as usual with `Ctrl + C`, then press **`Ctrl + Alt + V`** (or click an item) to paste.

> **Prefer a single file?** Download [`ClipDock-Setup.bat`](downloads/ClipDock-Setup.bat). It fetches the latest ClipDock and runs the same installer (Python included).
>
> **From a terminal?** In Command Prompt:
> `curl -L -o "%TEMP%\ClipDock-Setup.bat" https://raw.githubusercontent.com/AkarshanGhosh/ClipDock/main/downloads/ClipDock-Setup.bat && "%TEMP%\ClipDock-Setup.bat"`

> 💡 Right-click the ClipDock shortcut → **Pin to taskbar** for one-click launching.

<a id="shortcuts"></a>

## 🎮 Shortcuts & controls

| Where | Keys | What happens |
|---|---|---|
| Anywhere | `Ctrl + Alt + V` | Show / hide ClipDock and focus it for keyboard use |
| Anywhere | `Ctrl + Alt + N` | Paste the next item from the paste stack |
| ClipDock | `↑` `↓` `PgUp` `PgDn` | Move the selection |
| ClipDock | `Enter` / `Shift + Enter` | Paste / paste as plain text |
| ClipDock | `1` … `9` | Paste that item straight away |
| ClipDock | *type any letter* | Start searching (`/` also works) |
| ClipDock | `Tab` | Switch between History, Pinned, Snippets and Stack |
| ClipDock | `F2` · `Del` | Rename · delete the selected item |
| ClipDock | `Esc` | Clear the search, then close |

| I want to… | Do this |
|---|---|
| **Move** the window | Drag from any empty spot, or press-and-drag an item |
| **Resize** it | Drag any edge or corner (minimum 340 × 280) |
| **Name** an item | Click ✎ (or `F2`), type a name, press `Enter` |
| **More options** for an item | Right-click it, or click the ⋮ button |
| **Pause** capturing | Click ● (for example before copying a password) |
| **Use the paste stack** | Click ≣, copy a few things, then press `Ctrl + Alt + N` repeatedly |
| **Create a snippet** | *Snippets* tab → **＋ New snippet** (variables: `{date}` `{time}` `{datetime}` `{weekday}` `{clipboard}` `{user}`, or `{date:%d/%m/%Y}`) |
| **Change hotkeys, theme…** | Click ⚙ |
| **Export a tab** | Click **⬇ Export** at the bottom of History / Pinned / Snippets / Stack, pick CSV, Excel, Word or text |

> **Why not `Ctrl + Shift + V`?** Browsers, Office and Slack already use it for “paste as plain text”, and a global
> hotkey would take it away from them. You can set any combination you like in ⚙ → *Shortcuts*.

<a id="updating"></a>

## 🔄 Updating

ClipDock checks for updates by itself. When one is ready, **Update vX ↗** appears in its footer: click it, then
**Install now**. It downloads the new version, verifies its checksum, installs it and restarts, keeping your history.

You can also run **`install_shortcut.bat`** from the newest zip (or **`ClipDock-Setup.bat`**) at any time. It
**uninstalls the previous version and installs the latest**.

**Uninstall:** run `uninstall_clipdock.bat` (it is in the zip and in `%LOCALAPPDATA%\ClipDock`). It asks whether to
delete your history too.

<a id="troubleshooting"></a>

## 🧰 Troubleshooting

| Problem | Fix |
|---|---|
| **Windows says a file is blocked** (Smart App Control) | Smart App Control blocks unsigned `.exe` files. ClipDock is **not** an .exe; it runs through Python, so use `install_shortcut.bat` from the zip. |
| **“Windows protected your PC”** | That is SmartScreen warning about any downloaded file. Click **More info → Run anyway**. The installers are plain-text `.bat` files you can read. |
| **“Could not install Python automatically”** | You may be offline or a policy blocked the download. Install Python from [python.org](https://www.python.org/downloads/) (tick *Add python.exe to PATH*) and run the installer again. |
| **The hotkey does nothing** | Another program may already use it. Open ⚙ → *Shortcuts*: a red “✗ in use” means it is taken. Click the shortcut and press a different combination. |
| **ClipDock disappeared** | The ✕ button hides it to the tray. Click the tray icon (or press the hotkey). Turn this off in ⚙ → *Close button hides to tray*. |
| **Nothing pastes in an admin / elevated app** | Windows blocks normal programs from typing into admin windows. Start ClipDock as administrator too. |
| **I copied a password** | History is stored in plain text on your PC. Press the **●** pause button before copying sensitive things, or use **Clear history**. |
| **Update says the checksum didn't match** | You probably tried right after a release was published. Wait a few minutes and try again. |
| **The window is off-screen or the wrong size** | Close ClipDock and delete `%APPDATA%\ClipDock\settings.json`. It reopens above the taskbar at the default size. |
| **Pasted text lost its table/formatting** | Only a copy taken directly from Excel or Word carries that extra data; plain-text sources (browsers, Notepad) never had it to begin with. |
| **My export opened oddly in old Excel/Word** | The files are plain, minimal Office Open XML - modern Excel/Word, Google Sheets/Docs and LibreOffice open them correctly; very old versions may not. |
| **Something else is wrong** | Click ✉ in ClipDock → *Report a bug*. The log is in `%APPDATA%\ClipDock\clipdock.log`. |
| **How do I uninstall?** | Run `uninstall_clipdock.bat`. It removes the app and shortcuts, then asks whether to delete your history. |

<div align="center">
  <img src="docs/feedback.jpg" alt="Feedback form on the ClipDock website" width="620">
  <br><sub>Feedback form on the website. No sign-in needed.</sub>
</div>

---

<a id="maintainers"></a>

# 🛠 For maintainers

Everything below is for whoever publishes ClipDock. It is **not** needed to just use the app.

## 📁 Project structure

```text
ClipDock/
├── index.html · style.css · app.js · config.js   the website (no build step, no sign-up)
├── version.json · version.js                     current version + changelog (written by release.py)
├── downloads/
│   ├── ClipDock-latest.zip                       ← the Download button always points here
│   ├── ClipDock-v1.3.0.zip                       ← every past version is kept
│   ├── ClipDock-Setup.bat                        ← one-file online installer (built by release.py)
│   └── checksums.txt                             ← SHA-256 of every download
├── app_source/                                   ← edit the REAL, readable app HERE
│   ├── clipdock.pyw                              the app (Python + Tkinter, no extra packages)
│   ├── cd_core.py                                pure logic: transforms, detection, snippets, export, merge
│   ├── cd_win.py                                 Windows layer: hotkey + tray host, clipboard images/files/rich text
│   ├── clipdock.ico                              app icon
│   ├── install_shortcut.bat                      installer: adds Python if missing, replaces old versions
│   ├── uninstall_clipdock.bat                    uninstaller (offers to delete history)
│   └── README.txt                                shipped inside the zip
├── build/                                        ← generated by release.py, DO NOT edit by hand
│   ├── clipdock.pyw                              small generic loader (what install_shortcut.bat installs)
│   └── clipdock.dat                              the real app, bundled and encrypted (see below)
├── .github/
│   ├── workflows/release.yml                     one-click / tag-based releases
│   └── ISSUE_TEMPLATE/                           bug + feature forms, link to Discussions
├── tools/                                        template for ClipDock-Setup.bat
├── docs/                                         images used by this README
├── release.py · release.bat                      publish a new version by hand
└── README.md
```

## 📦 Publish an update

**Easiest: let GitHub do it** (*GitHub Actions*)

1. Commit your changes to `app_source/` on `main`.
2. Open **Actions → Release ClipDock → Run workflow**, type the version (for example `1.2.1`) and the notes (one line per change).
   Or push a tag: `git tag -a v1.2.1 -m "Fixed a bug" -m "Added something" && git push origin v1.2.1` (each `-m` becomes a note).
3. The workflow runs `release.py`, commits the new files to `main` (Cloudflare redeploys automatically) and creates a
   **GitHub Release** with the zip, `ClipDock-Setup.bat` and `checksums.txt`.

**Or by hand**

```bash
python release.py 1.2.1 -n "Fixed a bug" -n "Added something"
```

then commit and push, including the new `.zip` files in `downloads/`.

| `release.py` does | Result |
|---|---|
| Stamps the version, update URLs and release notes into `clipdock.pyw` | The app shows the right version and its “What's new” page |
| Zips `app_source/` → `downloads/ClipDock-vX.Y.Z.zip` | A permanent copy of every release |
| Copies it to `downloads/ClipDock-latest.zip` | The website's Download button gets the new file |
| Writes `downloads/checksums.txt` and the SHA-256 into `version.json` | The website shows the checksum and the app verifies updates |
| Rewrites `version.json` and `version.js` | Website version, size, date and changelog update automatically |
| Rebuilds `downloads/ClipDock-Setup.bat` | The one-file installer always fetches the newest zip |

> **First time with Actions:** *Settings → Actions → General → Workflow permissions* must allow **Read and write** (the workflow
> also asks for `contents: write`).

## 💬 Feedback form on the website

The website's feedback form needs no sign-in for visitors. To receive messages by e-mail:

1. Go to [web3forms.com](https://web3forms.com), enter your e-mail and get a free **access key**.
2. Paste it into `config.js` (`feedbackKey`). The key is meant to be public.

Until a key is set, the form opens a pre-filled GitHub issue instead. In the app, **✉ Send feedback** opens a pre-filled
issue, and **Vote on ideas** opens your repo's **Discussions** page: enable it under *Settings → General → Features → Discussions*.

## ☁️ Deploy on Cloudflare (free)

Cloudflare serves static files with unlimited bandwidth on the free plan.

1. In the Cloudflare dashboard go to **Workers & Pages → Create application → Import a repository** and pick this repo.
2. Use these settings:

   | Setting | Value |
   |---|---|
   | Project name | `clipdock` |
   | Build command | *(leave empty)* |
   | Deploy command | `npx wrangler deploy` *(default)* |
   | Root directory | *(blank if `index.html` is at the repo root)* |
   | Protect with Cloudflare Access | **Off**, otherwise visitors must log in |

3. Click **Deploy**. Every push to `main` now redeploys the site automatically.

<details>
<summary><b>Build failed or 404? Add a <code>wrangler.jsonc</code></b></summary>

Create this file next to `index.html`. The `name` must match the project name in the dashboard.

```jsonc
{
  "name": "clipdock",
  "compatibility_date": "2026-11-24",
  "assets": { "directory": "." }
}
```

</details>

To point the app at your website instead of GitHub, pass the address once (it is remembered):

```bash
python release.py 1.2.1 --site-url https://YOUR-SITE-ADDRESS -n "What changed"
```

## 🔐 About the encrypted download

`release.py` bundles `clipdock.pyw` + `cd_core.py` + `cd_win.py` into one encrypted file, `clipdock.dat`, and
ships a small generic loader (also named `clipdock.pyw`) in their place. The loader decrypts the bundle in
memory and runs it - nothing is ever written back to disk as plain `.py`, so a visitor who unzips the download
and opens it in Notepad does not see the app's source.

**Be clear about what this is and isn't.** Python has to read the plain code to run it, so a determined person
who reads the ~40-line loader can always decrypt `clipdock.dat` themselves (the key is embedded there, lightly
split so it isn't one obvious string - see `_MASKED`/`_MASK` in `build/clipdock.pyw`). This stops casual "open
it and copy the code" browsing; it is not DRM and not a security boundary. You always edit the real, readable
source in `app_source/` - the encryption step only runs when `release.py` builds the zip, into a `build/`
folder you don't need to touch.

## 🪟 About `winget install clipdock`

winget needs a real installer file (`.exe`, `.msi` or `.msix`). ClipDock is deliberately a Python script so that Windows
**Smart App Control** does not block it, and an unsigned `.exe` would be blocked on those PCs. To offer winget you would first
need a **code-signing certificate** (for example the free [SignPath Foundation](https://signpath.org/) programme for open source,
or Azure Trusted Signing) and a signed installer. Until then, the one-line terminal command in [Install](#install) is the
closest equivalent.

## 🧪 Tests

`cd_core.py` is pure Python, so its logic (transforms, detection, hotkeys, merge, image conversion) can be unit-tested on any
machine. The Windows-only parts live in `cd_win.py` and are kept small and defensive: if the tray or hotkey thread fails, the
clipboard manager keeps running and the reason is written to `%APPDATA%\ClipDock\clipdock.log`.

## 🧱 Built with

- **App:** Python 3 + Tkinter + Win32 (`ctypes`). No third-party packages.
- **Website:** plain HTML, CSS and JavaScript, no frameworks and no build step.
- **Releases:** one Python script (`release.py`) plus a GitHub Actions workflow.
- **Hosting:** Cloudflare, with the repository on GitHub.

## 💬 Feedback

Found a bug or have an idea? [**Open an issue**](https://github.com/AkarshanGhosh/ClipDock/issues) or join the
[**Discussions**](https://github.com/AkarshanGhosh/ClipDock/discussions).

<div align="center">
<br>

Made with care by [@AkarshanGhosh](https://github.com/AkarshanGhosh) for people who copy a lot.

<sub>⭐ If ClipDock saves you time, star the repo.</sub>

</div>
