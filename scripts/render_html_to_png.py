#!/usr/bin/env python3
"""Render a local HTML file to PNG using Chrome/Chromium headless."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


MAC_CHROME = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
COMMAND_CANDIDATES = [
    MAC_CHROME,
    "google-chrome",
    "google-chrome-stable",
    "chromium",
    "chromium-browser",
    "chrome",
]


def find_browser() -> str | None:
    if MAC_CHROME.exists():
        return str(MAC_CHROME)
    for candidate in COMMAND_CANDIDATES[1:]:
        found = shutil.which(candidate)
        if found:
            return found
    return None


def file_url(path: Path) -> str:
    return path.resolve().as_uri()


def render(input_html: Path, output_png: Path, width: int, height: int) -> None:
    browser = find_browser()
    if not browser:
        raise RuntimeError(
            "No Chrome/Chromium renderer found. Install Google Chrome or Chromium, "
            "then rerun this script."
        )

    if not input_html.exists():
        raise FileNotFoundError(f"Input HTML not found: {input_html}")

    output_png.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        browser,
        "--headless",
        "--disable-gpu",
        "--hide-scrollbars",
        f"--window-size={width},{height}",
        f"--screenshot={str(output_png.resolve())}",
        file_url(input_html),
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        stderr = result.stderr.strip()
        stdout = result.stdout.strip()
        details = stderr or stdout or "unknown renderer error"
        raise RuntimeError(f"Chrome screenshot failed: {details}")
    if not output_png.exists() or output_png.stat().st_size == 0:
        raise RuntimeError(f"Renderer did not create a valid PNG: {output_png}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Render HTML onepager to PNG.")
    parser.add_argument("input_html", type=Path)
    parser.add_argument("output_png", type=Path)
    parser.add_argument("--width", type=int, default=1440)
    parser.add_argument("--height", type=int, default=1920)
    args = parser.parse_args()

    try:
        render(args.input_html, args.output_png, args.width, args.height)
    except Exception as exc:  # noqa: BLE001 - CLI should report any actionable failure.
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(f"Rendered {args.output_png} ({args.width}x{args.height})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
