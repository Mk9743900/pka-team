# ============================================================
#  pka-team: Windows setup
#  Run in PowerShell (not as admin needed):
#    powershell -ExecutionPolicy Bypass -File setup-windows.ps1
#
#  What it does (asks before installing anything):
#    1. Checks Git, Python 3 and Claude Code
#    2. Adds the pka-team plugin from GitHub to Claude Code
#    3. Creates your PKA folder
# ============================================================

# "Continue": in Windows PowerShell 5.1, "Stop" can crash on harmless messages that native tools print to stderr
$ErrorActionPreference = "Continue"
$Repo        = "Mk9743900/pka-team"
$Plugin      = "pka-team@pka-marketplace"
$DefaultPKA  = Join-Path $HOME "PKA"

function Say($text, $color = "White") { Write-Host $text -ForegroundColor $color }
function Ok($text)   { Say "  [OK]  $text" Green }
function Bad($text)  { Say "  [!!]  $text" Yellow }
function Has($cmd)   { return [bool](Get-Command $cmd -ErrorAction SilentlyContinue) }
function Ask($q) {
    $a = Read-Host "$q (y/n)"
    return $a -match '^(y|yes)$'
}
function Refresh-Path {
    $env:Path = [Environment]::GetEnvironmentVariable("Path", "Machine") + ";" +
                [Environment]::GetEnvironmentVariable("Path", "User")
}
function Winget-Install($id, $name) {
    if (-not (Has "winget")) {
        Bad "winget is not available. Install $name by hand, then run this script again."
        exit 1
    }
    if (Ask "Install $name now with winget?") {
        winget install --id $id -e --accept-source-agreements --accept-package-agreements
        Refresh-Path
    } else {
        Bad "Skipped. $name is required. Install it, then run this script again."
        exit 1
    }
}

Say ""
Say "=== pka-team setup for Windows ===" Cyan
Say ""

# ---------- 1. Git (Claude Code on Windows needs Git for Windows) ----------
Say "Step 1/5  Git" Cyan
if (Has "git") { Ok (git --version) }
else { Bad "Git not found."; Winget-Install "Git.Git" "Git for Windows"; Ok "Git installed" }

# ---------- 2. Python 3 ----------
Say "Step 2/5  Python 3" Cyan
$py = $null
foreach ($c in @("python", "py", "python3")) {
    if (Has $c) {
        try {
            $v = & $c --version 2>&1
            if ($v -match "Python 3\.") { $py = $c; Ok "$v  (command: $c)"; break }
        } catch { }
    }
}
if (-not $py) {
    Bad "Python 3 not found. (The 'python' that opens the Microsoft Store doesn't count.)"
    Winget-Install "Python.Python.3.12" "Python 3.12"
    foreach ($c in @("python", "py")) { if (Has $c) { $py = $c } }
    if (-not $py) { Bad "Close this window, open a NEW PowerShell, and run the script again."; exit 1 }
    Ok "Python installed"
}

# ---------- 3. Claude Code ----------
Say "Step 3/5  Claude Code" Cyan
if (Has "claude") { Ok ("Claude Code " + (claude --version)) }
else {
    Bad "Claude Code not found."
    Say "  Install it with the official command (copy into PowerShell):"
    Say "      irm https://claude.ai/install.ps1 | iex" White
    Say "  Then open a NEW PowerShell window, run 'claude' once to log in, and run this script again."
    exit 1
}

# ---------- 4. Plugin ----------
Say "Step 4/5  pka-team plugin" Cyan
$markets = (claude plugin marketplace list 2>&1) | Out-String
if ($markets -match "pka-marketplace") {
    Ok "Marketplace already added. Updating it..."
    claude plugin marketplace update pka-marketplace | Out-Null
} else {
    claude plugin marketplace add $Repo
}
$installed = (claude plugin list 2>&1) | Out-String
if ($installed -match "pka-team") {
    claude plugin update $Plugin | Out-Null
    Ok "pka-team already installed (updated to latest)"
} else {
    claude plugin install $Plugin
    Ok "pka-team installed"
}

# ---------- 5. PKA folder ----------
Say "Step 5/5  Your PKA folder" Cyan
Say "  Tip: put it inside OneDrive or Google Drive to share it with your Mac."
$pka = Read-Host "  Folder path (press Enter for $DefaultPKA)"
if ([string]::IsNullOrWhiteSpace($pka)) { $pka = $DefaultPKA }
New-Item -ItemType Directory -Force -Path $pka | Out-Null
Ok "Folder ready: $pka"

Say ""
Say "=== All done! ===" Green
Say "Next:"
Say "  1. cd `"$pka`""
Say "  2. claude"
Say "  3. type:  /pka-team:setup        (first time only - skip if the folder came from your Mac)"
Say "  4. restart Claude Code, then try /pka-team:status"
Say ""
Say "Remember: don't open the same PKA folder on Mac and Windows at the same time." Yellow
