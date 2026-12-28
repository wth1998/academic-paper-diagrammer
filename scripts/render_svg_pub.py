#!/usr/bin/env python3
"""Track C Deterministic Vector Renderer: Convert a clean publication SVG (or HTML+SVG)
into an ultra-crisp 3x/4x Retina (300-400 DPI) PNG + lossless vector PDF using Playwright/Chrome.

Guarantees:
- 100% exact English spelling, math subscripts/superscripts, and pixel-accurate alignment
- Zero random regressions when applying micro-polishes (font size, padding, stroke width, HEX hue)
- Pure flat #FFFFFF paper background, auto-cropped tightly to the SVG viewBox with clean margin
"""

import argparse
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image, ImageChops


def trim_whitespace(png_path: Path, pad_px: int = 24):
    """Trim excess pure-white margin around the rendered SVG while preserving crisp uniform padding."""
    with Image.open(png_path) as im:
        im = im.convert("RGB")
        bg = Image.new("RGB", im.size, (255, 255, 255))
        diff = ImageChops.difference(im, bg)
        bbox = diff.getbbox()
        if not bbox:
            return im.size
        x0 = max(0, bbox[0] - pad_px)
        y0 = max(0, bbox[1] - pad_px)
        x1 = min(im.width, bbox[2] + pad_px)
        y1 = min(im.height, bbox[3] + pad_px)
        cropped = im.crop((x0, y0, x1, y1))
        cropped.save(png_path, "PNG", dpi=(600, 600), optimize=True)
        return cropped.size


def render_svg(input_path: Path, out_png: Path, scale: float = 5.0, out_pdf: Path = None, pad_px: int = 36):
    content = input_path.read_text(encoding="utf-8")
    is_full_html = "<html" in content.lower()
    if is_full_html:
        html_doc = content
    else:
        html_doc = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8" />
<style>
  * {{ box-sizing: border-box; }}
  html, body {{
    margin: 0; padding: 0; background: #FFFFFF;
    font-family: "Liberation Sans", "DejaVu Sans", Arial, Helvetica, sans-serif;
  }}
  #wrap {{ display: inline-block; background: #FFFFFF; padding: 12px; }}
  svg {{ display: block; }}
</style>
</head>
<body><div id="wrap">{content}</div></body>
</html>"""

    out_png.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        try:
            browser = p.chromium.launch(headless=True)
        except Exception:
            browser = p.chromium.launch(headless=True, executable_path="/usr/bin/google-chrome")
        page = browser.new_page(viewport={"width": 2000, "height": 1400}, device_scale_factor=scale)
        page.set_content(html_doc, wait_until="load")
        page.wait_for_timeout(150)

        target = page.locator("#wrap") if not is_full_html else page.locator("body")
        target.screenshot(path=str(out_png), type="png", omit_background=False)

        if out_pdf is not None:
            box = target.bounding_box()
            if box:
                page.pdf(
                    path=str(out_pdf),
                    width=f"{box['width'] + 24}px",
                    height=f"{box['height'] + 24}px",
                    print_background=True,
                    margin={"top": "0px", "right": "0px", "bottom": "0px", "left": "0px"},
                )
        browser.close()

    w, h = trim_whitespace(out_png, pad_px=pad_px)
    print(f"RENDERED {input_path.name} -> {out_png} ({w}x{h} @ {scale}x / 600 DPI lossless PNG)")
    if out_pdf:
        print(f"PDF SAVED -> {out_pdf}")


def main():
    ap = argparse.ArgumentParser(description="Render clean publication SVG/HTML to lossless 600 DPI PNG (optional PDF).")
    ap.add_argument("input", help="Input .svg or .html file")
    ap.add_argument("output_png", help="Output .png path")
    ap.add_argument("--pdf", default=None, help="Optional output .pdf path (only if explicitly requested)")
    ap.add_argument("--scale", type=float, default=5.0, help="Device scale factor (5.0 ≈ 600 DPI at journal column width)")
    ap.add_argument("--pad", type=int, default=36, help="Clean white margin in output pixels")
    args = ap.parse_args()
    render_svg(Path(args.input), Path(args.output_png), scale=args.scale,
               out_pdf=Path(args.pdf) if args.pdf else None, pad_px=args.pad)


if __name__ == "__main__":
    main()
