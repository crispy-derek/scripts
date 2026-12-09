# Zombie Server (Raspberry Pi 4)

## Hardware
- **Model:** Raspberry Pi 4 (4GB RAM, arm64)
- **OS:** Debian 13 trixie
- **Disk:** 128GB microSD
- **Network:** WiFi, static DHCP (10.10.10.230)

## Purpose
Personal digital file cabinet and automation server.

## Services
- **Paperless-ngx** — Document management & OCR
- **Samba** — Network shares (PublicShare, FileCabinet, Docs, Photos, Tax, Ingest)
- **Fail2Ban** — SSH brute force protection
- **UFW** — Firewall
- **Inotifywait** — File ingestion watch service

## File Cabinet Structure
```
/srv/file-cabinet/
├── docs/          — Scanned documents
├── photos/        — Photo archives
├── tax/           — Tax documents
├── media/         — Media files
├── ingest/        — Incoming files (watched by inotify)
├── staging/       — Processing queue
├── temp/          — Temporary workspace
└── backups/       — System backups
```

## Network Shares (Samba)
| Share       | Path                    | Purpose           |
|-------------|-------------------------|-------------------|
| PublicShare | /srv/file-cabinet       | Public read       |
| FileCabinet | /srv/file-cabinet       | Full access       |
| Docs        | /srv/file-cabinet/docs  | Documents         |
| Photos      | /srv/file-cabinet/photos| Photos            |
| Tax         | /srv/file-cabinet/tax   | Tax documents     |
| Ingest      | /srv/file-cabinet/ingest| File ingestion    |

## Automation
- **Unattended-upgrades** — Security patch automation
- **Server-update.sh** — Manual full system upgrade
- **Health check** — System monitoring script
- **Alert forwarder** — Notification forwarding

## Maintenance
- Updates: Automated (security), manual (full)
- Backups: Via `/srv/file-cabinet/backups/`
- Logs: Local only, excluded from git
