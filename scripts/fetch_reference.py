#!/usr/bin/env python3
"""Fetch one or more curated Q1/Q2 reference figures (by code like FW-05, MD-02, EX-01)
into a clean local directory ready to pass into generate_image(ImagePaths=[...]).

Checks local cache first, then downloads directly from the permanent Open Access source URL
recorded in references/sample_catalog.json, compositing any transparency onto pure #FFFFFF.
"""

import argparse
import json
import shutil
import urllib.request
from pathlib import Path
from PIL import Image

SKILL_ROOT = Path(__file__).resolve().parent.parent
CATALOG_PATH = SKILL_ROOT / "references" / "sample_catalog.json"
LOCAL_KIT_SAMPLES = Path("/home/antigravity/academic_diagram_kit")


def save_white_bg(src: Path, dst: Path, max_w: int = 2000):
    with Image.open(src) as im:
        if im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info):
            rgba = im.convert("RGBA")
            bg = Image.new("RGBA", rgba.size, (255, 255, 255, 255))
            im = Image.alpha_composite(bg, rgba).convert("RGB")
        else:
            im = im.convert("RGB")
        if im.width > max_w:
            im = im.resize((max_w, int(im.height * max_w / im.width)), Image.Resampling.LANCZOS)
        im.save(dst, "PNG", optimize=True)


def fetch_codes(codes: list[str], out_dir: Path):
    catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    by_code = {it["code"].upper(): it for it in catalog}
    out_dir.mkdir(parents=True, exist_ok=True)
    paths = []

    for code in codes:
        c = code.upper()
        it = by_code.get(c)
        if not it:
            print(f"[WARN] Unknown sample code: {c}")
            continue
        dst = out_dir / f"{c}_ref.png"

        # 1. Check bundled offline resources/samples inside the skill directory first (100% offline local mode!)
        bundled_candidate = SKILL_ROOT / "resources" / it["rel_path"]
        if bundled_candidate.exists():
            shutil.copy2(bundled_candidate, dst)
            print(f"[BUNDLED] {c} -> {dst} | style: {it['style_keywords']}")
            paths.append(str(dst))
            continue

        # 2. Check workspace kit cache
        local_candidate = LOCAL_KIT_SAMPLES / it["rel_path"]
        if local_candidate.exists():
            shutil.copy2(local_candidate, dst)
            print(f"[LOCAL] {c} -> {dst} | style: {it['style_keywords']}")
            paths.append(str(dst))
            continue

        # 2. Download from permanent OA source URL
        url = it.get("source_img_url", "")
        if not url:
            print(f"[WARN] No URL for {c}")
            continue
        tmp = out_dir / f"{c}_raw.tmp"
        req = urllib.request.Request(url, headers={"User-Agent": "AcademicDiagramSkill/1.0"})
        with urllib.request.urlopen(req, timeout=25) as resp:
            tmp.write_bytes(resp.read())
        save_white_bg(tmp, dst)
        tmp.unlink(missing_ok=True)
        print(f"[FETCHED] {c} -> {dst} | style: {it['style_keywords']}")
        paths.append(str(dst))

    return paths


def main():
    parser = argparse.ArgumentParser(description="Fetch curated Q1/Q2 reference images by code.")
    parser.add_argument("codes", nargs="+", help="Sample codes e.g. FW-05 MD-02 EX-01")
    parser.add_argument("--out", default="/tmp/fig_refs", help="Output directory")
    args = parser.parse_args()
    fetch_codes(args.codes, Path(args.out))


if __name__ == "__main__":
    main()
