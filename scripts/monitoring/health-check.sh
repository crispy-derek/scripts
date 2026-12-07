#!/bin/bash
# ============================================
# Zombie Server — Health Check Script
# Reports CPU, memory, disk, network status
# Usage: ./scripts/monitoring/health-check.sh
# ============================================
set -euo pipefail

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

PASS="${GREEN}✓${NC}"
WARN="${YELLOW}⚠${NC}"
FAIL="${RED}✗${NC}"

echo "=== Zombie Health Check ==="
echo "Date: $(date)"
echo "Uptime: $(uptime -p 2>/dev/null || uptime)"
echo ""

# CPU
echo "--- CPU ---"
CPU_COUNT=$(nproc)
CPU_LOAD=$(awk '{print $1}' /proc/loadavg)
echo "Cores: ${CPU_COUNT}"
echo "Load (1m/5m/15m): ${CPU_LOAD}"
if awk -v load="$CPU_LOAD" -v cores="$CPU_COUNT" 'BEGIN { if (load/cores > 0.8) exit 1 }'; then
    echo -e "${FAIL} Load high (>${CPU_COUNT}x0.8)"
else
    echo -e "${PASS} Load OK"
fi
echo ""

# Memory
echo "--- Memory ---"
FREE_MEM=$(free -m | awk 'NR==2{printf "%d/%dMB (%.1f%%)", $3, $2, $3*100/$2}')
echo "Used: ${FREE_MEM}"
if awk 'NR==2{if ($3/$2 > 0.90) exit 1}'; then
    echo -e "${FAIL} Memory high (>90%)"
else
    echo -e "${PASS} Memory OK"
fi
echo ""

# Disk
echo "--- Disk ---"
while IFS= read -r line; do
    DEV=$(echo "$line" | awk '{print $1}')
    USE=$(echo "$line" | awk '{print $5}' | tr -d '%')
    MOUNT=$(echo "$line" | awk '{print $6}')
    if [ "$USE" -gt 90 ]; then
        echo -e "${FAIL} ${MOUNT}: ${line}"
    elif [ "$USE" -gt 80 ]; then
        echo -e "${WARN} ${MOUNT}: ${line}"
    else
        echo -e "${PASS} ${MOUNT}: ${line}"
    fi
done < <(df -h --total 2>/dev/null | grep -E '^(/\|total)' | grep -v tmpfs)
echo ""

# Network
echo "--- Network ---"
PING_RESULT=$(ping -c 1 -W 2 10.10.10.1 2>/dev/null && echo "reachable" || echo "unreachable")
echo "Gateway (10.10.10.1): ${PING_RESULT}"

# WiFi interface
IFACE=$(ip route | grep default | awk '{print $5}' | head -1)
if [ -n "$IFACE" ]; then
    IP=$(ip -4 addr show "$IFACE" | grep inet | awk '{print $2}')
    echo "WiFi (${IFACE}): ${IP:-no IP}"
fi
echo ""

echo "=== Check Complete ==="
