# GitHub CLI Setup & PR Creation Guide

## Quick Start (5 minutes)

### 1. Install GitHub CLI

**macOS:**
```bash
brew install gh
```

**Windows (Chocolatey):**
```bash
choco install gh
```

**Windows (Scoop):**
```bash
scoop install gh
```

**Windows (Direct Download):**
- Visit: https://github.com/cli/cli/releases
- Download the .msi or .exe file

**Linux (Ubuntu/Debian):**
```bash
curl -fsSL https://cli.github.com/packages/githubcli-archive-keyring.gpg | sudo dd of=/usr/share/keyrings/githubcli-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null
sudo apt update
sudo apt install gh
```

**Linux (Fedora/RHEL/CentOS):**
```bash
sudo dnf install gh
```

### 2. Verify Installation

```bash
gh --version
```

### 3. Authenticate

```bash
gh auth login
```

**Prompts:**
1. "What account do you want to log into?" → GitHub.com
2. "What is your preferred protocol?" → HTTPS
3. "Authenticate Git with your GitHub credentials?" → Yes
4. "How would you like to authenticate?" → Login with a web browser (Recommended)

A browser window will open. Click "Authorize github-cli" and you're done!

### 4. Verify Authentication

```bash
gh auth status
```

You should see:
```
Logged in to github.com as archirme
Git operations use HTTPS protocol
```

## Create the Pull Request

### Option A: From Repository Directory

```bash
cd /path/to/GenAITestRepo
gh pr create \
  --title "Add comprehensive unit tests with fixture cleanup" \
  --body-file PR_DESCRIPTION.md \
  --base main
```

### Option B: Specify Repository

```bash
gh pr create \
  --repo archirme/GenAITestRepo \
  --head feature/add-unit-tests \
  --base main \
  --title "Add comprehensive unit tests with fixture cleanup" \
  --body-file PR_DESCRIPTION.md
```

## Success!

After running the command, you'll see:

```
Creating pull request for archirme:feature/add-unit-tests into main in archirme/GenAITestRepo

https://github.com/archirme/GenAITestRepo/pull/X
```

Your PR has been created! 🎉

## Useful Commands After Setup

```bash
# Check authentication status
gh auth status

# List all pull requests
gh pr list

# View a specific PR
gh pr view <PR_NUMBER>

# Check PR status and checks
gh pr checks <PR_NUMBER>

# Merge a PR
gh pr merge <PR_NUMBER>

# Close a PR
gh pr close <PR_NUMBER>

# Add a comment to PR
gh pr comment <PR_NUMBER> --body "Your comment here"
```

## Troubleshooting

**"gh: command not found"**
- Restart your terminal or computer
- Verify installation: `gh --version`
- Try reinstalling if still not found

**Authentication failed**
```bash
# Logout and try again
gh auth logout
gh auth login
```

**Need to switch accounts**
```bash
gh auth logout
gh auth login
```

## PR File Reference

The PR description is in: `PR_DESCRIPTION.md`

Contains:
- Summary of changes
- All 6 code review fixes
- Test metrics (34 tests, 96% coverage)
- Instructions on how to test
- No breaking changes

## Additional Resources

- GitHub CLI Documentation: https://cli.github.com/manual
- GitHub CLI GitHub Repo: https://github.com/cli/cli
- GitHub Docs: https://docs.github.com/cli
