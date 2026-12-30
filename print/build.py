#!/usr/bin/env python3
"""Build the locally sourced print guides with headless Chromium."""
import argparse
import math
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APPLIANCES = ("hometv", "homesi", "homeserver")
REVISION_FORMAT = "%Y-%m-%d"
STAMP_FORMAT = "%Y-%m-%d %H:%M UTC"


def parse_date(value, fmt, expected):
    try:
        if datetime.strptime(value, fmt).strftime(fmt) == value:
            return value
    except ValueError:
        pass
    raise argparse.ArgumentTypeError(f"expected {expected}")


def last_revision(appliance, fallback):
    git = shutil.which("git")
    if not git:
        return fallback
    result = subprocess.run(
        [git, "log", "-1", "--format=%cs", "--", f"print/{appliance}", "print/theme.css"],
        cwd=ROOT.parent, text=True, capture_output=True,
    )
    return result.stdout.strip() or fallback


def page_count_int(path):
    pdfinfo = shutil.which("pdfinfo")
    if not pdfinfo:
        return None
    result = subprocess.run([pdfinfo, str(path)], text=True, capture_output=True)
    if result.returncode:
        return None
    for line in result.stdout.splitlines():
        if line.startswith("Pages:"):
            try:
                return int(line.split(":", 1)[1].strip())
            except ValueError:
                return None
    return None


def page_count(path):
    n = page_count_int(path)
    if n is None:
        return "page count unavailable"
    return f"{n} pages"


def render_manual(browser, source, output, version, revision_date, printed_at):
    html = source.read_text(encoding="utf-8")
    stamps = {
        "{{MANUAL_VERSION}}": version,
        "{{REVISION_DATE}}": revision_date,
        "{{PRINTED_AT}}": printed_at,
    }
    for token, value in stamps.items():
        if token not in html:
            raise RuntimeError(f"{source}: missing print placeholder {token}")
        html = html.replace(token, escape(value))
    if "{{" in html:
        raise RuntimeError(f"{source}: unresolved print placeholder")
    # The wordmark, stylesheet, and hookup diagram use relative URLs.
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=source.parent,
        prefix=".print-", suffix=".html", delete=False,
    ) as rendered:
        temp_path = Path(rendered.name)
        try:
            rendered.write(html)
            rendered.close()
            subprocess.run([browser, "--headless", "--no-sandbox", "--disable-gpu",
                            f"--print-to-pdf={output}", "--no-pdf-header-footer",
                            temp_path.as_uri()], check=True, timeout=120)
        finally:
            temp_path.unlink(missing_ok=True)


def impose_booklet_chromium(browser, source_pdf, booklet_pdf):
    """Impose an A4 portrait PDF into 2-up landscape A4 saddle-stitch spreads."""
    pdftoppm = shutil.which("pdftoppm")
    if not pdftoppm:
        raise RuntimeError("--booklet requires pdfjam or pdftoppm; install one and try again")
    with tempfile.TemporaryDirectory(prefix="booklet-") as tmp:
        tmp_dir = Path(tmp)
        # An A4 page shrinks by sqrt(2) in the spread, so render at >= 600 / sqrt(2) dpi.
        subprocess.run(
            [pdftoppm, "-png", "-r", "425", str(source_pdf), str(tmp_dir / "page")],
            check=True,
        )
        page_imgs = sorted(tmp_dir.glob("page-*.png"))
        if not page_imgs:
            raise RuntimeError("pdftoppm produced no page images")
        n = len(page_imgs)
        padded = max(4, math.ceil(n / 4) * 4)

        def img_tag(page_num):
            if 1 <= page_num <= n:
                return f'<img src="{page_imgs[page_num - 1].as_uri()}" alt="Page {page_num}">'
            return '<div class="blank"></div>'

        spreads = []
        for s in range(padded // 4):
            # Front sheet: [padded - 2s | 1 + 2s]
            # Back sheet:  [2 + 2s      | padded - 1 - 2s]
            front_l, front_r = padded - 2 * s, 1 + 2 * s
            back_l, back_r = 2 + 2 * s, padded - 1 - 2 * s
            spreads.append(
                f'<section class="spread"><div class="half">{img_tag(front_l)}</div>'
                f'<div class="half">{img_tag(front_r)}</div></section>'
            )
            spreads.append(
                f'<section class="spread"><div class="half">{img_tag(back_l)}</div>'
                f'<div class="half">{img_tag(back_r)}</div></section>'
            )

        html = (
            "<!doctype html><html><head><meta charset='utf-8'><style>"
            "@page { size: A4 landscape; margin: 0; }"
            "* { box-sizing: border-box; }"
            "html, body { margin: 0; padding: 0; background: #fff; }"
            ".spread { width: 297mm; height: 210mm; display: flex; break-after: page; overflow: hidden; }"
            ".spread:last-child { break-after: auto; }"
            ".half { width: 148.5mm; height: 210mm; display: flex; align-items: center; justify-content: center; overflow: hidden; }"
            ".half img { width: 100%; height: 100%; object-fit: contain; display: block; }"
            ".blank { width: 100%; height: 100%; background: #fff; }"
            "</style></head><body>"
            + "".join(spreads)
            + "</body></html>"
        )
        html_path = tmp_dir / "booklet.html"
        html_path.write_text(html, encoding="utf-8")
        subprocess.run(
            [
                browser,
                "--headless",
                "--no-sandbox",
                "--disable-gpu",
                f"--print-to-pdf={booklet_pdf}",
                "--no-pdf-header-footer",
                html_path.as_uri(),
            ],
            check=True,
            timeout=180,
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("appliances", nargs="+", choices=(*APPLIANCES, "all"))
    parser.add_argument(
        "--booklet",
        action="store_true",
        help="also emit a 2-up landscape folded booklet PDF (uses pdfjam if installed, else pdftoppm + Chromium)",
    )
    parser.add_argument(
        "--revision-date", metavar="YYYY-MM-DD",
        type=lambda value: parse_date(value, REVISION_FORMAT, "YYYY-MM-DD"),
        help="override the last-edited date from Git history",
    )
    parser.add_argument(
        "--printed-at", "--build-date", metavar="'YYYY-MM-DD HH:MM UTC'",
        type=lambda value: parse_date(value, STAMP_FORMAT, "YYYY-MM-DD HH:MM UTC"),
        help="override the UTC print timestamp (--build-date is an alias)",
    )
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
    output_dir = ROOT / "dist"
    try:
        version = "v" + (ROOT.parent / "VERSION").read_text(encoding="utf-8").strip()
        now = datetime.now(timezone.utc)
        printed_at = args.printed_at or now.strftime(STAMP_FORMAT)
        output_dir.mkdir(exist_ok=True)
        for name in selected:
            source = ROOT / name / "index.html"
            output = output_dir / f"{name}-manual.pdf"
            revision_date = args.revision_date or last_revision(name, now.strftime(REVISION_FORMAT))
            render_manual(browser, source, output, version, revision_date, printed_at)
            print(f"{output} ({page_count(output)})", flush=True)
            if args.booklet:
                booklet = output_dir / f"{name}-booklet.pdf"
                if pdfjam:
                    subprocess.run([pdfjam, "--booklet", "true", "--landscape", str(output),
                                    "--outfile", str(booklet)], check=True)
                else:
                    impose_booklet_chromium(browser, output, booklet)
                print(f"{booklet} ({page_count(booklet)})", flush=True)
    except (OSError, RuntimeError, subprocess.SubprocessError) as exc:
        print(f"Build failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
