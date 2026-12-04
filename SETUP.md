# Setup guide: Mac 🍎 and Windows 🪟

Each computer has a one-click script that checks everything, installs the plugin from GitHub and
creates your PKA folder. **It asks before installing anything.**

```
What you need on each computer
├── Git            (Mac: comes with Apple's Command Line Tools · Windows: Git for Windows)
├── Python 3       (runs the small database helper, no extra packages)
└── Claude Code    (logged in once)
```

---

## 🍎 Mac

1. Open **Terminal** (Cmd + Space, type "Terminal").
2. Download the repo and run the script:
   ```bash
   cd ~/Downloads
   git clone https://github.com/Mk9743900/pka-team.git
   bash pka-team/setup-mac.sh
   ```
3. When it says **All done**, run:
   ```bash
   cd ~/PKA
   claude
   ```
   Then type `/pka-team:setup`, and restart Claude Code.

---

## 🪟 Windows

1. Open **PowerShell** (Start menu → type "PowerShell"). You don't need admin.
2. Download the repo and run the script:
   ```powershell
   cd $HOME\Downloads
   git clone https://github.com/Mk9743900/pka-team.git
   powershell -ExecutionPolicy Bypass -File .\pka-team\setup-windows.ps1
   ```
   *No Git yet?* Download the ZIP from the GitHub page (green **Code** button → **Download ZIP**),
   unzip it, open PowerShell in that folder, and run the last line. The script will offer to install Git.
3. When it says **All done**, run:
   ```powershell
   cd $HOME\PKA
   claude
   ```
   Then type `/pka-team:setup` (skip this if your PKA folder came from the Mac), and restart Claude Code.

### Windows problems & fixes
| Problem | Fix |
|---------|-----|
| "running scripts is disabled" | Use the full line above with `-ExecutionPolicy Bypass` |
| `python` opens the Microsoft Store | Let the script install Python, or turn off *Settings → Apps → Advanced app settings → App execution aliases → python.exe* |
| `claude` not found after installing | Close PowerShell and open a **new** window |
| Python installed but not found | Open a new window. If it's still missing, reinstall from python.org and tick **"Add python.exe to PATH"** |

---

## 🔁 Using both computers

```
Option A: one shared PKA (recommended)
├── Put the PKA folder in Google Drive / OneDrive
├── Mac:     run /pka-team:setup once
└── Windows: just open that same folder (no setup again)

Option B: separate PKAs
└── Run /pka-team:setup on each computer (separate data)
```

⚠️ **Never open the same PKA folder on both computers at the same time.** The database file can get
damaged if both write to it at once. Close Claude Code on one before opening it on the other.

## ⬆️ Updating the plugin later
Run the same setup script again, which updates everything, or type inside Claude Code:
```
/plugin marketplace update pka-marketplace
```
