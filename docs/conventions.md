# Git Commit Conventions

## Conventional Commits

This repo follows the [Conventional Commits specification](https://www.conventionalcommits.org/).

### Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Subject:** Max 50 chars, imperative mood, no period
**Body:** Optional, explains motivation and context
**Footer:** Breaking changes, issue references

### Types

| Type | Meaning |
|------|---------|
| `feat` | New feature |
| `fix` | Bug fix |
| `docs` | Documentation changes |
| `style` | Code style (formatting, whitespace) |
| `refactor` | Code refactor (no feature, no fix) |
| `perf` | Performance improvement |
| `test` | Adding or fixing tests |
| `build` | Build system or dependency changes |
| `ci` | CI/CD changes |
| `chore` | Other changes (no prod code change) |
| `revert` | Revert a previous commit |

### Scopes

| Scope | Purpose |
|-------|---------|
| `server` | General server maintenance |
| `backup` | Backup automation |
| `monitoring` | Health checks, monitoring |
| `network` | Network configuration |
| `system` | System configuration |
| `config` | Configuration management |
| `docs` | Documentation |

### Examples

```
feat(monitoring): add server health check script

Adds a comprehensive health check that monitors CPU, memory,
disk, and network connectivity. Outputs summary to stdout
and optionally writes to a log file.

Closes #1
```

```
fix(server): correct log rotation path in cron job

The cron job was pointing to /var/log/old instead of /var/log/.
Updated the path to match the actual directory structure.
```

```
chore(deps): update python dependencies

- requests: 2.31.0 → 2.32.0
- pyyaml: 6.0.1 → 6.0.2
```

### Pre-commit Hook

A pre-commit hook is provided in `.husky/pre-commit` (or `scripts/.pre-commit`) that:
- Checks commit message format
- Runs linting on scripts (if available)
- Checks for accidentally committed secrets
