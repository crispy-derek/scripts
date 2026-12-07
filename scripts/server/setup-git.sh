#!/bin/bash
# ============================================
# Zombie Server — Setup Script
# Runs on zombie to initialize git workflow
# Usage: bash /tmp/setup-git.sh
# ============================================
set -euo pipefail

echo "=== Zombie Git Setup ==="
echo "Date: $(date)"
echo ""

# Step 1: Install git
echo "[1/6] Installing git..."
sudo apt-get update -qq
sudo apt-get install -y git

# Step 2: Configure git user identity
echo "[2/6] Configuring git identity..."
git config --global user.name "derek"
git config --global user.email "dnwilliams2@mail.bradley.edu"
git config --global core.autocrlf input
git config --global core.eol lf
git config --global init.defaultBranch main
echo "   user.name = derek"
echo "   user.email = dnwilliams2@mail.bradley.edu"

# Step 3: Clone the scripts repo
echo "[3/6] Cloning scripts repo..."
mkdir -p ~/projects
cd ~/projects
if [ -d "scripts" ]; then
    echo "   scripts/ already exists, pulling latest..."
    cd scripts
    git pull
else
    git clone git@github.com:crispy-derek/scripts.git
    cd scripts
fi

# Step 4: Install commit message template
echo "[4/6] Setting up commit message template..."
git config commit.template .gitmessage

# Step 5: Install pre-commit hook
echo "[5/6] Installing pre-commit hook..."
if [ ! -f .git/hooks/pre-commit ]; then
    cat > .git/hooks/pre-commit << 'HOOK'
#!/bin/bash
# Pre-commit hook: check for accidentally committed secrets
COMMIT_FILES=$(git diff --cached --name-only --diff-filter=ACM)

# Check for secrets
SECRETS_PATTERN="password|secret|token|api_key|private_key|credentials"
FOUND_SECRETS=$(grep -rilE "$SECRETS_PATTERN" $COMMIT_FILES 2>/dev/null || true)

if [ -n "$FOUND_SECRETS" ]; then
    echo "WARNING: Potential secrets detected in staged files:"
    echo "$FOUND_SECRETS"
    echo "Review carefully before committing."
    # Uncomment below to BLOCK secret commits:
    # echo "ABORT: Secrets found. Remove them or use --no-verify."
    # exit 1
fi

# Check for log files
LOG_PATTERN="\.log$|/var/log/|syslog"
FOUND_LOGS=$(grep -rilE "$LOG_PATTERN" $COMMIT_FILES 2>/dev/null || true)
if [ -n "$FOUND_LOGS" ]; then
    echo "WARNING: Log files may have been staged:"
    echo "$FOUND_LOGS"
fi

echo "Pre-commit checks passed."
exit 0
HOOK
    chmod +x .git/hooks/pre-commit
    echo "   Hook installed"
else
    echo "   Hook already exists, skipping"
fi

# Step 6: Verify
echo "[6/6] Verifying setup..."
echo "   Git version: $(git --version)"
echo "   User: $(git config user.name) <$(git config user.email)>"
echo "   Repo: $(git remote -v | head -1 | awk '{print $2}')"
echo "   Branch: $(git branch --show-current)"
echo ""
echo "=== Setup Complete ==="
echo ""
echo "Next steps:"
echo "  1. cd ~/projects/scripts"
echo "  2. git checkout -b feature/first-script"
echo "  3. Add your scripts"
echo "  4. git add -A && git commit -m 'feat: add initial script'"
echo "  5. git push -u origin feature/first-script"
echo "  6. gh pr create --title 'feat: add initial script'"
