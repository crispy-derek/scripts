# Zombie Server Assessment

## Server Profile

| Field | Value |
|-------|-------|
| Hostname | `zombie` |
| IP Address | 10.10.10.230 |
| Architecture | Raspberry Pi 4, arm64 (aarch64) |
| OS | Debian 13 trixie (13.8) |
| Kernel | Linux (Raspberry Pi) |
| CPU | 4 cores |
| Storage | 128GB microSD (103GB free) |
| Network | WiFi, static DHCP reservation |
| User | `derek` (sudo NOPASSWD limited) |

## Sudo Permissions

```
(ALL : ALL) ALL                          # requires password
(ALL) NOPASSWD: /usr/bin/systemctl restart *  # passwordless restart
(ALL) NOPASSWD: /usr/bin/apt-get update          # passwordless apt update
```

**Implication:** Package installation requires password — cannot be done non-interactively.

## Git Status

| Component | Status |
|-----------|--------|
| `git` installed | ❌ Not installed |
| SSH key | ❌ No key pair (only authorized_keys for incoming) |
| `.gitconfig` | ❌ Not configured |
| GitHub access | ✅ From Mac via SSH |
| `gh` CLI | ❌ Not authenticated on Mac |

## SSH Connectivity

| Direction | Status | Notes |
|-----------|--------|-------|
| Mac → zombie | ✅ Working | Key-based auth via `~/.ssh/id_rsa` |
| zombie → GitHub | ❌ Not configured | No SSH key on zombie |
| Mac → GitHub | ✅ Working | `git@github.com:crispy-derek/scripts.git` |

## Recommendations

### Immediate (Priority 1)
1. **Install git on zombie** — Requires interactive `sudo apt-get install git`
2. **Generate SSH key on zombie** — For GitHub push/pull without credentials
3. **Add SSH public key to GitHub** — In Settings → SSH Keys

### Short-term (Priority 2)
4. **Configure git user identity** — `user.name` and `user.email`
5. **Clone the scripts repo** — `git@github.com:crispy-derek/scripts.git`
6. **Install pre-commit hook** — For secret detection

### Medium-term (Priority 3)
7. **Set up GPG signing** — For signed commits
8. **Create automation scripts** — Backup, monitoring, health checks
9. **Configure log rotation** — Manage disk space on microSD

### Long-term (Priority 4)
10. **Set up automated backups** — External USB drive backups
11. **Configure monitoring** — Uptime, disk health, service checks
12. **Document runbooks** — Common operations and troubleshooting

## Repository Structure

```
~/projects/crispy-derek/ (zombie workspace)
├── scripts/             # Cloned from GitHub
│   ├── README.md
│   ├── .gitignore
│   ├── .gitattributes
│   ├── .gitmessage
│   ├── docs/
│   │   ├── branching.md
│   │   └── conventions.md
│   └── scripts/
│       ├── monitoring/
│       │   └── health-check.sh
│       └── server/
│           └── setup-git.sh
└── local/               # Not in git — sensitive data
    ├── secrets/
    ├── backups/
    └── custom-configs/
```
