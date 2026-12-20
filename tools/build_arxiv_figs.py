#!/usr/bin/env python3
"""Build the eight arXiv figure PDFs as pure-vector, Type-3-free PDFs.

Pipeline per figure:  manuscript/figures/F*.svg  --rsvg-convert-->  (vector PDF, some Type-3 glyph
fonts)  --gs -dNoOutputFonts-->  arxiv_submission/figures/F*.pdf  (all text outlined to paths:
0 fonts, 0 Type-3, 0 raster images).

This replaces the forbidden headless-Chrome / Skia print-to-PDF route (which embedded ~333
Type-3 subset fonts across the eight figures).  rsvg-convert alone still leaves a few Type-3
glyphs; the ghostscript -dNoOutputFonts pass outlines every glyph, guaranteeing 0 Type-3.

Building uses rsvg-convert and Ghostscript. Inspection uses Poppler's
pdffonts and pdfimages on both generated and previously published PDFs.
--check verifies the on-disk PDFs are 0-Type-3 / 0-raster without rewriting them.
"""
from __future__ import annotations
import argparse, subprocess, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SVG_DIR = ROOT / "manuscript" / "figures"
OUT_DIR = ROOT / "arxiv_submission" / "figures"
FIGS = [
    "F1_seam_cascade", "F2_lever_balance", "F3_equipoise_semigroup", "F4_hamming_cosets",
    "F5_vertical_depth_well", "F6_lattice_phase_panoramic", "F7_exclusion_window_falsifier",
    "F8_vertical_carry_tower",
]


def _table(command: list[str], first_column: str) -> list[str]:
    result = subprocess.run(command, check=True, stdout=subprocess.PIPE, text=True)
    lines = result.stdout.splitlines()
    if (len(lines) < 2 or lines[0].split()[:1] != [first_column]
            or set("".join(lines[1].split())) != {"-"}):
        raise ValueError(f"{command[0]} returned an unrecognized table for {command[-1]}")
    return [line for line in lines[2:] if line.strip()]


def _font_report(pdf: Path) -> tuple[int, int, int]:
    fonts = _table(["pdffonts", str(pdf)], "name")
    images = _table(["pdfimages", "-list", str(pdf)], "page")
    return len(fonts), sum("Type 3" in row for row in fonts), len(images)


def build_one(stem: str) -> tuple[int, int, int]:
    svg = SVG_DIR / f"{stem}.svg"
    if not svg.exists():
        raise FileNotFoundError(svg)
    out = OUT_DIR / f"{stem}.pdf"
    with tempfile.TemporaryDirectory(dir=OUT_DIR) as td:
        mid = Path(td) / "mid.pdf"
        candidate = Path(td) / out.name
        subprocess.run(["rsvg-convert", "-f", "pdf", "-o", str(mid), str(svg)], check=True)
        subprocess.run(["gs", "-q", "-o", str(candidate), "-dNoOutputFonts", "-sDEVICE=pdfwrite",
                        "-dCompatibilityLevel=1.5", str(mid)], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        report = _font_report(candidate)
        _, type3, raster = report
        if type3 or raster:
            raise ValueError(f"{type3} Type-3 fonts, {raster} raster images")
        candidate.replace(out)
        return report


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="verify existing PDFs are 0-Type-3/0-raster; do not rebuild")
    a = ap.parse_args()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    bad = []
    for stem in FIGS:
        pdf = OUT_DIR / f"{stem}.pdf"
        try:
            total, t3, raster = _font_report(pdf) if a.check else build_one(stem)
        except (OSError, subprocess.CalledProcessError, ValueError) as error:
            bad.append(f"{stem}: {error}")
            continue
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
