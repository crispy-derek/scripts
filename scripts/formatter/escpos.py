#!/usr/bin/env python3
"""
ESC/POS receipt printer formatter for the news ticker.

Generates raw ESC/POS byte sequences for thermal receipt printers
(Epson TM-T88, Star TSP100, etc.) from structured news/weather data.

Usage:
    from formatter.escpos import build_escpos_text
    data = build_escpos_text(headlines, weather)
    with open('/dev/usb/lp0', 'wb') as f:
        f.write(data)
"""

from __future__ import annotations

import datetime
import io
from typing import Any

# ── ESC/POS command bytes ───────────────────────────────────────────
_INIT     = b"\x1B@"          # ESC @  Initialize printer
_ALIGN_L  = b"\x1Ba\x00"      # ESC a 0  Left alignment
_ALIGN_C  = b"\x1Ba\x01"      # ESC a 1  Center alignment
_ALIGN_R  = b"\x1Ba\x02"      # ESC a 2  Right alignment

# GS ! (0x1D 0x21) – Character size + print mode
#   Bit 0-1:   normal/double-height (0) or double-width (4)
#   Bit 2-3:   double-height+width (3)
#   Bit 4:     bold (1<<4)
_SIZE_SM      = b"\x1D!\x00"  # Normal size
_SIZE_SM_B    = b"\x1D!\x10"  # Normal + bold
_SIZE_DM      = b"\x1D!\x03"  # Double-height + double-width
_SIZE_DM_B    = b"\x1D!\x13"  # Double-height + double-width + bold
_SIZE_HALF    = b"\x1D!\x01"  # Half-height / reduced size

_CUT          = b"\x1DV\x01"  # GS V 01  Partial cut
_FEED         = b"\x0A"       # LF  Print & line feed
_FEED_BIG     = b"\x0A" * 4   # Several line feeds
_FEED_CUT     = b"\x0A" * 6 + b"\x1DV\x01"  # Feed + cut

# GS k (0x1D 0x6B) – Bit-image (for logos, optional)
# GS & (0x1D 0x26) – Download bit-image
# We skip images for now; plain text only.


# ── Helpers ─────────────────────────────────────────────────────────
def _bold(text: str) -> bytes:
    """Wrap text in bold ESC/POS mode."""
    return _SIZE_DM_B + text.encode("utf-8") + _SIZE_SM


def _line(text: str) -> bytes:
    """Single non-bold line, centered by default."""
    return _ALIGN_C + text.encode("utf-8") + _FEED


def _left(text: str) -> bytes:
    """Left-aligned line."""
    return _ALIGN_L + text.encode("utf-8") + _FEED


def _separator() -> bytes:
    """Dashed separator line."""
    return _ALIGN_C + b"-" * 32 + _FEED


def _small(text: str) -> bytes:
    """Half-height reduced-size text."""
    return _SIZE_HALF + _ALIGN_L + text.encode("utf-8") + _FEED


def _small_centered(text: str) -> bytes:
    return _SIZE_HALF + _ALIGN_C + text.encode("utf-8") + _FEED


def _right(text: str) -> bytes:
    """Right-aligned line."""
    return _ALIGN_R + text.encode("utf-8") + _FEED


# ── Public API ──────────────────────────────────────────────────────
def build_escpos_text(
    headlines: list[dict[str, str]],
    weather: list[dict[str, Any]],
) -> bytes:
    """
    Build a complete ESC/POS receipt for the news ticker.

    Parameters
    ----------
    headlines : list[dict]
        Each dict has keys: 'title', 'summary', 'source'.
    weather : list[dict]
        Each dict has keys: 'location', 'temp', 'condition', etc.
        (empty list = no weather section)

    Returns
    -------
    bytes
        Raw ESC/POS command stream ready for a thermal printer.
    """
    buf = io.BytesIO()

    # ── INIT ────────────────────────────────────────────────────────
    buf.write(_INIT)

    # ── HEADER: title ───────────────────────────────────────────────
    buf.write(_SIZE_DM_B + _ALIGN_C)
    buf.write("NEWS TICKER".encode("utf-8") + _FEED)
    buf.write(_SIZE_SM)
    buf.write(_ALIGN_C)

    # ── DATE / TIME ─────────────────────────────────────────────────
    now = datetime.datetime.now().strftime("%Y-%m-%d  %H:%M:%S CST")
    buf.write(now.encode("utf-8") + _FEED)
    buf.write(_FEED)  # blank line

    # ── WEATHER SECTION ─────────────────────────────────────────────
    if weather:
        buf.write(_separator())
        for w in weather:
            location = w.get("location", "Local")
            temp = w.get("temp", "?")
            condition = w.get("condition", "")
            line = f"  {location}  {temp}°F  {condition}"
            buf.write(_small_centered(line.strip()))
        buf.write(_FEED)

    # ── HEADLINES ───────────────────────────────────────────────────
    buf.write(_separator())
    buf.write(_bold("HEADLINES") + _FEED)

    for i, item in enumerate(headlines, 1):
        title = item.get("title", "No title")
        summary = item.get("summary", "")
        source = item.get("source", "")

        buf.write(_separator())
        # Headline number + title (bold)
        buf.write(_bold(f"#{i}  {title}") + _FEED)
        # Summary (smaller)
        if summary:
            buf.write(_small(summary))
        # Source (right-aligned, tiny)
        if source:
            buf.write(_right(f"Source: {source}"))

        buf.write(_FEED)  # spacing between headlines

    # ── FOOTER ──────────────────────────────────────────────────────
    buf.write(_separator())
    buf.write(_small_centered("--- End of Receipt ---"))
    buf.write(_small_centered("Powered by zombie"))
    buf.write(_FEED_CUT)  # final feeds + cut command

    return buf.getvalue()


# ── CLI ─────────────────────────────────────────────────────────────
if __name__ == "__main__":
    import sys

    # Mock data for testing
    MOCK_HEADLINES = [
        {
            "title": "Local Library Reopens After Renovation",
            "summary": "The downtown branch reopened today with new reading rooms and extended hours.",
            "source": "City Gazette",
        },
        {
            "title": "Tech Startup Raises $12M Series A",
            "summary": "AI-powered document processing startup SecuriDoc lands major funding round.",
            "source": "TechWire",
        },
        {
            "title": "Winter Storm Warning in Effect",
            "summary": "Heavy snow expected overnight; schools may close Monday if accumulation exceeds 6 inches.",
            "source": "NWS Springfield",
        },
    ]

    MOCK_WEATHER = [
        {
            "location": "Springfield",
            "temp": 28,
            "condition": "Snow",
        },
        {
            "location": "Chatham",
            "temp": 31,
            "condition": "Cloudy",
        },
    ]

    data = build_escpos_text(MOCK_HEADLINES, MOCK_WEATHER)
    print(f"[escpos] Generated {len(data)} bytes")

    # If output/ directory exists, write to file; else print hex
    output_dir = "output"
    try:
        import os
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "test.bin")
        with open(path, "wb") as f:
            f.write(data)
        print(f"[escpos] Wrote {len(data)} bytes to {path}")
    except Exception:
        pass

    # Print first 128 bytes as hex for inspection
    print(f"\n[escpos] First 128 bytes (hex):")
    for i in range(0, min(128, len(data)), 16):
        hex_str = " ".join(f"{b:02X}" for b in data[i : i + 16])
        ascii_str = "".join(chr(b) if 32 <= b < 127 else "." for b in data[i : i + 16])
        print(f"  {i:04X}: {hex_str:<48s} |{ascii_str}|")
