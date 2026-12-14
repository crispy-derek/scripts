#!/usr/bin/env python3
"""
main.py — News Ticker to ESC/POS Receipt Printer (stub for --test)

When the news aggregation layer is built, this becomes the main entry point.
For now, --test generates a mock receipt and sends it to the CUPS printer.

Usage:
    python3 main.py --test        # Print mock receipt
    python3 main.py --dry-run     # Print receipt bytes to stdout
    python3 main.py               # Run the news aggregation loop (future)
"""
import sys
import os
import argparse

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scripts.formatter.escpos import build_escpos_text

# ── Channels config ────────────────────────────────────────────────
def load_channels(path="configs/channels.yml"):
    """Load channels.yml config. Returns dict with channel settings."""
    import yaml
    with open(path) as f:
        return yaml.safe_load(f)

# ── Mock data for testing ──────────────────────────────────────────
MOCK_HEADLINES = [
    {
        "title": "Local Library Reopens After Renovation",
        "summary": "The downtown branch reopened today with new reading rooms and extended hours until 9 PM.",
        "source": "City Gazette",
    },
    {
        "title": "Tech Startup Raises $12M Series A",
        "summary": "AI-powered document processing startup SecuriDoc lands major funding round from regional VCs.",
        "source": "TechWire",
    },
    {
        "title": "Winter Storm Warning in Effect",
        "summary": "Heavy snow expected overnight; schools may close Monday if accumulation exceeds 6 inches.",
        "source": "NWS Springfield",
    },
]

MOCK_WEATHER = [
    {"location": "Springfield", "temp": 28, "condition": "Snow"},
    {"location": "Chatham", "temp": 31, "condition": "Cloudy"},
]


def print_receipt(data: bytes) -> None:
    """Send ESC/POS bytes to the CUPS printer queue."""
    printer_queue = "RECEIPT"
    # Use lpr to send raw ESC/POS bytes to the printer
    import subprocess
    result = subprocess.run(
        ["lpr", "-P", printer_queue],
        input=data,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if result.returncode == 0:
        print(f"[main] Print job sent to CUPS queue: {printer_queue}")
    else:
        print(f"[main] Print failed: {result.stderr.decode()}", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(description="News Ticker Receipt Printer")
    parser.add_argument("--test", action="store_true", help="Print mock receipt to printer")
    parser.add_argument("--dry-run", action="store_true", help="Print receipt bytes to stdout")
    args = parser.parse_args()

    if not args.test and not args.dry_run:
        print("[main] Use --test or --dry-run to generate a receipt")
        return

    # Load channels config if available
    channels_path = os.path.join(os.path.dirname(__file__), "configs", "channels.yml")
    if os.path.exists(channels_path):
        try:
            channels = load_channels(channels_path)
            receipt_channel = channels.get("channels", {}).get("receipt", {})
            if receipt_channel.get("enabled"):
                print(f"[main] Receipt channel enabled: {receipt_channel.get('name')}")
        except ImportError:
            print("[main] [WARN] PyYAML not installed, using defaults")
            channels = None
    else:
        channels = None

    # Generate receipt
    data = build_escpos_text(MOCK_HEADLINES, MOCK_WEATHER)
    print(f"[main] Generated {len(data)} bytes of ESC/POS data")

    if args.dry_run:
        sys.stdout.buffer.write(data)
        print(f"\n[main] Wrote {len(data)} bytes to stdout (redirect to file or printer)")
    elif args.test:
        print_receipt(data)
        print(f"[main] Receipt printed successfully ({len(data)} bytes)")


if __name__ == "__main__":
    main()
