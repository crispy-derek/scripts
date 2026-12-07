# crispy-derek/scripts

Server automation scripts, config management, and infrastructure tooling.

## Overview

This repository holds everything related to zombie (Raspberry Pi 4, Debian 13 trixie) and the broader homelab setup.

## Contents

```
scripts/
├── README.md              # You are here
├── .gitignore
├── .gitattributes
├── .gitmessage            # Commit message template
├── scripts/               # Automation scripts
│   ├── server/            # Server maintenance scripts
│   ├── backup/            # Backup automation
│   ├── monitoring/        # Health check and monitoring
│   ├── network/           # Network management
│   └── system/            # System configuration
├── configs/               # Configuration files (non-sensitive)
│   ├── systemd/           # Service unit overrides
│   ├── cron/              # Crontab exports
│   └── network/           # Network config snippets
└── docs/                  # Documentation
    ├── branching.md       # Branch strategy
    ├── conventions.md     # Git commit conventions
    └── runbooks/          # Operational runbooks
```

## Branching Strategy

See [docs/branching.md](docs/branching.md) for the full branching model.

**TL;DR:** `main` is protected. Feature work uses `feature/<name>`. Critical fixes use `hotfix/<name>`.

## Commit Conventions

We follow [Conventional Commits](https://www.conventionalcommits.org/):

```
type(scope): description

Optional body.

Fixes #123
```

**Types:** `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, `revert`

## What Goes in Git vs. Local

**IN GIT:**
- Automation scripts and runbooks
- Configuration templates (non-sensitive)
- Documentation
- System state exports (logs are excluded)

**NOT IN GIT (local only):**
- Secrets, passwords, keys, tokens
- Raw log files
- Cache files and temporary data
- Database dumps
- Large binary files

## Zombie Server

- **Host:** `zombie` (10.10.10.230)
- **OS:** Raspberry Pi 4, Debian 13 trixie (arm64)
- **SSH:** Key-based, `derek` user
- **Disk:** 128GB microSD (103GB free)
- **Network:** WiFi, static DHCP reservation

## Quick Start

```bash
# Clone the repo
git clone git@github.com:crispy-derek/scripts.git
cd scripts

# Run a server health check
./scripts/monitoring/health-check.sh
```

## License

MIT
