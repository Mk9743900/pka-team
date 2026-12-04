#!/usr/bin/env bash
# ============================================================
#  pka-team: Mac setup
#  Run in Terminal:   bash setup-mac.sh
#
#  What it does:
#    1. Checks Git, Python 3 and Claude Code
#    2. Adds the pka-team plugin from GitHub to Claude Code
#    3. Creates your PKA folder
# ============================================================
set -e
REPO="Mk9743900/pka-team"
PLUGIN="pka-team@pka-marketplace"
DEFAULT_PKA="$HOME/PKA"

ok()  { printf "  \033[32m[OK]\033[0m  %s\n" "$1"; }
bad() { printf "  \033[33m[!!]\033[0m  %s\n" "$1"; }
step(){ printf "\n\033[36m%s\033[0m\n" "$1"; }

printf "\n\033[36m=== pka-team setup for Mac ===\033[0m\n"

step "Step 1/5  Git + Python (Apple's Command Line Tools)"
if ! xcode-select -p >/dev/null 2>&1; then
  bad "Command Line Tools missing. A window will open: click Install, wait, then run this script again."
  xcode-select --install || true
  exit 1
fi
ok "$(git --version)"

step "Step 2/5  Python 3"
if command -v python3 >/dev/null 2>&1 && python3 --version >/dev/null 2>&1; then
  ok "$(python3 --version)"
else
  bad "Python 3 not found. Install it from python.org (or: brew install python), then run this again."
  exit 1
fi

step "Step 3/5  Claude Code"
if command -v claude >/dev/null 2>&1; then
  ok "Claude Code $(claude --version)"
else
  bad "Claude Code not found. Install it with the official command:"
  echo  "      curl -fsSL https://claude.ai/install.sh | bash"
  echo  "  Then open a NEW Terminal, run 'claude' once to log in, and run this script again."
  exit 1
fi

step "Step 4/5  pka-team plugin"
if claude plugin marketplace list 2>/dev/null | grep -q "pka-marketplace"; then
  claude plugin marketplace update pka-marketplace >/dev/null && ok "Marketplace updated"
else
  claude plugin marketplace add "$REPO"
fi
if claude plugin list 2>/dev/null | grep -q "pka-team"; then
  claude plugin update "$PLUGIN" >/dev/null && ok "pka-team already installed (updated to latest)"
else
  claude plugin install "$PLUGIN" && ok "pka-team installed"
fi

step "Step 5/5  Your PKA folder"
echo "  Tip: put it inside Google Drive / OneDrive to share it with your Windows laptop."
read -r -p "  Folder path (press Enter for $DEFAULT_PKA): " PKA
PKA="${PKA:-$DEFAULT_PKA}"
PKA="${PKA/#\~/$HOME}"
mkdir -p "$PKA"
ok "Folder ready: $PKA"

printf "\n\033[32m=== All done! ===\033[0m\nNext:\n"
echo "  1. cd \"$PKA\""
echo "  2. claude"
echo "  3. type:  /pka-team:setup     (first time only)"
echo "  4. restart Claude Code, then try /pka-team:status"
printf "\n\033[33mRemember: don't open the same PKA folder on Mac and Windows at the same time.\033[0m\n"
