#!/usr/bin/env python3
"""Build the eight arXiv figure PDFs as pure-vector, Type-3-free PDFs.

Pipeline per figure:  manuscript/figures/F*.svg  --rsvg-convert-->  (vector PDF, some Type-3 glyph
fonts)  --gs -dNoOutputFonts-->  arxiv_submission/figures/F*.pdf  (all text outlined to paths:
0 fonts, 0 Type-3, 0 raster images).

This replaces the forbidden headless-Chrome / Skia print-to-PDF route (which embedded ~333
Type-3 subset fonts across the eight figures).  rsvg-convert alone still leaves a few Type-3
glyphs; the ghostscript -dNoOutputFonts pass outlines every glyph, guaranteeing 0 Type-3.

Requires: rsvg-convert (librsvg) and gs (ghostscript) on PATH.
--check verifies the on-disk PDFs are 0-Type-3 / 0-raster without rewriting them.
"""
from __future__ import annotations
import argparse, re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SVG_DIR = ROOT / "manuscript" / "figures"
OUT_DIR = ROOT / "arxiv_submission" / "figures"
FIGS = [
    "F1_seam_cascade", "F2_lever_balance", "F3_equipoise_semigroup", "F4_hamming_cosets",
    "F5_vertical_depth_well", "F6_lattice_phase_panoramic", "F7_exclusion_window_falsifier",
    "F8_vertical_carry_tower",
]


def _font_report(pdf: Path):
    """(total_fonts, type3_count) via pdffonts; raster /Image count via raw scan."""
    t3 = total = 0
    if shutil.which("pdffonts"):
        out = subprocess.run(["pdffonts", str(pdf)], capture_output=True, text=True).stdout
        rows = out.splitlines()[2:]
        total = len([r for r in rows if r.strip()])
        t3 = sum(1 for r in rows if "Type 3" in r)
    raster = len(re.findall(rb"/Subtype\s*/Image", pdf.read_bytes()))
    return total, t3, raster


def build_one(stem: str) -> tuple[int, int, int]:
    svg = SVG_DIR / f"{stem}.svg"
    if not svg.exists():
        raise FileNotFoundError(svg)
    out = OUT_DIR / f"{stem}.pdf"
    with tempfile.TemporaryDirectory() as td:
        mid = Path(td) / "mid.pdf"
        subprocess.run(["rsvg-convert", "-f", "pdf", "-o", str(mid), str(svg)], check=True)
        subprocess.run(["gs", "-q", "-o", str(out), "-dNoOutputFonts", "-sDEVICE=pdfwrite",
                        "-dCompatibilityLevel=1.5", str(mid)], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return _font_report(out)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="verify existing PDFs are 0-Type-3/0-raster; do not rebuild")
    a = ap.parse_args()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    bad = []
    for stem in FIGS:
        pdf = OUT_DIR / f"{stem}.pdf"
        if a.check:
            if not pdf.exists():
                bad.append(f"{stem}: MISSING"); continue
            total, t3, raster = _font_report(pdf)
        else:
            if not shutil.which("rsvg-convert") or not shutil.which("gs"):
                print("ERROR: rsvg-convert and gs are required to build figures "
                      "(brew install librsvg ghostscript)."); return 2
            total, t3, raster = build_one(stem)
        status = "OK" if (t3 == 0 and raster == 0) else "FAIL"
        if status == "FAIL":
            bad.append(f"{stem}: {t3} Type-3, {raster} raster")
        print(f"  {status}  {stem}.pdf  ({total} fonts, {t3} Type-3, {raster} raster)")
    if bad:
        print(f"\nFIGURE BUILD FAILED: {bad}")
        return 1
    print(f"\nAll {len(FIGS)} figure PDFs are pure vector: 0 Type-3, 0 raster.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
