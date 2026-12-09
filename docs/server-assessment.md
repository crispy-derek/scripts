# Zombie Server Assessment

## Hardware Profile
- **Platform:** Raspberry Pi 4 Model B
- **CPU:** BCM2711, Quad-core Cortex-A72 (ARMv8) 1.5GHz
- **RAM:** 4GB LPDDR4
- **Storage:** 128GB microSD card
- **OS:** Debian 13 (trixie), arm64
- **Kernel:** Linux 6.12.x
- **Network:** WiFi 802.11ac

## Software Stack
| Component          | Purpose                    |
|--------------------|----------------------------|
| Paperless-ngx      | Document management & OCR  |
| Tesseract          | OCR engine                 |
| Samba              | SMB/CIFS network shares    |
| Fail2Ban           | SSH brute force protection |
| UFW                | Firewall                   |
| Docker             | Container runtime          |
| inotifywait        | File system event monitoring|
| Unattended-upgrades| Security patch automation  |

## File Cabinet (Primary Storage)
Location: `/srv/file-cabinet/`
- Current collection: ~100 files
- Growth: ~20-50 new files/month expected
- Categories: docs, photos, tax, media

## Security
- SSH key-based auth only
- Fail2Ban active (SSH brute force protection)
- UFW firewall enabled
- No password authentication

## Recommendations
1. Add external USB drive for backup target
2. Configure Paperless-ngx with OCR languages (eng, fra)
3. Set up automated backups to external storage
4. Consider UPS for power protection
5. Enable SNMP monitoring for remote health checks

## Git Workflow
- Repo: `git@github.com:crispy-derek/scripts.git`
- Branch strategy: main + feature branches
- Commit format: Conventional Commits
- SSH key: id_rsa (registered on GitHub)
- Config location: `server/zombie/`
