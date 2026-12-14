#!/bin/bash
# format_receipt.sh — Format text for Epson TM-m30 receipt printer
# Usage: format_receipt.sh <text_file> | lpr -P RECEIPT
#
# Aligns text to 58mm receipt paper (32 chars wide, centered by default)

set -euo pipefail

WIDTH=32
PADDING=$((WIDTH / 2))

center() {
    local line="$1"
    local len=${#line}
    local padding=$(( (WIDTH - len) / 2 ))
    if [ "$padding" -lt 0 ]; then padding=0; fi
    printf "%${padding}s%-*s\n" "" "$((len + (WIDTH - len) % 2))" "$line"
}

left() {
    local line="$1"
    printf "%-${WIDTH}s\n" "$line"
}

right() {
    local line="$1"
    printf "%${WIDTH}s\n" "$line"
}

separator() {
    printf "%0.s-" $(seq 1 $WIDTH); echo
}

# Read from stdin or file
if [ -n "${1:-}" ]; then
    input=$(cat "$1")
else
    input=$(cat)
fi

echo "$input" | while IFS= read -r line; do
    # Skip empty lines (printer will add line spacing)
    if [ -z "$line" ]; then
        echo ""
    elif echo "$line" | grep -qE '^(---|===|\*{3})$'; then
        separator
    else
        center "$line"
    fi
done
