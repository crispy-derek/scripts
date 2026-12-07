# Branching Strategy

## Overview

The `crispy-derek/scripts` repo uses a simplified Git flow model optimized for a single-maintainer homelab setup.

## Branch Model

```
main ────────────────────────────────────── protected
  ├── feature/<name> ──────────── temporary work
  ├── hotfix/<name> ───────────── urgent fixes
  └── release/<name> ──────────── (future, for major releases)
```

## Branch Naming

- **feature:** `feature/<short-desc>` — e.g., `feature/health-check`
- **hotfix:** `hotfix/<short-desc>` — e.g., `hotfix/cert-renewal`
- **release:** `release/v<version>` — e.g., `release/v1.0`
- **chore:** `chore/<description>` — e.g., `chore/update-deps`

## Workflow

### New Feature / Enhancement

```bash
# Start from latest main
git checkout main
git pull origin main

# Create feature branch
git checkout -b feature/health-check

# ... work on it ...

# Push and create PR
git push origin feature/health-check
gh pr create --title "feat(monitoring): add health check script" --body "..."
```

### Quick Fix (no PR needed)

```bash
# Direct push to main for trivial fixes
git checkout main
git pull origin main
git commit -am "fix(server): correct typo in log path"
git push origin main
```

**Trivial changes** (typos, whitespace, obvious bugs) can go straight to `main`.
**Everything else** gets a feature branch + PR.

## Commit Messages

All commits follow [Conventional Commits](https://www.conventionalcommits.org/):

```
type(scope): description

Optional body with motivation and context.

Fixes #<issue>
```

**Types:** `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, `revert`

**Scopes:** `server`, `backup`, `monitoring`, `network`, `system`, `config`, `docs`

## Rules

1. **`main` is the only permanent branch** — it must always be deployable
2. **Feature branches are short-lived** — merge within 1-2 days
3. **Always rebase main onto feature branches** — keep history linear
4. **No force-pushing to `main`** — unless absolutely necessary and communicated
5. **Use `.gitmessage` template** — `git config commit.template .gitmessage`
