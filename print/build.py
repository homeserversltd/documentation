#!/usr/bin/env python3
"""Build the locally sourced print guides with headless Chromium."""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APPLIANCES = ("hometv", "homesi", "homeserver")


def page_count(path):
    pdfinfo = shutil.which("pdfinfo")
    if not pdfinfo:
        return "page count unavailable (install pdfinfo)"
    result = subprocess.run([pdfinfo, str(path)], text=True, capture_output=True)
    if result.returncode:
        return "page count unavailable (pdfinfo failed)"
    for line in result.stdout.splitlines():
        if line.startswith("Pages:"):
            return f"{line.split(':', 1)[1].strip()} pages"
    return "page count unavailable (pdfinfo omitted Pages)"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("appliances", nargs="+", choices=(*APPLIANCES, "all"))
    parser.add_argument("--booklet", action="store_true", help="also impose with pdfjam")
    args = parser.parse_args()
    selected = list(dict.fromkeys(
        name for item in args.appliances
        for name in (APPLIANCES if item == "all" else (item,))
        if item != "all" or (ROOT / name / "index.html").is_file()
    ))
    missing = [name for name in selected if not (ROOT / name / "index.html").is_file()]
    if missing:
        parser.error("guide source not yet available: " + ", ".join(missing))
    if not selected:
        parser.error("no guide sources are available")
    browser = next((path for name in ("chromium", "chromium-browser", "google-chrome")
                    if (path := shutil.which(name))), None)
    if not browser:
        parser.error("Chromium or Google Chrome is required")
    pdfjam = shutil.which("pdfjam") if args.booklet else None
    if args.booklet and not pdfjam:
        parser.error("--booklet requires pdfjam; install it and try again")
    output_dir = ROOT / "dist"
    output_dir.mkdir(exist_ok=True)
    try:
        for name in selected:
            source = ROOT / name / "index.html"
            output = output_dir / f"{name}-manual.pdf"
            subprocess.run([browser, "--headless", "--no-sandbox", "--disable-gpu",
                            f"--print-to-pdf={output}", "--no-pdf-header-footer",
                            source.as_uri()], check=True, timeout=120)
            print(f"{output} ({page_count(output)})", flush=True)
            if pdfjam:
                booklet = output_dir / f"{name}-booklet.pdf"
                subprocess.run([pdfjam, "--booklet", "true", "--landscape", str(output),
                                "--outfile", str(booklet)], check=True)
                print(f"{booklet} ({page_count(booklet)})", flush=True)
    except (OSError, subprocess.SubprocessError) as exc:
        print(f"Build failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
