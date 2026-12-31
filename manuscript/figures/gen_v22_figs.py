#!/usr/bin/env python3
"""
gen_v22_figs.py — Unified publication-grade SVG suite (F1–F8) for
*When Remainders Are Retained: Structure and Descent in the 3x+1 Process*.

Integer calculations decide the comparisons. Logarithms and screen
coordinates place their marks. Each drawing has its own marker IDs
so all eight can share a printed page.

Outputs inside manuscript/figures/:
  - F1_seam_cascade.svg              (§1, 1000x1130: signed transfers and eight boundary offsets)
  - F2_lever_balance.svg             (§2, Compact Margin 296x188: prefix 1110 lever & dual barycenter)
  - F3_equipoise_semigroup.svg       (§3, Margin 320x326: <9,7> gaps vs 3x+7 + start-7 3-ruler lock)
  - F4_hamming_cosets.svg            (§4, Margin 320x376: L=4 all 8 H_4 cosets + L=8 lock)
  - F5_vertical_depth_well.svg       (§5, Native Vertical 225x520: Diophantine borehole k=1..10^7, spoiler-free)
  - F6_lattice_phase_panoramic.svg   (§6, Panoramic 540x200: paired 7 vs -9 + Proposition 9 [64,128] zoom)
  - F7_exclusion_window_falsifier.svg (§6, Panoramic 540x212: [551, 17,087,914] window + all 13 3x+5 failures)
  - F8_vertical_carry_tower.svg      (App C, Native Vertical 232x520: Proposition 11 carry tower +27 vs -5 split at j=5)
"""

from __future__ import annotations

import math
from decimal import Decimal, getcontext
from pathlib import Path

OUT = Path(__file__).resolve().parent
OUT.mkdir(parents=True, exist_ok=True)
getcontext().prec = 80

# Unified editorial print palette (Annals / Tufte monochrome ink + Prussian blue + crimson + antique gold)
INK = "#14161a"
INK2 = "#474c56"
MUTED = "#767c88"
RULE = "#d4d1c9"
WASH = "#faf9f5"
BLU = "#1b4965"
BLU_MID = "#4a7c9b"
BLU_SOFT = "#e7f0f6"
ACC = "#9e2a1c"
ACC_MID = "#c45c4b"
ACC_SOFT = "#faeae7"
GOLD = "#9c6b10"
GOLD_SOFT = "#fdf5df"

SERIF = 'font-family="STIX Two Text, Georgia, Times New Roman, serif"'
MONO = 'font-family="SF Mono, Menlo, Consolas, monospace"'


def T_map(x: int, q: int = 1) -> int:
    return (3 * x + q) // 2 if (x & 1) else x // 2


def orbit(x0: int, steps: int, q: int = 1) -> tuple[list[int], list[int]]:
    xs = [x0]
    rs = []
    x = x0
    for _ in range(steps):
        r = x & 1
        rs.append(r)
        x = T_map(x, q)
        xs.append(x)
    return xs, rs


def wrap_svg(w: float, h: float, body: str, defs: str = "") -> str:
    d_block = f"<defs>{defs}</defs>\n" if defs else ""
    return (
        f'<svg viewBox="0 0 {w:g} {h:g}" width="100%" xmlns="http://www.w3.org/2000/svg" '
        f'style="display:block; background:#ffffff;">\n'
        f"{d_block}{body}\n</svg>\n"
    )


def arrow_defs(pfx: str) -> str:
    return (
        f'<marker id="{pfx}-acc" viewBox="0 0 8 8" refX="6.2" refY="4" markerWidth="5" markerHeight="5" orient="auto">'
        f'<path d="M0.5,1 L7,4 L0.5,7 z" fill="{ACC}"/></marker>'
        f'<marker id="{pfx}-blu" viewBox="0 0 8 8" refX="6.2" refY="4" markerWidth="5" markerHeight="5" orient="auto">'
        f'<path d="M0.5,1 L7,4 L0.5,7 z" fill="{BLU}"/></marker>'
        f'<marker id="{pfx}-ink" viewBox="0 0 8 8" refX="6.2" refY="4" markerWidth="5" markerHeight="5" orient="auto">'
        f'<path d="M0.5,1 L7,4 L0.5,7 z" fill="{INK}"/></marker>'
        f'<marker id="{pfx}-ink-rev" viewBox="0 0 8 8" refX="1.8" refY="4" markerWidth="5" markerHeight="5" orient="auto">'
        f'<path d="M7.5,1 L1,4 L7.5,7 z" fill="{INK}"/></marker>'
    )


# =============================================================================
# F1: changing signs and all boundary placements on the same integer steps.
# =============================================================================

def make_f1() -> str:
    xs, bits = orbit(7, 12)  # include the return from 1 to 2
    first = next(i for i, x in enumerate(xs) if x < xs[0])
    m = 8
    navy, up, down = "#142f42", "#086452", "#993d25"
    pale, warm = "#cbece2", "#f8d8cb"
    sans = 'font-family="Helvetica, Arial, sans-serif"'
    b = ['<title>The steps from 7 and their signed crossings at every offset modulo eight</title>',
         '<desc>Each row gives the integer and its bitwise complement, their changes, '
         'and the eight signed crossing counts whose sum is the change in x. '
         'The first descent below seven lands at five. The last two steps cancel at every offset.</desc>',
         '<rect width="1000" height="1130" fill="white"/>']

    def label(x, y, value, size=18, color=navy, weight=400, anchor="middle", font=sans):
        b.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" {font} font-size="{size}" '
                 f'font-weight="{weight}" fill="{color}">{value}</text>')

    def rect(x,y,w,h,fill,r=0):
        b.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"/>')

    def signed(n):
        return f"{n:+d}".replace("-", "−") if n else "0"

    def state(n):
        return str(n).replace("-", "−")

    label(19,37,"How 7 falls to 5, then rises to 8",32,navy,700,"start",SERIF)
    label(980,35,"3x + 1    /    SHORTCUT MAP",15,INK2,700,"end")
    label(20,70,"Half the even value is h. The change in x is −h. The change in NOT x is h.",21,navy,400,"start")
    label(20,98,"NOT n = −1 − n. An odd h switches parity. Its negative has the same parity. Its NOT has the other.",19,INK2,400,"start")
    rect(18,119,964,2,navy)
    label(20,150,"ONE STEP   /   E = EVEN, O = ODD",16,navy,700,"start")
    label(580,150,"SIGNED CROSSINGS AT OFFSET  t",16,navy,700,"start")
    for x, title in ((38,"Step"),(116,"x"),(247,"NOT x"),(354,"Parity of x"),(434,"h"),(488,"−h"),(547,"NOT h")):
        label(x,182,title,17,INK2,700)
    for t in range(m):
        label(604+49*t,182,t,18,INK2,700)
    for j,(u,v,r) in enumerate(zip(xs,xs[1:],bits),1):
        h = (~u if r else u)//2
        y = 211+(j-1)*37
        b.append(f'<g id="step-{j}">')
        if j == first:
            rect(17,y-18,965,36,"#fff0bc",3)
            rect(17,y-18,5,36,GOLD)
        elif j%2 == 0:
            rect(17,y-18,965,36,"#f4f6f7")
        label(38,y+6,j,17,GOLD if j==first else INK2,700 if j==first else 400)
        for x,a,c in ((116,u,v),(247,~u,~v)):
            label(x-14,y+7,state(a),20,navy,700,"end",MONO)
            label(x,y+6,"→",18,INK2)
            label(x+14,y+7,state(c),20,navy,700,"start",MONO)
        label(354,y+7,"EO"[r]+" → "+"EO"[v%2],18,navy,700 if h%2 else 400,"middle",MONO)
        for x,n in ((434,h),(488,-h),(547,~h)):
            label(x,y+7,signed(n),19,up if n>0 else down if n<0 else INK2,700,"middle",MONO)
        for t in range(m):
            n = (v-t)//m - (u-t)//m
            x = 604+49*t
            fill = {0:"#edf0f2",1:pale,2:up,-1:warm,-2:down}[n]
            rect(x-23,y-16,46,32,fill,3)
            color = "white" if abs(n)>1 else up if n>0 else down if n<0 else "#53616c"
            label(x,y+6,signed(n),18,color,700 if n else 400,"middle",MONO)
        b.append('</g>')
    rect(18,642,964,2,navy)
    label(20,674,"Each cell counts boundaries t + 8k crossed by x. Include the higher value and exclude the lower.",20,navy,400,"start")
    label(20,703,"A fall counts negatively. The row sums to −h. At offset −t, the change for NOT x has opposite sign.",20,navy,400,"start")
    rect(18,725,964,215,"#f3f6f8",6)
    label(35,756,"Same residues, different winding",26,navy,700,"start",SERIF)
    label(962,756,"All go from 2 to 5 modulo 8. Each turn spans 8 units.",18,INK2,400,"end")
    label(35,790,"Unrolled phase",17,INK2,400,"start")
    for i in range(-13,4):
        x = 812+44*i
        label(x,790,(i+2)%8,17,INK2,700,"middle",MONO)
        rect(x-1,800,2,123,navy if not i else "#c8d3db")
    for name,y,u in (("Step 4",827,xs[3]),("Step 7",869,xs[6]),("Also",911,-6)):
        v = T_map(u)
        label(36,y+6,name,18,navy,700,"start")
        label(125,y+6,f"{state(u)} → {state(v)}",19,navy,700,"start")
        x = 812+44*(v-u)
        color = up if v>u else down
        rect(min(x,812)+6,y-2,abs(x-812)-12,4,color)
        b.append(f'<path d="M{x} {y} l{14 if x<812 else -14} -8 v16 z" fill="{color}"/>')
        label((x+812)//2,y-8,signed(v-u),17,color,700)
        b.append(f'<circle cx="812" cy="{y}" r="6" fill="{navy}"/>')
    for y,title,body in (
        (975,"Return","2 → 1 → 2 cancels in every column. Offset 2 records −1, then +1."),
        (1014,"Fixed","At 0 and −1, h stays 0. The parity stays even at 0 and odd at −1."),
        (1053,"Next step","The same h = +5 occurs at 10 and −11. The next h is −3 at 5 and −8 at −16."),
        (1092,"Exclusion","Both −3 and −8 occur. The rules exclude every other next h after +5.")):
        label(20,y,title,20,navy,700,"start")
        label(150,y,body,20,navy,400,"start")
    return wrap_svg(1000,1130,"\n".join(b))


# =============================================================================
# F2: COMPACT PHYSICAL LEVER — PREFIX 1110 ON BOTH FACES (296 x 186)
# =============================================================================

def make_f2() -> str:
    w, h = 296, 188
    b = []
    b.append(f'<text x="10" y="14" {SERIF} font-size="8.8" font-weight="700" fill="{INK}">Run 1110 and its reflection (W=16, M=27, &#x03BC;=&#x2212;11)</text>')
    b.append(f'<line x1="10" y1="19" x2="{w-10}" y2="19" stroke="{RULE}" stroke-width="0.6"/>')

    def bx(v: float) -> float:
        return 32.0 + (v - (-2.2)) / (0.35 - (-2.2)) * 246.0

    y_beam = 82.0
    x_fulc = bx(-19 / 11)
    x_m1 = bx(-1.0)
    x_0 = bx(0.0)

    b.append(f'<line x1="{bx(-2.15):.1f}" y1="{y_beam}" x2="{bx(0.25):.1f}" y2="{y_beam}" stroke="{INK}" stroke-width="2.0" stroke-linecap="round"/>')
    for val, lbl in [(-2, "&#x2212;2"), (-1, "&#x2212;1"), (0, "0")]:
        xv = bx(val)
        b.append(f'<line x1="{xv:.1f}" y1="{y_beam-4}" x2="{xv:.1f}" y2="{y_beam+4}" stroke="{INK}" stroke-width="0.9"/>')
        b.append(f'<text x="{xv:.1f}" y="{y_beam+15}" text-anchor="middle" {SERIF} font-size="7.6" fill="{INK2}">{lbl}</text>')

    b.append(f'<polygon points="{x_fulc:.1f},{y_beam+1.5} {x_fulc-7:.1f},{y_beam+16} {x_fulc+7:.1f},{y_beam+16}" fill="{INK}"/>')
    b.append(f'<text x="{x_fulc:.1f}" y="{y_beam+27}" text-anchor="middle" {SERIF} font-size="8.0" font-weight="700" fill="{INK}">c = &#x2212;19/11</text>')
    b.append(f'<text x="{x_fulc:.1f}" y="{y_beam+36.5}" text-anchor="middle" {SERIF} font-size="6.8" font-style="italic" fill="{INK2}">barycenter of R</text>')

    b.append(f'<line x1="{x_m1:.1f}" y1="{y_beam-3}" x2="{x_m1:.1f}" y2="{y_beam-38}" stroke="{ACC}" stroke-width="1.8" marker-end="url(#f2-acc)"/>')
    b.append(f'<rect x="{x_m1-56:.1f}" y="{y_beam-53}" width="112" height="14" rx="2.5" fill="{ACC_SOFT}" stroke="{ACC}" stroke-width="0.7"/>')
    b.append(f'<text x="{x_m1:.1f}" y="{y_beam-46.0}" text-anchor="middle" dominant-baseline="central" {SERIF} font-size="7.4" font-weight="700" fill="{ACC}">odd pull &#x2212;19 = &#x2212;(9+6+4)</text>')

    b.append(f'<rect x="{x_0-18:.1f}" y="{y_beam-28}" width="36" height="17" rx="2.5" fill="{BLU_SOFT}" stroke="{BLU}" stroke-width="1.0"/>')
    b.append(f'<text x="{x_0:.1f}" y="{y_beam-19.5}" text-anchor="middle" dominant-baseline="central" {SERIF} font-size="8.0" font-weight="700" fill="{BLU}">+8</text>')
    b.append(f'<line x1="{x_0:.1f}" y1="{y_beam-11}" x2="{x_0:.1f}" y2="{y_beam-3}" stroke="{BLU}" stroke-width="1.4" marker-end="url(#f2-blu)"/>')
    b.append(f'<text x="{x_0:.1f}" y="{y_beam-32}" text-anchor="middle" {SERIF} font-size="7.0" fill="{BLU}">even weight</text>')

    y_br = y_beam + 51
    b.append(f'<line x1="{x_fulc:.1f}" y1="{y_br}" x2="{x_m1:.1f}" y2="{y_br}" stroke="{ACC}" stroke-width="0.9"/>')
    b.append(f'<line x1="{x_fulc:.1f}" y1="{y_br-3}" x2="{x_fulc:.1f}" y2="{y_br+3}" stroke="{ACC}" stroke-width="0.9"/>')
    b.append(f'<line x1="{x_m1:.1f}" y1="{y_br-3}" x2="{x_m1:.1f}" y2="{y_br+3}" stroke="{ACC}" stroke-width="0.9"/>')
    b.append(f'<text x="{(x_fulc+x_m1)/2:.1f}" y="{y_br-3.5}" text-anchor="middle" {SERIF} font-size="7.2" fill="{ACC}">arm 8/11</text>')

    y_br2 = y_beam + 64
    b.append(f'<line x1="{x_fulc:.1f}" y1="{y_br2}" x2="{x_0:.1f}" y2="{y_br2}" stroke="{BLU}" stroke-width="0.9"/>')
    b.append(f'<line x1="{x_fulc:.1f}" y1="{y_br2-3}" x2="{x_fulc:.1f}" y2="{y_br2+3}" stroke="{BLU}" stroke-width="0.9"/>')
    b.append(f'<line x1="{x_0:.1f}" y1="{y_br2-3}" x2="{x_0:.1f}" y2="{y_br2+3}" stroke="{BLU}" stroke-width="0.9"/>')
    b.append(f'<text x="{(x_fulc+x_0)/2:.1f}" y="{y_br2-3.5}" text-anchor="middle" {SERIF} font-size="7.2" fill="{BLU}">arm 19/11</text>')

    b.append(f'<rect x="10" y="156" width="276" height="27" rx="2.5" fill="{WASH}" stroke="{RULE}" stroke-width="0.6"/>')
    b.append(f'<text x="148" y="166.5" text-anchor="middle" {SERIF} font-size="7.1" fill="{INK}">balance: <tspan font-weight="700">19 &#x22C5; (8/11) = 8 &#x22C5; (19/11)</tspan>  &#xB7;  dilation 27/16: <tspan font-weight="700" fill="{BLU}">7 &#x21A6; 13</tspan></text>')
    b.append(f'<text x="148" y="177.8" text-anchor="middle" {SERIF} font-size="6.8" fill="{INK2}">Reflected run VRV at V(c) = &#x2212;1 &#x2212; c = 8/11 &#xB7; &#x2212;8 &#x21A6; &#x2212;14</text>')

    return wrap_svg(w, h, "\n".join(b), arrow_defs("f2"))


# =============================================================================
# F3: SEMIGROUP GAP SIEVE <9,7> + 3x+7 CONTRAST + 3-RULER EQUIPOISE (320 x 326)
# =============================================================================

def make_f3() -> str:
    w, h = 320, 326
    members = set()
    for a in range(10):
        for bb in range(10):
            val = 9 * a + 7 * bb
            if val <= 55:
                members.add(val)
    assert 47 not in members and all(v in members for v in range(48, 56))
    assert 5 not in members and 35 in members

    b = []
    b.append(f'<text x="10" y="15" {SERIF} font-size="9.0" font-weight="700" fill="{INK}">(a) Gap vs. member in &#x27E8;M, &#x03BC;&#x27E9; = &#x27E8;9, 7&#x27E9; (vector 1100: W=16, M=9, &#x03BC;=7)</text>')
    b.append(f'<line x1="10" y1="20" x2="{w-10}" y2="20" stroke="{RULE}" stroke-width="0.6"/>')

    cols, rows = 9, 6
    cw, ch = 31.0, 21.0
    x0, y0 = 20.5, 34.0
    for val in range(54):
        r, c = divmod(val, cols)
        cx = x0 + c * cw
        cy = y0 + r * ch
        is_mem = val in members
        if val == 5:
            b.append(f'<rect x="{cx}" y="{cy}" width="{cw-4}" height="{ch-4}" rx="3" fill="{BLU_SOFT}" stroke="{BLU}" stroke-width="1.6"/>')
            b.append(f'<text x="{cx+(cw-4)/2}" y="{cy+(ch-4)/2+0.3}" text-anchor="middle" dominant-baseline="central" {SERIF} font-size="8.4" font-weight="700" fill="{BLU}">5</text>')
        elif val == 35:
            b.append(f'<rect x="{cx}" y="{cy}" width="{cw-4}" height="{ch-4}" rx="3" fill="{ACC}" stroke="{ACC}" stroke-width="1.4"/>')
            b.append(f'<text x="{cx+(cw-4)/2}" y="{cy+(ch-4)/2+0.3}" text-anchor="middle" dominant-baseline="central" {SERIF} font-size="8.4" font-weight="700" fill="#ffffff">35</text>')
        elif val == 47:
            b.append(f'<rect x="{cx}" y="{cy}" width="{cw-4}" height="{ch-4}" rx="3" fill="#fffdf5" stroke="{GOLD}" stroke-width="1.4" stroke-dasharray="2.5,1.5"/>')
            b.append(f'<text x="{cx+(cw-4)/2}" y="{cy+(ch-4)/2+0.3}" text-anchor="middle" dominant-baseline="central" {SERIF} font-size="8.0" font-weight="700" fill="{GOLD}">47</text>')
        elif is_mem:
            fill = "#2d323b" if val < 48 else "#49505e"
            b.append(f'<rect x="{cx}" y="{cy}" width="{cw-4}" height="{ch-4}" rx="2.5" fill="{fill}"/>')
            b.append(f'<text x="{cx+(cw-4)/2}" y="{cy+(ch-4)/2+0.3}" text-anchor="middle" dominant-baseline="central" {SERIF} font-size="7.6" fill="#f3f4f6">{val}</text>')
        else:
            b.append(f'<rect x="{cx}" y="{cy}" width="{cw-4}" height="{ch-4}" rx="2.5" fill="#ffffff" stroke="{RULE}" stroke-width="0.9"/>')
            b.append(f'<text x="{cx+(cw-4)/2}" y="{cy+(ch-4)/2+0.3}" text-anchor="middle" dominant-baseline="central" {SERIF} font-size="7.6" fill="{INK2}">{val}</text>')

    gx = x0 + 3 * cw - 2.0
    gy_top = y0 + 5 * ch - 2.5
    b.append(f'<line x1="{gx:.1f}" y1="{gy_top:.1f}" x2="{gx:.1f}" y2="{gy_top+ch+1:.1f}" stroke="{GOLD}" stroke-width="1.6"/>')

    y_leg = y0 + rows * ch + 10
    b.append(f'<rect x="20" y="{y_leg-7}" width="10" height="9" rx="2" fill="{BLU_SOFT}" stroke="{BLU}" stroke-width="1.2"/>')
    b.append(f'<text x="34" y="{y_leg}" {SERIF} font-size="7.2" fill="{INK}"><tspan font-weight="700" fill="{BLU}">C = 5</tspan> (3x+1, u=3&#x21A6;2): gap &#x21D2; descends (&#x0394;=1)</text>')
    b.append(f'<rect x="20" y="{y_leg+7}" width="10" height="9" rx="2" fill="{ACC}"/>')
    b.append(f'<text x="34" y="{y_leg+14}" {SERIF} font-size="7.2" fill="{INK}"><tspan font-weight="700" fill="{ACC}">7C = 35</tspan> (3x+7, x=5&#x21A6;5; Proposition 10): member 5&#x22C5;7 &#x21D2; cycle (&#x0394;=0)</text>')
    b.append(f'<rect x="20" y="{y_leg+21}" width="10" height="9" rx="2" fill="#fffdf5" stroke="{GOLD}" stroke-width="1.1" stroke-dasharray="2,1"/>')
    b.append(f'<text x="34" y="{y_leg+28}" {SERIF} font-size="7.2" fill="{INK}"><tspan font-weight="700" fill="{GOLD}">47 = F(9,7)</tspan> last gap; every integer &#x2265; 48 is a member (solid)</text>')

    y_b = 212
    b.append(f'<text x="10" y="{y_b}" {SERIF} font-size="9.0" font-weight="700" fill="{INK}">(b) Equipoise at start 7 (1110100): one offset 73 under three rulers</text>')
    b.append(f'<line x1="10" y1="{y_b+5}" x2="{w-10}" y2="{y_b+5}" stroke="{RULE}" stroke-width="0.6"/>')

    sc = 226.0 / 640.0
    xr = 304.0
    x_gap_l = xr - 73 * sc

    rows_eq = [
        ("5 &#xD7; 128 &#x2212; 7 &#xD7; 81", 5, 128, 7, 81, y_b + 20),
        ("7 &#xD7; 47 &#x2212; 2 &#xD7; 128", 7, 47, 2, 128, y_b + 50),
        ("5 &#xD7; 47 &#x2212; 2 &#xD7; 81", 5, 47, 2, 81, y_b + 80),
    ]
    b.append(f'<line x1="{x_gap_l:.1f}" y1="{y_b+14}" x2="{x_gap_l:.1f}" y2="{y_b+102}" stroke="{ACC}" stroke-width="0.7" stroke-dasharray="2.2,1.6"/>')

    for lbl, n1, u1, n2, u2, yy in rows_eq:
        assert n1 * u1 - n2 * u2 == 73
        x_start = xr - n1 * u1 * sc
        b.append(f'<text x="{x_start-6:.1f}" y="{yy+10.5}" text-anchor="end" {SERIF} font-size="7.4" fill="{INK}">{lbl}</text>')
        for j in range(n1):
            bx_j = x_start + j * u1 * sc
            b.append(f'<rect x="{bx_j:.1f}" y="{yy}" width="{u1*sc:.1f}" height="8.5" fill="{BLU_SOFT}" stroke="{BLU}" stroke-width="0.65"/>')
        for j in range(n2):
            bx_j = x_start + j * u2 * sc
            b.append(f'<rect x="{bx_j:.1f}" y="{yy+9.5}" width="{u2*sc:.1f}" height="8.5" fill="#eeede8" stroke="{INK2}" stroke-width="0.6"/>')
        b.append(f'<rect x="{x_gap_l:.1f}" y="{yy+9.5}" width="{73*sc:.1f}" height="8.5" fill="{ACC_SOFT}" stroke="{ACC}" stroke-width="1.0"/>')
        b.append(f'<text x="{(x_gap_l+xr)/2:.1f}" y="{yy+16.3}" text-anchor="middle" {SERIF} font-size="7.2" font-weight="700" fill="{ACC}">73</text>')

    b.append(f'<text x="160" y="{h-7}" text-anchor="middle" {SERIF} font-size="7.2" fill="{INK2}">rulers W=128, M=81, &#x03BC;=47 leave C=73 unmade at depths u=7, v=5, &#x0394;=2</text>')
    return wrap_svg(w, h, "\n".join(b))


# =============================================================================
# F4: HAMMING COSET SPECTRUM AT L = 4 (ALL 16 RUNS, 8 COSETS) + L = 8 INSET (320 x 376)
# =============================================================================

def make_f4() -> str:
    w, h = 320, 376
    cosets = {}
    for mask in range(16):
        bits = [(mask >> (3 - j)) & 1 for j in range(4)]
        vec = "".join(str(x) for x in bits)
        k = sum(bits)
        p = k & 1
        s = 0
        for j, bit in enumerate(bits):
            if bit:
                s ^= j
        mass = 16 - (3 ** k)
        cosets.setdefault((p, s), []).append((vec, k, 3 ** k, mass))

    assert sum(m for grp in cosets.values() for _, _, _, m in grp) == 0
    assert sum(m for _, _, _, m in cosets[(0, 0)]) == -50

    b = []
    b.append(f'<text x="10" y="15" {SERIF} font-size="9.0" font-weight="700" fill="{INK}">At length 4 the 16 words form eight pairs</text>')
    b.append(f'<line x1="10" y1="21" x2="{w-10}" y2="21" stroke="{RULE}" stroke-width="0.6"/>')
    b.append(f'<text x="10" y="33" {SERIF} font-size="7.2" fill="{INK2}">Each coset pairs a word with its complement. Their multipliers give 81 &lt; 256.</text>')

    ordered = [
        ((1, 0), "p=1, &#x03C8;=0"),
        ((1, 1), "p=1, &#x03C8;=1"),
        ((1, 2), "p=1, &#x03C8;=2"),
        ((1, 3), "p=1, &#x03C8;=3"),
        ((0, 1), "p=0, &#x03C8;=1"),
        ((0, 2), "p=0, &#x03C8;=2"),
        ((0, 3), "p=0, &#x03C8;=3"),
        ((0, 0), 'p=0, &#x03C8;=0'),
    ]

    x_zero = 196.0
    sc = 1.92
    y_top = 48.0
    row_h = 24.5

    b.append(f'<text x="12" y="{y_top-4}" {SERIF} font-size="6.9" font-weight="700" fill="{INK2}">coset</text>')
    b.append(f'<text x="{x_zero-4}" y="{y_top-4}" text-anchor="end" {SERIF} font-size="6.9" fill="{ACC}">&#x2190; negative mass (&#x03BC; &lt; 0)</text>')
    b.append(f'<text x="{x_zero+4}" y="{y_top-4}" {SERIF} font-size="6.9" fill="{BLU}">positive (&#x03BC; &gt; 0) &#x2192;</text>')
    b.append(f'<text x="308" y="{y_top-4}" text-anchor="end" {SERIF} font-size="6.9" font-weight="700" fill="{INK2}">coset &#x2211;&#x03BC;</text>')
    b.append(f'<line x1="{x_zero}" y1="{y_top}" x2="{x_zero}" y2="{y_top + 8*row_h + 4}" stroke="{INK}" stroke-width="0.8"/>')

    for idx, (key, label) in enumerate(ordered):
        yy = y_top + idx * row_h + 2
        if idx == 4:
            b.append(f'<line x1="10" y1="{yy-3.5}" x2="310" y2="{yy-3.5}" stroke="{RULE}" stroke-width="0.6" stroke-dasharray="2,2"/>')
        if key == (0, 0):
            b.append(f'<rect x="8" y="{yy-2}" width="304" height="{row_h+1}" rx="3" fill="{ACC_SOFT}" opacity="0.55"/>')

        grp = sorted(cosets[key], key=lambda t: -t[3])
        v1, _, _, m1 = grp[0]
        v2, _, _, m2 = grp[1]
        csum = m1 + m2

        b.append(f'<text x="12" y="{yy+13}" {SERIF} font-size="7.4" font-weight="{"700" if key==(0,0) else "400"}" fill="{ACC if key==(0,0) else INK}">{label}</text>')

        if m1 > 0 and m2 > 0:
            w1, w2 = m1 * sc, m2 * sc
            b.append(f'<rect x="{x_zero}" y="{yy+3}" width="{w1:.1f}" height="14" fill="{BLU_MID}" stroke="#fff" stroke-width="0.8"/>')
            b.append(f'<rect x="{x_zero+w1:.1f}" y="{yy+3}" width="{w2:.1f}" height="14" fill="{BLU}" stroke="#fff" stroke-width="0.8"/>')
            b.append(f'<text x="{x_zero+w1+w2+4:.1f}" y="{yy+12.5}" {SERIF} font-size="6.8" fill="{BLU}">{v1} (+7), {v2} (+7)</text>')
        else:
            w1 = m1 * sc
            w2 = abs(m2) * sc
            b.append(f'<rect x="{x_zero}" y="{yy+3}" width="{w1:.1f}" height="14" fill="{BLU}" stroke="#fff" stroke-width="0.6"/>')
            b.append(f'<rect x="{x_zero-w2:.1f}" y="{yy+3}" width="{w2:.1f}" height="14" fill="{ACC}" stroke="#fff" stroke-width="0.6"/>')
            if key == (0, 0):
                b.append(f'<text x="{x_zero-w2/2:.1f}" y="{yy+12.5}" text-anchor="middle" {SERIF} font-size="7.4" font-weight="700" fill="#ffffff">1111 (&#x2212;65, x=&#x2212;1)</text>')
                b.append(f'<text x="{x_zero+w1+4:.1f}" y="{yy+12.5}" {SERIF} font-size="6.9" font-weight="700" fill="{BLU}">0000 (+15)</text>')
            else:
                b.append(f'<text x="{x_zero-w2-3.5:.1f}" y="{yy+12.5}" text-anchor="end" {SERIF} font-size="6.8" fill="{ACC}">{v2} (&#x2212;11)</text>')
                b.append(f'<text x="{x_zero+w1+3.5:.1f}" y="{yy+12.5}" {SERIF} font-size="6.8" fill="{BLU}">{v1} (+13)</text>')

        scol = ACC if csum < 0 else BLU
        b.append(f'<text x="308" y="{yy+13}" text-anchor="end" {SERIF} font-size="7.9" font-weight="700" fill="{scol}">{csum:+d}</text>')

    y_eq = y_top + 8 * row_h + 15
    b.append(f'<rect x="10" y="{y_eq-10}" width="300" height="27" rx="3" fill="{WASH}" stroke="{RULE}" stroke-width="0.7"/>')
    b.append(f'<text x="160" y="{y_eq+1}" text-anchor="middle" {SERIF} font-size="7.5" fill="{INK}">Total mass: <tspan font-weight="700" fill="{BLU}">(+8) + (+42) + (+15)</tspan> + <tspan font-weight="700" fill="{ACC}">(&#x2212;65)</tspan> = <tspan font-weight="700">0</tspan></text>')
    b.append(f'<text x="160" y="{y_eq+12}" text-anchor="middle" {SERIF} font-size="7.0" fill="{INK2}">Set aside the single run <tspan font-weight="700" fill="{ACC}">1111</tspan> (x = &#x2212;1): <tspan font-weight="700" fill="{BLU}">every coset has positive mass</tspan> (+2, +14, +15).</text>')

    y_in = y_eq + 32
    b.append(f'<text x="10" y="{y_in}" {SERIF} font-size="7.8" font-weight="700" fill="{INK}">Length 8. Divide total M by 256 per retained word.</text>')
    l8_sums, sizes = {}, {}
    for bits in range(1 << 8):
        k8 = bin(bits).count("1")
        s8 = 0
        for j in range(8):
            if (bits >> j) & 1:
                s8 ^= j
        l8_sums[(k8 & 1, s8)] = l8_sums.get((k8 & 1, s8), 0) + 3 ** k8
        key = k8 & 1, s8
        sizes[key] = sizes.get(key,0)+1

    def common(keys):
        # A label saying "every" needs agreement on the whole class.
        value, = {(l8_sums[key], sizes[key]*256) for key in keys}
        return value

    full, capacity = common([(0,0)])
    bars_l8 = [
        ("Code, all words", (full, capacity), ACC),
        ("Code, omit 11111111", (full-3**8, capacity-256), BLU),
        ("Other even cosets", common(key for key in sizes if key[0]==0 and key[1]), BLU_MID),
        ("Odd cosets", common(key for key in sizes if key[0]), "#467394"),
    ]
    x_b0 = 98.0
    bw_max = 158.0
    x_one = x_b0 + bw_max / 2
    b[:0] = ["<title>Mass before and after deleting the all-ones word</title>",
             "<desc>At length eight, the multiplier sum divided by the retained capacity. "
             + ". ".join(f"{name}: {v}/{d}, mass {d-v}" for name,(v,d),_ in bars_l8)
             + ".</desc>"]
    for i, (lbl, (amount, scale), col) in enumerate(bars_l8):
        yy = y_in + 7 + i * 14.0
        bw = amount * bw_max / (2*scale)
        b.append(f'<text x="{x_b0-5}" y="{yy+8.5}" text-anchor="end" {SERIF} font-size="6.9" fill="{INK2}">{lbl}</text>')
        b.append(f'<rect x="{x_b0}" y="{yy+1}" width="{bw:.2f}" height="9.5" rx="1.5" fill="{col}"/>')
        b.append(f'<text x="307" y="{yy+8.5}" text-anchor="end" {SERIF} font-size="7.0" font-weight="700" fill="{col}">{amount}/{scale}</text>')
    b.append(f'<line x1="{x_one:.1f}" y1="{y_in+5}" x2="{x_one:.1f}" y2="{y_in+64}" stroke="{INK}" stroke-width="0.9" stroke-dasharray="2.5,1.5"/>')
    b.append(f'<text x="{x_one:.1f}" y="{y_in+74}" text-anchor="middle" {SERIF} font-size="6.8" fill="{INK}">Ratio 1 means zero mass</text>')

    return wrap_svg(w, h, "\n".join(b))


# =============================================================================
# F5: NATIVE VERTICAL DIOPHANTINE DEPTH WELL OF log_2 3 (225 x 520)
# Scoped strictly to §6-§7 quantities.
# =============================================================================

def make_f5() -> str:
    w, h = 225, 520
    l23 = Decimal(3).ln() / Decimal(2).ln()
    states, parity = orbit(-17, 11)
    k = sum(parity)
    # log2(3) > L/k + 1/(2*k²), checked without rounding a logarithm.
    assert states[-1] == -17 and -17 not in states[1:-1] and k == 7
    assert 3 ** (2*k*k) > 2 ** (2*k*len(parity) + 1)

    xc = 112.5
    half_w = 88.0
    y_top, y_bot = 52.0, 476.0

    def sy(k: float) -> float:
        return y_top + (math.log10(k) / 7.45) * (y_bot - y_top)

    def sx_err(err_signed: float) -> float:
        mag = max(1e-15, abs(err_signed))
        dist = ((15.0 + math.log10(mag)) / 15.0) * half_w
        return xc + dist if err_signed > 0 else xc - dist

    b = []
    b.append(f'<text x="{w/2}" y="14" text-anchor="middle" {SERIF} font-size="9.0" font-weight="700" fill="{INK}">Cycle length per odd step</text>')
    b.append(f'<text x="{w/2}" y="25" text-anchor="middle" {SERIF} font-size="6.8" font-style="italic" fill="{INK2}">At seven odd steps the cycle of &#x2212;17 lies outside the dashed band</text>')
    b.append(f'<line x1="10" y1="30" x2="{w-10}" y2="30" stroke="{RULE}" stroke-width="0.6"/>')

    b.append(f'<text x="26" y="42" {SERIF} font-size="6.9" font-weight="700" fill="{ACC}">&#x2190; 3<tspan dy="-2" font-size="4.9">k</tspan><tspan dy="2"> &gt; 2</tspan><tspan dy="-2" font-size="4.9">L</tspan><tspan dy="2"> (&#x03BC;&lt;0)</tspan></text>')
    b.append(f'<text x="{w-18}" y="42" text-anchor="end" {SERIF} font-size="6.9" font-weight="700" fill="{BLU}">2<tspan dy="-2" font-size="4.9">L</tspan><tspan dy="2"> &gt; 3</tspan><tspan dy="-2" font-size="4.9">k</tspan><tspan dy="2"> (&#x03BC;&gt;0) &#x2192;</tspan></text>')

    b.append(f'<rect x="{xc-half_w}" y="{y_top}" width="{half_w}" height="{y_bot-y_top}" fill="{ACC_SOFT}" opacity="0.35"/>')
    b.append(f'<rect x="{xc}" y="{y_top}" width="{half_w}" height="{y_bot-y_top}" fill="{BLU_SOFT}" opacity="0.35"/>')

    ks_curve = [10 ** (i * 7.45 / 90) for i in range(91)]
    r_wall = [(sx_err(min(1.0, 0.5 / (k * k))), sy(k)) for k in ks_curve]
    l_wall = [(sx_err(-min(1.0, 0.5 / (k * k))), sy(k)) for k in reversed(ks_curve)]
    b.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in r_wall + l_wall)}" fill="#ffffff" opacity="0.82"/>')
    b.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in r_wall)}" fill="none" stroke="{BLU_MID}" stroke-width="0.95" stroke-dasharray="3,2"/>')
    b.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in reversed(l_wall))}" fill="none" stroke="{ACC_MID}" stroke-width="0.95" stroke-dasharray="3,2"/>')

    for exp in range(0, 8):
        yv = sy(10 ** exp)
        if exp:
            b.append(f'<line x1="{xc-half_w}" y1="{yv:.1f}" x2="{xc+half_w}" y2="{yv:.1f}" stroke="{RULE}" stroke-width="0.45"/>')
        lbl = "1" if exp == 0 else f"10<tspan dy='-2' font-size='4.8'>{exp}</tspan>"
        b.append(f'<text x="21" y="{yv+2.4:.1f}" text-anchor="end" {SERIF} font-size="6.2" fill="{INK2}">{lbl}</text>')
    b.append(f'<text x="7" y="{(y_top+y_bot)/2}" text-anchor="middle" {SERIF} font-size="6.8" font-style="italic" fill="{INK}" transform="rotate(-90 7 {(y_top+y_bot)/2})">depth: odd steps k</text>')

    b.append(f'<line x1="{xc}" y1="{y_top-4}" x2="{xc}" y2="{y_bot+6}" stroke="{INK}" stroke-width="1.1"/>')
    b.append(f'<rect x="{xc-26}" y="{y_top-8}" width="52" height="12" rx="2" fill="#ffffff" stroke="{RULE}" stroke-width="0.5"/>')
    b.append(f'<text x="{xc}" y="{y_top+0.5}" text-anchor="middle" {SERIF} font-size="6.8" font-weight="700" fill="{INK}">L/k = log&#x2082;3</text>')

    # The positive point is inside the dashed band. Replacing the
    # numerator and denominator with their values in millions to two
    # decimals moves it outside. Keep the actual integers in the label.
    negative = (10444047, 6589460)
    positive = (17087915, 10781274)
    b[:0] = ["<title>Cycle length per odd step</title>",
             f"<desc>The negative limit {negative[0]}/{negative[1]} is outside the dashed band. "
             f"The positive limit {positive[0]}/{positive[1]} is inside. "
             "These are limits of the bounds, not observed cycles.</desc>"]
    y_neg_gate = sy(negative[1])
    y_pos_gate = sy(positive[1])
    b.append(f'<line x1="{xc-half_w}" y1="{y_neg_gate:.1f}" x2="{xc}" y2="{y_neg_gate:.1f}" stroke="{ACC}" stroke-width="1.2" stroke-dasharray="2.5,1.5"/>')
    b.append(f'<line x1="{xc}" y1="{y_pos_gate:.1f}" x2="{xc+half_w}" y2="{y_pos_gate:.1f}" stroke="{BLU}" stroke-width="1.2" stroke-dasharray="2.5,1.5"/>')

    right_specs = [
        (2, 1, "{1, 2}", 0),
        (5, 3, "", 0),
        (8, 5, "", 0),
        (27, 17, "", 0),
        (65, 41, "", 0),
        (485, 306, "", 0),
        (24727, 15601, "", 0),
        (*positive, "2&#x2074;&#x2070; gate", 6),
    ]
    for L, k, note, dy_off in right_specs:
        frac = f"{L}/{k}"
        err = float(Decimal(L) / Decimal(k) - l23)
        assert err > 0
        px, py = sx_err(err), sy(k)
        b.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.8" fill="{BLU}" stroke="#ffffff" stroke-width="0.7"/>')
        if px > xc + 54:
            b.append(f'<text x="{px-5:.1f}" y="{py+2.4+dy_off:.1f}" text-anchor="end" {SERIF} font-size="6.5" font-weight="700" fill="{BLU}">{frac} <tspan font-weight="400" fill="{INK}">{note}</tspan></text>')
        else:
            b.append(f'<line x1="{px+3.2:.1f}" y1="{py:.1f}" x2="{px+11:.1f}" y2="{py+dy_off:.1f}" stroke="{BLU}" stroke-width="0.5" opacity="0.7"/>')
            b.append(f'<text x="{px+13:.1f}" y="{py+2.4+dy_off:.1f}" text-anchor="start" {SERIF} font-size="6.5" font-weight="700" fill="{BLU}">{frac}</text>')
            if note:
                b.append(f'<text x="{px+13:.1f}" y="{py+10.2+dy_off:.1f}" text-anchor="start" {SERIF} font-size="5.9" fill="{INK2}">{note}</text>')

    left_specs = [
        (1, 1, "{&#x2212;1}", 0),
        (3, 2, "{&#x2212;5,&#x2212;7,&#x2212;10}", 0),
        (11, 7, "cycle of &#x2212;17", 0),
        (19, 12, "", 3),
        (84, 53, "", 0),
        (1054, 665, "", 0),
        (*negative, "&#x2212;2&#x2074;&#x2070; gate", -20),
    ]
    for L, k, note, dy_off in left_specs:
        frac = f"{L}/{k}"
        err = float(Decimal(L) / Decimal(k) - l23)
        assert err < 0
        px, py = sx_err(err), sy(k)
        b.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.8" fill="{ACC}" stroke="#ffffff" stroke-width="0.7"/>')
        if (L, k) == negative:
            tx = xc - 18
            b.append(f'<line x1="{px:.1f}" y1="{py-3.2:.1f}" x2="{tx-1:.1f}" y2="{py+dy_off+12.2:.1f}" stroke="{ACC}" stroke-width="0.55"/>')
            b.append(f'<text x="{tx:.1f}" y="{py+dy_off+2:.1f}" text-anchor="end" {SERIF} font-size="6.5" font-weight="700" fill="{ACC}">{frac}</text>')
            b.append(f'<text x="{tx:.1f}" y="{py+dy_off+9.8:.1f}" text-anchor="end" {SERIF} font-size="5.9" fill="{INK2}">{note}</text>')
        elif px < xc - 54:
            b.append(f'<text x="{px+5:.1f}" y="{py+2.4+dy_off:.1f}" text-anchor="start" {SERIF} font-size="6.5" font-weight="700" fill="{ACC}">{frac} <tspan font-weight="400" fill="{INK}">{note}</tspan></text>')
        else:
            b.append(f'<line x1="{px-3.2:.1f}" y1="{py:.1f}" x2="{px-11:.1f}" y2="{py+dy_off:.1f}" stroke="{ACC}" stroke-width="0.5" opacity="0.7"/>')
            b.append(f'<text x="{px-13:.1f}" y="{py+2.4+dy_off:.1f}" text-anchor="end" {SERIF} font-size="6.5" font-weight="700" fill="{ACC}">{frac}</text>')
            if note:
                b.append(f'<text x="{px-13:.1f}" y="{py+10.2+dy_off:.1f}" text-anchor="end" {SERIF} font-size="5.9" fill="{INK2}">{note}</text>')

    b.append(f'<text x="{xc+half_w-4}" y="{sy(2e5):.1f}" text-anchor="end" {SERIF} font-size="6.2" font-style="italic" fill="{BLU_MID}">Legendre wall</text>')
    b.append(f'<text x="{xc+half_w-4}" y="{sy(2e5)+8.5:.1f}" text-anchor="end" {SERIF} font-size="6.2" font-style="italic" fill="{BLU_MID}">&#xB1;1/(2k&#xB2;)</text>')

    b.append(f'<rect x="8" y="{h-26}" width="{w-16}" height="20" rx="2.5" fill="{WASH}" stroke="{RULE}" stroke-width="0.6"/>')
    b.append(f'<text x="{w/2}" y="{h-17.5}" text-anchor="middle" {SERIF} font-size="6.2" fill="{INK}">width from spine = log<tspan dy="1.4" font-size="4.6">10</tspan><tspan dy="-1.4">|L/k &#x2212; log&#x2082;3| (1 to 10&#x207B;&#xB9;&#x2075;)</tspan></text>')
    b.append(f'<text x="{w/2}" y="{h-9.2}" text-anchor="middle" {SERIF} font-size="6.1" fill="{INK2}">known cycles sit at the wide top; 2&#x2074;&#x2070; closes the well to 10&#x2077;</text>')

    return wrap_svg(w, h, "\n".join(b))


# =============================================================================
# F6: PANORAMIC LATTICE PHASE PORTRAIT ACROSS 2^L = 3^k + PART 9 ZOOM (540 x 200)
# =============================================================================

def make_f6() -> str:
    w, h = 540, 200
    l23 = math.log2(3)

    xs7, rs7 = orbit(7, 11)
    xsm9, rsm9 = orbit(-9, 11)
    _, rsm1 = orbit(-1, 8)
    assert rs7 == [1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0] and xs7[7] == 5 and xs7[11] == 1
    assert rsm9 == [1, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1] and xsm9[7] == -5 and xsm9[11] == -7

    def path_pts(rs: list[int]) -> list[tuple[int, int]]:
        pts = [(0, 0)]
        L = k = 0
        for r in rs:
            L += 1
            k += r
            pts.append((L, k))
        return pts

    p7 = path_pts(rs7)
    pm9 = path_pts(rsm9)
    pm1 = path_pts(rsm1)
    assert next((L, k) for L, k in p7 if 2**L > 3**k) == (7, 4)
    assert next((L, k) for L, k in pm9 if 2**L > 3**k) == (5, 3)
    assert xsm9[5] == -7 and p7[7] == pm9[7]

    x0, x1 = 40.0, 348.0
    y0, y1 = 170.0, 28.0
    Lmax, Kmax = 11.5, 8.2

    def sx(L: float) -> float:
        return x0 + (L / Lmax) * (x1 - x0)

    def sy(k: float) -> float:
        return y0 - (k / Kmax) * (y0 - y1)

    b = []
    b.append(f'<text x="10" y="14" {SERIF} font-size="9.2" font-weight="700" fill="{INK}">When does each path first cross the line? (Propositions 1, 4 and 9)</text>')
    b.append(f'<line x1="10" y1="19" x2="{w-10}" y2="19" stroke="{RULE}" stroke-width="0.6"/>')

    k_edge = Lmax / l23
    b.append(f'<polygon points="{sx(0):.1f},{sy(0):.1f} {sx(0):.1f},{sy(Kmax):.1f} {sx(Lmax):.1f},{sy(Kmax):.1f} {sx(Lmax):.1f},{sy(k_edge):.1f}" fill="{ACC_SOFT}" opacity="0.58"/>')
    b.append(f'<polygon points="{sx(0):.1f},{sy(0):.1f} {sx(Lmax):.1f},{sy(k_edge):.1f} {sx(Lmax):.1f},{sy(0):.1f}" fill="{BLU_SOFT}" opacity="0.62"/>')

    for L in range(12):
        b.append(f'<line x1="{sx(L):.1f}" y1="{y0}" x2="{sx(L):.1f}" y2="{y1}" stroke="#ffffff" stroke-width="0.7" opacity="0.8"/>')
    for k in range(9):
        b.append(f'<line x1="{x0}" y1="{sy(k):.1f}" x2="{x1}" y2="{sy(k):.1f}" stroke="#ffffff" stroke-width="0.7" opacity="0.8"/>')

    b.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="{INK}" stroke-width="0.85"/>')
    b.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="{INK}" stroke-width="0.85"/>')
    for L in range(0, 12):
        b.append(f'<text x="{sx(L):.1f}" y="{y0+10.5}" text-anchor="middle" {SERIF} font-size="6.8" fill="{INK2}">{L}</text>')
    for k in range(0, 9, 2):
        b.append(f'<text x="{x0-5}" y="{sy(k)+2.5:.1f}" text-anchor="end" {SERIF} font-size="6.8" fill="{INK2}">{k}</text>')
    b.append(f'<text x="{(x0+x1)/2:.1f}" y="{y0+22}" text-anchor="middle" {SERIF} font-size="7.4" font-style="italic" fill="{INK}">steps L (one right per step)</text>')
    b.append(f'<text x="14" y="{(y0+y1)/2:.1f}" text-anchor="middle" {SERIF} font-size="7.4" font-style="italic" fill="{INK}" transform="rotate(-90 14 {(y0+y1)/2:.1f})">odd steps k</text>')

    b.append(f'<line x1="{sx(0):.1f}" y1="{sy(0):.1f}" x2="{sx(Lmax):.1f}" y2="{sy(k_edge):.1f}" stroke="{INK}" stroke-width="1.1" stroke-dasharray="4,2.5"/>')
    b.append(f'<text x="{sx(11.35):.1f}" y="{sy(5.75):.1f}" text-anchor="end" {SERIF} font-size="7.3" font-weight="700" fill="{INK}">2<tspan dy="-2" font-size="5.1">L</tspan><tspan dy="2"> = 3</tspan><tspan dy="-2" font-size="5.1">k</tspan></text>')

    b.append(f'<text x="{sx(0.35):.1f}" y="{sy(7.55):.1f}" {SERIF} font-size="7.2" font-weight="700" fill="{ACC}">3<tspan dy="-2" font-size="5.0">k</tspan><tspan dy="2"> &gt; 2</tspan><tspan dy="-2" font-size="5.0">L</tspan><tspan dy="2"> (expanding, &#x03BC; &lt; 0)</tspan></text>')
    b.append(f'<text x="{sx(0.35):.1f}" y="{sy(6.85):.1f}" {SERIF} font-size="6.6" fill="{ACC}">every x&#x2080; &gt; 0 stands above itself</text>')
    b.append(f'<text x="{sx(11.3):.1f}" y="{sy(1.15):.1f}" text-anchor="end" {SERIF} font-size="7.2" font-weight="700" fill="{BLU}">2<tspan dy="-2" font-size="5.0">L</tspan><tspan dy="2"> &gt; 3</tspan><tspan dy="-2" font-size="5.0">k</tspan><tspan dy="2"> (contracting, &#x03BC; &gt; 0)</tspan></text>')
    b.append(f'<text x="{sx(11.3):.1f}" y="{sy(0.45):.1f}" text-anchor="end" {SERIF} font-size="6.6" fill="{BLU}">every x&#x2080; &#x2264; &#x2212;2 moves nearer 0</text>')

    b.append(f'<polyline points="{" ".join(f"{sx(a):.1f},{sy(c):.1f}" for a,c in pm1)}" fill="none" stroke="{ACC}" stroke-width="1.05" stroke-dasharray="1.8,2"/>')
    b.append(f'<text x="{sx(7.85):.1f}" y="{sy(7.35):.1f}" text-anchor="start" {SERIF} font-size="6.8" font-weight="700" fill="{ACC}">x = &#x2212;1 (1<tspan dy="-1.8" font-size="4.8">L</tspan><tspan dy="1.8">)</tspan></text>')
    b.append(f'<line x1="{sx(7.3):.1f}" y1="{sy(7.3):.1f}" x2="{sx(7.78):.1f}" y2="{sy(7.3):.1f}" stroke="{ACC}" stroke-width="0.55"/>')

    b.append(f'<polyline points="{" ".join(f"{sx(a):.1f},{sy(c):.1f}" for a,c in pm9[4:])}" fill="none" stroke="{ACC}" stroke-width="1.35" stroke-dasharray="3.5,2"/>')
    b.append(f'<polyline points="{" ".join(f"{sx(a):.1f},{sy(c):.1f}" for a,c in p7[4:])}" fill="none" stroke="{BLU}" stroke-width="1.65"/>')
    b.append(f'<polyline points="{" ".join(f"{sx(a):.1f},{sy(c):.1f}" for a,c in p7[:5])}" fill="none" stroke="{INK}" stroke-width="2.1"/>')
    b.append(f'<circle cx="{sx(4):.1f}" cy="{sy(3):.1f}" r="3.0" fill="{INK}"/>')
    b.append(f'<line x1="{sx(3.15):.1f}" y1="{sy(4.15):.1f}" x2="{sx(3.85):.1f}" y2="{sy(3.15):.1f}" stroke="{INK2}" stroke-width="0.55"/>')
    b.append(f'<text x="{sx(3.1):.1f}" y="{sy(4.85):.1f}" text-anchor="end" {SERIF} font-size="7.0" font-weight="700" fill="{INK}">shared 1110</text>')
    b.append(f'<text x="{sx(3.1):.1f}" y="{sy(4.20):.1f}" text-anchor="end" {SERIF} font-size="6.2" fill="{INK2}">7 &#x2261; &#x2212;9 (mod 2&#x2074;)</text>')

    b.append(f'<line x1="{sx(6):.1f}" y1="{sy(4):.1f}" x2="{sx(7):.1f}" y2="{sy(4):.1f}" stroke="{GOLD}" stroke-width="3.0" opacity="0.65"/>')
    b.append(f'<circle cx="{sx(6):.1f}" cy="{sy(4):.1f}" r="2.6" fill="#ffffff" stroke="{INK}" stroke-width="1.1"/>')
    b.append(f'<circle cx="{sx(7):.1f}" cy="{sy(4):.1f}" r="4.0" fill="#ffffff" stroke="{BLU}" stroke-width="1.6"/>')
    b.append(f'<circle cx="{sx(7):.1f}" cy="{sy(4):.1f}" r="1.8" fill="{BLU}"/>')
    b.append(f'<circle cx="{sx(5):.1f}" cy="{sy(3):.1f}" r="2.6" fill="#ffffff" stroke="{ACC}" stroke-width="1.3"/>')
    b.append(f'<line x1="{sx(5):.1f}" y1="{sy(3)+3:.1f}" x2="{sx(4.65):.1f}" y2="{sy(1.95):.1f}" stroke="{ACC}" stroke-width="0.65"/>')
    b.append(f'<text x="{sx(4.65):.1f}" y="{sy(1.62):.1f}" text-anchor="middle" {SERIF} font-size="6.8" font-weight="700" fill="{ACC}">from &#x2212;9: first crossing (5, 3)</text>')
    b.append(f'<text x="{sx(7.15):.1f}" y="{sy(3.15):.1f}" {SERIF} font-size="7.1" font-weight="700" fill="{BLU}">from 7: first crossing (7, 4)</text>')
    b.append(f'<text x="{sx(7.15):.1f}" y="{sy(2.50):.1f}" {SERIF} font-size="6.4" fill="{INK2}">x&#x2087; = 5 &lt; 7 (&#x0394; = 2)</text>')
    b.append(f'<line x1="{sx(7):.1f}" y1="{sy(4)+4.2:.1f}" x2="{sx(7.2):.1f}" y2="{sy(3.38):.1f}" stroke="{BLU}" stroke-width="0.65"/>')

    b.append(f'<circle cx="{sx(11):.1f}" cy="{sy(5):.1f}" r="2.8" fill="{BLU}"/>')
    b.append(f'<text x="{sx(11)-3:.1f}" y="{sy(5)-5.5:.1f}" text-anchor="end" {SERIF} font-size="7.0" font-weight="700" fill="{BLU}">7 &#x2192; 1</text>')
    b.append(f'<circle cx="{sx(11):.1f}" cy="{sy(7):.1f}" r="2.8" fill="{ACC}"/>')
    b.append(f'<text x="{sx(11.35):.1f}" y="{sy(7.65):.1f}" text-anchor="end" {SERIF} font-size="6.9" font-weight="700" fill="{ACC}">&#x2212;9 &#x2192; {{&#x2212;5,&#x2212;7,&#x2212;10}}</text>')

    rx, ry, rw, rh = 368.0, 28.0, 162.0, 152.0
    b.append(f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" rx="3.5" fill="{WASH}" stroke="{RULE}" stroke-width="0.8"/>')
    b.append(f'<text x="{rx+rw/2}" y="{ry+14}" text-anchor="middle" {SERIF} font-size="8.0" font-weight="700" fill="{INK}">Zoom: closing step r = p0 (Proposition 9)</text>')
    b.append(f'<line x1="{rx+8}" y1="{ry+19}" x2="{rx+rw-8}" y2="{ry+19}" stroke="{RULE}" stroke-width="0.55"/>')

    bx0, bx1 = rx + 14, rx + rw - 14
    by_bar = ry + 58
    x_3k = bx0 + (17.0 / 64.0) * (bx1 - bx0)
    b.append(f'<rect x="{bx0}" y="{by_bar}" width="{x_3k-bx0:.1f}" height="14" fill="{ACC_SOFT}" stroke="{ACC}" stroke-width="0.9"/>')
    b.append(f'<rect x="{x_3k:.1f}" y="{by_bar}" width="{bx1-x_3k:.1f}" height="14" fill="{BLU_SOFT}" stroke="{BLU}" stroke-width="0.9"/>')
    b.append(f'<line x1="{x_3k:.1f}" y1="{by_bar-14}" x2="{x_3k:.1f}" y2="{by_bar+19}" stroke="{INK}" stroke-width="1.2"/>')
    b.append(f'<text x="{bx0}" y="{by_bar-5}" text-anchor="start" {SERIF} font-size="6.4" fill="{INK2}">64=2<tspan dy="-2" font-size="4.6">m&#x2212;1</tspan></text>')
    b.append(f'<text x="{x_3k+3:.1f}" y="{by_bar-16}" text-anchor="start" {SERIF} font-size="7.0" font-weight="700" fill="{INK}">3&#x2074; = 81</text>')
    b.append(f'<text x="{bx1}" y="{by_bar-5}" text-anchor="end" {SERIF} font-size="6.4" fill="{INK2}">2<tspan dy="-2" font-size="4.6">m</tspan><tspan dy="2">=128</tspan></text>')
    b.append(f'<text x="{(bx0+x_3k)/2:.1f}" y="{by_bar+9.8}" text-anchor="middle" {SERIF} font-size="6.8" font-weight="700" fill="{ACC}">&#x03C1;</text>')
    b.append(f'<text x="{(x_3k+bx1)/2:.1f}" y="{by_bar+9.8}" text-anchor="middle" {SERIF} font-size="6.8" font-weight="700" fill="{BLU}">1&#x2212;&#x03C1;</text>')
    b.append(f'<text x="{(bx0+x_3k)/2:.1f}" y="{by_bar+24}" text-anchor="middle" {SERIF} font-size="6.5" fill="{ACC}">17</text>')
    b.append(f'<text x="{(x_3k+bx1)/2:.1f}" y="{by_bar+24}" text-anchor="middle" {SERIF} font-size="6.5" fill="{BLU}">&#x03BC; = 47</text>')

    b.append(f'<text x="{rx+12}" y="{ry+99}" {SERIF} font-size="7.1" fill="{INK}">Before halving (p = 111010):</text>')
    b.append(f'<text x="{rx+18}" y="{ry+110}" {SERIF} font-size="7.0" fill="{ACC}">c<tspan dy="1.8" font-size="5.0">p</tspan><tspan dy="-1.8"> = &#x2212;73/17 &#x2248; &#x2212;4.29 (x&#x2086; = 10)</tspan></text>')
    b.append(f'<text x="{rx+12}" y="{ry+125}" {SERIF} font-size="7.1" fill="{INK}">One halving flips the lever:</text>')
    b.append(f'<text x="{rx+18}" y="{ry+136}" {SERIF} font-size="7.1" font-weight="700" fill="{BLU}">c<tspan dy="1.8" font-size="5.0">r</tspan><tspan dy="-1.8"> = &#x03C1;|c</tspan><tspan dy="1.8" font-size="5.0">p</tspan><tspan dy="-1.8">|/(1&#x2212;&#x03C1;) = 73/47 &#x2248; 1.55</tspan></text>')
    b.append(f'<text x="{rx+18}" y="{ry+146.5}" {SERIF} font-size="6.7" fill="{INK2}">x&#x2080; = 7 &gt; c<tspan dy="1.7" font-size="4.8">r</tspan><tspan dy="-1.7"> &#x21D2; lands on x&#x2087; = 5 &lt; 7</tspan></text>')

    return wrap_svg(w, h, "\n".join(b), arrow_defs("f6"))


# =============================================================================
# F7: PANORAMIC FAILURE EXCLUSION WINDOW [551, 17,087,914] + 3x+5 FALSIFICATION (540 x 212)
# =============================================================================

def first_open_length(bound):
    """Find the mediant at the threshold and certify both sides by integers."""
    if type(bound) is not int or bound < 2:
        raise ValueError("expected a sweep bound of at least two")
    lo, hi = (1,1), (2,1)
    a, b = Decimal(2).ln(), Decimal(3).ln()
    # Decimal arithmetic proposes neighbours. Only integer powers
    # decide the certificate, including the side of the last dot.
    while True:
        i,j = lo
        p,q = hi
        m,k = i+p,j+q
        d = m*a-k*b
        if d < 0:
            lo = m,k
        elif 3*bound*d > k:
            hi = m,k
        else:
            break
    M = 3**k
    if not (p*j-i*q == 1 and 1<<i < 3**j and
            3*bound*((1<<p)-3**q) > q*(1<<p) and
            0 < 3*bound*((1<<m)-M) <= k*M):
        raise ArithmeticError("no certified cut at this mediant")
    return lo,hi,(m,k)


def make_f7() -> str:
    w, h = 540, 212
    l23 = Decimal(3).ln() / Decimal(2).ln()

    # Read the archived maxima at their own sweep limits. An extra
    # point at 2^2 can be obtained directly: the only start is 3.
    import re
    record = (OUT.parent / "collatz_companion.py").read_text(encoding="utf-8")
    block, = re.findall(r"^  longest  recorded:(.*?)^  bend ", record, re.M | re.S)
    measured = [(int(j),int(m)) for j,m in re.findall(r"2\^(\d+): (\d+)", block)]
    if (not measured or measured[-1] != (40,550) or
            any(j>=n or m>r for (j,m),(n,r) in zip(measured,measured[1:]))):
        raise ValueError("reconcile the first-crossing sweep with the paper")
    x, W, M, length = 3, 1, 1, 0
    while W <= M:
        W *= 2
        if x % 2:
            M *= 3
        x = T_map(x)
        length += 1
    sweep_pts = [(2,length)] + measured

    def bound_log2(m: int, k: int) -> float:
        delta = float(Decimal(m) - Decimal(k) * l23)
        assert delta > 0
        denom = math.expm1(delta * math.log(2))
        return math.log2(k / 3.0) - math.log2(denom)

    exponent, last = sweep_pts[-1]
    lower, upper, first = first_open_length(1<<exponent)
    cutoff = first[0]
    # The selected ceilings are discrete. Joining the upper neighbour
    # to the mediant would cross the sweep limit too soon.
    samples = [(2,1), (5,3), (8,5), (27,17), (65,41), (485,306),
               (24727,15601), upper, first]

    b = []
    b.append(f'<text x="10" y="14" {SERIF} font-size="9.2" font-weight="700" fill="{INK}">Whole lengths excluded at once (&#xA7;6) and the sharp 3x+5 falsification boundary (Proposition 10, &#xA7;7)</text>')
    b.append(f'<line x1="10" y1="19" x2="{w-10}" y2="19" stroke="{RULE}" stroke-width="0.6"/>')

    ax0, ax1 = 40.0, 298.0
    ay0, ay1 = 174.0, 38.0

    def sx_a(m: float) -> float:
        return ax0 + (math.log10(m) / 7.75) * (ax1 - ax0)

    def sy_a(log2x: float) -> float:
        return ay0 - (max(0.0, min(52.0, log2x)) / 52.0) * (ay0 - ay1)

    b[:0] = ['<title>First crossing and the sweep limit</title>',
             f'<desc>Among starts above two and below 2 to the power {exponent}, the longest recorded crossing takes {last} steps. The bound at {upper[0]:,} remains below the limit. The first bound reaching it is at {cutoff:,}. Panel b uses 3x + 5 on positive odd starts below 2 to the power 32 coprime to five, with at least two odd steps at first crossing. Four return and nine rise. At step 27, 99 rises by ten, 187 and 347 return. The drop of five from 379 excludes it.</desc>']
    b.append(f'<text x="{(ax0+ax1)/2}" y="31" text-anchor="middle" {SERIF} font-size="8.0" font-weight="700" fill="{INK}">(a) 3x + 1: no failures at lengths {last+1:,} through {cutoff-1:,}</text>')
    left_edge, right_edge, level = sx_a(last), sx_a(cutoff), sy_a(exponent)
    b.append(f'<rect x="{ax0}" y="{level:.1f}" width="{left_edge-ax0:.1f}" height="{ay0-level:.1f}" fill="{BLU_SOFT}"/>')
    b.append(f'<rect x="{left_edge:.1f}" y="{level:.1f}" width="{right_edge-left_edge:.1f}" height="{ay0-level:.1f}" fill="{WASH}"/>')

    for exp in range(0, 8):
        xv = sx_a(10 ** exp)
        b.append(f'<line x1="{xv:.1f}" y1="{ay0}" x2="{xv:.1f}" y2="{ay1}" stroke="{RULE}" stroke-width="0.45"/>')
        lbl = "1" if exp == 0 else f"10<tspan dy='-2' font-size='4.9'>{exp}</tspan>"
        b.append(f'<text x="{xv:.1f}" y="{ay0+10.5}" text-anchor="middle" {SERIF} font-size="6.4" fill="{INK2}">{lbl}</text>')
    for p2 in (0, 10, 20, 30, 40, 50):
        yv = sy_a(p2)
        b.append(f'<line x1="{ax0}" y1="{yv:.1f}" x2="{ax1}" y2="{yv:.1f}" stroke="{RULE}" stroke-width="0.45"/>')
        lbl = "1" if p2 == 0 else f"2<tspan dy='-2' font-size='4.9'>{p2}</tspan>"
        b.append(f'<text x="{ax0-4}" y="{yv+2.4:.1f}" text-anchor="end" {SERIF} font-size="6.4" fill="{INK2}">{lbl}</text>')

    b.append(f'<line x1="{ax0}" y1="{ay0}" x2="{ax1}" y2="{ay0}" stroke="{INK}" stroke-width="0.8"/>')
    b.append(f'<line x1="{ax0}" y1="{ay0}" x2="{ax0}" y2="{ay1}" stroke="{INK}" stroke-width="0.8"/>')
    b.append(f'<text x="{(ax0+ax1)/2}" y="{ay0+22}" text-anchor="middle" {SERIF} font-size="7.0" font-style="italic" fill="{INK}">first-crossing length m (log scale)</text>')
    b.append(f'<text x="12" y="{(ay0+ay1)/2}" text-anchor="middle" {SERIF} font-size="7.0" font-style="italic" fill="{INK}" transform="rotate(-90 12 {(ay0+ay1)/2})">start size x&#x2080;</text>')

    b.append(f'<line x1="{ax0}" y1="{level:.1f}" x2="{ax1}" y2="{level:.1f}" stroke="{INK}" stroke-width="0.75" stroke-dasharray="3,2"/>')
    for power,m in sweep_pts:
        b.append(f'<rect data-power="{power}" data-longest="{m}" x="{sx_a(m)-1.6:.1f}" y="{sy_a(power)-1.6:.1f}" width="3.2" height="3.2" fill="{BLU}"/>')
    for m,k in samples:
        y = sy_a(bound_log2(m,k))
        b.append(f'<circle data-length="{m}" data-odd="{k}" cx="{sx_a(m):.1f}" cy="{y:.1f}" r="2.2" fill="{ACC}"/>')
    b.append(f'<line x1="{left_edge+3:.1f}" y1="{level-11:.1f}" x2="{right_edge-3:.1f}" y2="{level-11:.1f}" stroke="{INK}" stroke-width="0.95" marker-start="url(#f7-ink-rev)" marker-end="url(#f7-ink)"/>')
    b.append(f'<text x="{(left_edge+right_edge)/2:.1f}" y="{level-15:.1f}" text-anchor="middle" {SERIF} font-size="6.9" fill="{INK}">No failure in this interval</text>')
    b.append(f'<text x="{left_edge-3:.1f}" y="{level-4:.1f}" text-anchor="end" {SERIF} font-size="6.7" fill="{BLU}">{last}</text>')
    b.append(f'<text x="{right_edge-5:.1f}" y="{sy_a(bound_log2(*first))+2:.1f}" text-anchor="end" {SERIF} font-size="6.5" fill="{ACC}">{cutoff:,}</text>')
    b.append(f'<text x="{sx_a(upper[0]):.1f}" y="{level+10:.1f}" text-anchor="middle" {SERIF} font-size="6.6" fill="{ACC}">At {upper[0]:,}, still below the limit</text>')
    b.append(f'<text x="{ax0+4}" y="{sy_a(31):.1f}" {SERIF} font-size="6.6" fill="{BLU}">Squares: longest</text>')
    b.append(f'<text x="{ax0+4}" y="{sy_a(26):.1f}" {SERIF} font-size="6.6" fill="{BLU}">first crossing in</text>')
    b.append(f'<text x="{ax0+4}" y="{sy_a(21):.1f}" {SERIF} font-size="6.6" fill="{BLU}">each sweep</text>')
    b.append(f'<text x="{sx_a(3000):.1f}" y="{sy_a(12):.1f}" {SERIF} font-size="6.6" fill="{ACC}">Dots: selected ceilings</text>')
    b.append(f'<text x="{sx_a(3000):.1f}" y="{sy_a(6):.1f}" {SERIF} font-size="6.3" fill="{INK2}">Above the limit the test is inconclusive.</text>')

    bx0, bx1 = 338.0, 526.0
    by0, by1 = 174.0, 38.0
    b.append(f'<text x="{(bx0+bx1)/2}" y="27" text-anchor="middle" {SERIF} font-size="7.5" font-weight="700" fill="{INK}">(b) 3x + 5: 13 non-descents at first crossing</text>')
    b.append(f'<text x="{(bx0+bx1)/2}" y="35" text-anchor="middle" {SERIF} font-size="6.7" fill="{INK}">Positive odd starts &lt; 2^32, coprime to 5, k &#x2265; 2</text>')

    # The archived sweep supplies the starts. Replay each first crossing
    # and its consecutive tail crossings from the actual intermediate states.
    (count, values, longest), = re.findall(
        r"^  family +recorded, q = 5, H = 32: (\d+) starts: ([\d, ]+) \(171: m/k = (\d+)/",
        record, re.M)
    starts = [int(x) for x in values.split(",")]
    if len(set(starts)) != len(starts) or len(starts) != int(count):
        raise ValueError("incomplete or repeated bias-five starts")
    fails_q5 = []
    for x in starts:
        if not (0 < x < 2**32 and x%2 and x%5):
            raise ValueError("ineligible bias-five start")
        path, M = [x], 1
        for m in range(1, int(longest)+1):
            if path[-1] & 1:
                M *= 3
            path.append(T_map(path[-1], 5))
            if 1 << m > M:
                break
        if 1 << m <= M or M < 9 or path[-1] < x:
            raise ValueError(f"recheck bias-five crossing at {x}")
        start, tail_m, all_desc = 1, 1, True
        for j in range(1, m):
            if path[j] & 1:
                tail_m *= 3
            if 1 << (j+1-start) > tail_m:
                all_desc &= path[j+1] < path[start]
                start, tail_m = j+1, 1
        assert start == m
        fails_q5.append((x, m, path[-1], all_desc))
    assert [x for x, _, _, descends in fails_q5 if descends] == [19, 23, 71, 99, 103, 187, 347]

    def sx_b(m: float) -> float:
        return bx0 + (math.log10(m / 3.5) / math.log10(750.0 / 3.5)) * (bx1 - bx0)

    def sy_b(x: float) -> float:
        return by0 - (math.log10(x / 2.0) / math.log10(550.0 / 2.0)) * (by0 - by1)

    b.append(f'<rect x="{bx0}" y="{by1}" width="{bx1-bx0}" height="{by0-by1}" fill="{WASH}" opacity="0.65"/>')
    for mv in (5, 10, 30, 100, 500):
        xv = sx_b(mv)
        b.append(f'<line x1="{xv:.1f}" y1="{by0}" x2="{xv:.1f}" y2="{by1}" stroke="{RULE}" stroke-width="0.45"/>')
        b.append(f'<text x="{xv:.1f}" y="{by0+10.5}" text-anchor="middle" {SERIF} font-size="6.4" fill="{INK2}">{mv}</text>')
    for xv_val in (3, 10, 30, 100, 350):
        yv = sy_b(xv_val)
        b.append(f'<line x1="{bx0}" y1="{yv:.1f}" x2="{bx1}" y2="{yv:.1f}" stroke="{RULE}" stroke-width="0.45"/>')
        b.append(f'<text x="{bx0-4}" y="{yv+2.4:.1f}" text-anchor="end" {SERIF} font-size="6.4" fill="{INK2}">{xv_val}</text>')

    b.append(f'<line x1="{bx0}" y1="{by0}" x2="{bx1}" y2="{by0}" stroke="{INK}" stroke-width="0.8"/>')
    b.append(f'<line x1="{bx0}" y1="{by0}" x2="{bx0}" y2="{by1}" stroke="{INK}" stroke-width="0.8"/>')
    b.append(f'<text x="{(bx0+bx1)/2}" y="{by0+22}" text-anchor="middle" {SERIF} font-size="7.0" font-style="italic" fill="{INK}">first-crossing length m (log scale)</text>')
    b.append(f'<text transform="translate(317 106) rotate(-90)" text-anchor="middle" {SERIF} font-size="7" fill="{INK}">starting value (log scale)</text>')

    for x, m, y_arr, all_desc in fails_q5:
        px, py = sx_b(m), sy_b(x)
        b.append(f'<g data-start="{x}" data-gain="{y_arr-x}" data-steps="{m}">'
                 f'<title>Start {x}, first crossing {m}, arrival {y_arr}, gain {y_arr-x:+d}</title>')
        if all_desc:
            # At length five, 19 and 23 are less than five drawing units apart.
            radius = 1.9 if m == 5 else 3.2
            b.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{radius}" fill="{ACC}" stroke="#ffffff" stroke-width="0.7"/>')
        else:
            b.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.2" fill="#ffffff" stroke="{BLU}" stroke-width="1.2"/>')
        if y_arr == x:
            b.append(f'<path d="M{px-3.8:.1f},{py:.1f}h7.6" stroke="white" stroke-width="2"/>')
            b.append(f'<path d="M{px-3.8:.1f},{py:.1f}h7.6" stroke="{INK}" stroke-width="1"/>')
        b.append("</g>")

    p99x, p99y = sx_b(27), sy_b(99)
    b.append(f'<line x1="{p99x-3.5:.1f}" y1="{p99y-1.5:.1f}" x2="{sx_b(14.5):.1f}" y2="{sy_b(220):.1f}" stroke="{ACC}" stroke-width="0.65"/>')
    b.append(f'<text x="{bx0+4}" y="{sy_b(410):.1f}" text-anchor="start" {SERIF} font-size="6.5" font-weight="700" fill="{ACC}">99 &#x2192; 109 (m=27)</text>')
    b.append(f'<text x="{bx0+4}" y="{sy_b(295):.1f}" text-anchor="start" {SERIF} font-size="6.0" fill="{INK2}">all tail crossings descend</text>')

    p171x, p171y = sx_b(485), sy_b(171)
    b.append(f'<line x1="{p171x-2.5:.1f}" y1="{p171y+2.5:.1f}" x2="{p171x-16:.1f}" y2="{p171y+21:.1f}" stroke="{BLU}" stroke-width="0.65"/>')
    b.append(f'<text x="{bx1-3}" y="{p171y+30:.1f}" text-anchor="end" {SERIF} font-size="6.5" font-weight="700" fill="{BLU}">171 &#x2192; 347 (m=485)</text>')
    b.append(f'<text x="{bx1-3}" y="{p171y+38:.1f}" text-anchor="end" {SERIF} font-size="6.0" fill="{INK2}">gain +176 after 306 odd steps</text>')

    lgx = sx_b(62)
    b.append(f'<rect x="{lgx-5:.1f}" y="{by0-29}" width="{bx1-lgx+3:.1f}" height="25" rx="2.5" fill="#ffffff" opacity="0.9" stroke="{RULE}" stroke-width="0.5"/>')
    b.append(f'<circle cx="{lgx+2:.1f}" cy="{by0-21}" r="2.7" fill="{ACC}"/>')
    b.append(f'<text x="{lgx+8:.1f}" y="{by0-18.8}" {SERIF} font-size="6.1" fill="{INK}">7: all tail crossings descend</text>')
    b.append(f'<circle cx="{lgx+2:.1f}" cy="{by0-10}" r="2.7" fill="#ffffff" stroke="{BLU}" stroke-width="1.1"/>')
    b.append(f'<text x="{lgx+8:.1f}" y="{by0-7.8}" {SERIF} font-size="6.1" fill="{INK}">6: a tail crossing fails</text>')
    returns = sum(x == y for x, _, y, _ in fails_q5)
    b.append(f'<text x="{(bx0+bx1)/2}" y="{by0+31}" text-anchor="middle" {SERIF} font-size="6.3" fill="{INK}">Bar through a point: return ({returns}). Other points: rise ({len(fails_q5)-returns}).</text>')

    return wrap_svg(w, h, "\n".join(b), arrow_defs("f7"))


# =============================================================================
# F8: NATIVE VERTICAL LAW 10 CARRY TOWER — 27 vs -5 SPLIT AT j = 5 (232 x 520)
# =============================================================================

def law10_trace(x0: int, m: int = 12) -> list[dict]:
    y = x0
    w = []
    for _ in range(m):
        w.append(y & 1)
        y = T_map(y)
    od = [d for d, bit in enumerate(w) if bit]
    W = 1 << m
    e = [((1 << d) * (-pow(3, -(i + 1), W))) % W for i, d in enumerate(od)]
    N = 0
    rows = []
    for j in range(m):
        Tj = sum(1 for i, d in enumerate(od) if d < j and ((e[i] >> j) & 1))
        bj = ((x0 % W) >> j) & 1
        rj = w[j]
        assert rj == (Tj + N + bj) % 2
        N_next = (Tj + rj + N - bj) // 2
        rows.append({"j": j, "b": bj, "T": Tj, "N": N, "TN": Tj + N, "r": rj, "N_next": N_next})
        N = N_next
    return rows


def make_f8() -> str:
    w, h = 232, 520
    tr27 = law10_trace(27, 12)
    trm5 = law10_trace(-5, 12)
    assert tr27[5]["TN"] == 3 and tr27[5]["b"] == 0 and tr27[5]["N_next"] == 2
    assert trm5[5]["TN"] == 3 and trm5[5]["b"] == 1 and trm5[5]["N_next"] == 1
    for j in range(5):
        assert tr27[j] == trm5[j]

    b = []
    b.append(f'<text x="{w/2}" y="14" text-anchor="middle" {SERIF} font-size="9.0" font-weight="700" fill="{INK}">Proposition 11 carry tower: +27 vs. &#x2212;5</text>')
    b.append(f'<text x="{w/2}" y="25" text-anchor="middle" {SERIF} font-size="6.8" font-style="italic" fill="{INK2}">bit columns j = 0..11; 27 &#x2261; &#x2212;5 (mod 2&#x2075;), split at j = 5</text>')
    b.append(f'<line x1="10" y1="30" x2="{w-10}" y2="30" stroke="{RULE}" stroke-width="0.6"/>')

    xc = 116.0
    y0 = 67.0
    row_h = 34.0

    b.append(f'<rect x="10" y="33" width="96" height="21" rx="2.5" fill="{BLU_SOFT}" stroke="{BLU}" stroke-width="0.7"/>')
    b.append(f'<text x="58" y="42.5" text-anchor="middle" {SERIF} font-size="7.6" font-weight="700" fill="{BLU}">x&#x2080; = +27</text>')
    b.append(f'<text x="58" y="51" text-anchor="middle" {SERIF} font-size="5.8" fill="{INK2}">&#x2026;000011011&#x2082; (b<tspan dy="1.5" font-size="4.3">j</tspan><tspan dy="-1.5">=0 past j=4)</tspan></text>')

    b.append(f'<rect x="126" y="33" width="96" height="21" rx="2.5" fill="{ACC_SOFT}" stroke="{ACC}" stroke-width="0.7"/>')
    b.append(f'<text x="174" y="42.5" text-anchor="middle" {SERIF} font-size="7.6" font-weight="700" fill="{ACC}">x&#x2080; = &#x2212;5</text>')
    b.append(f'<text x="174" y="51" text-anchor="middle" {SERIF} font-size="5.8" fill="{INK2}">&#x2026;111111011&#x2082; (b<tspan dy="1.5" font-size="4.3">j</tspan><tspan dy="-1.5">=1 past j=4)</tspan></text>')

    b.append(f'<text x="20" y="{y0-4}" text-anchor="middle" {SERIF} font-size="5.8" fill="{MUTED}">b<tspan dy="1.5" font-size="4.3">j</tspan></text>')
    b.append(f'<text x="48" y="{y0-4}" text-anchor="middle" {SERIF} font-size="5.8" fill="{MUTED}">T+N</text>')
    b.append(f'<text x="76" y="{y0-4}" text-anchor="middle" {SERIF} font-size="5.8" fill="{MUTED}">r<tspan dy="1.5" font-size="4.3">j</tspan></text>')
    b.append(f'<text x="97" y="{y0-4}" text-anchor="middle" {SERIF} font-size="5.8" fill="{MUTED}">N&#x2032;</text>')

    b.append(f'<text x="135" y="{y0-4}" text-anchor="middle" {SERIF} font-size="5.8" fill="{MUTED}">N&#x2032;</text>')
    b.append(f'<text x="156" y="{y0-4}" text-anchor="middle" {SERIF} font-size="5.8" fill="{MUTED}">r<tspan dy="1.5" font-size="4.3">j</tspan></text>')
    b.append(f'<text x="184" y="{y0-4}" text-anchor="middle" {SERIF} font-size="5.8" fill="{MUTED}">T+N</text>')
    b.append(f'<text x="212" y="{y0-4}" text-anchor="middle" {SERIF} font-size="5.8" fill="{MUTED}">b<tspan dy="1.5" font-size="4.3">j</tspan></text>')
    b.append(f'<text x="{xc}" y="{y0-4}" text-anchor="middle" {SERIF} font-size="5.8" font-weight="700" fill="{INK2}">j</text>')

    b.append(f'<rect x="10" y="{y0+1}" width="212" height="{5*row_h-3}" rx="3" fill="{WASH}" stroke="{RULE}" stroke-width="0.6"/>')

    y_f5 = y0 + 5 * row_h
    b.append(f'<rect x="8" y="{y_f5-1}" width="216" height="{row_h+1}" rx="3" fill="{GOLD_SOFT}" stroke="{GOLD}" stroke-width="1.35"/>')

    y_div = y0 + 6 * row_h + 2
    b.append(f'<rect x="10" y="{y_div}" width="96" height="{6*row_h-4}" rx="3" fill="{BLU_SOFT}" opacity="0.45"/>')
    b.append(f'<rect x="126" y="{y_div}" width="96" height="{6*row_h-4}" rx="3" fill="{ACC_SOFT}" opacity="0.45"/>')
    b.append(f'<line x1="{xc}" y1="{y_f5}" x2="{xc}" y2="{y0+12*row_h}" stroke="{RULE}" stroke-width="0.7" stroke-dasharray="2,2"/>')

    for j in range(12):
        yy = y0 + j * row_h
        yc = yy + row_h * 0.50
        L = tr27[j]
        R = trm5[j]

        if j > 0 and j != 5 and j != 6:
            b.append(f'<line x1="12" y1="{yy}" x2="104" y2="{yy}" stroke="{RULE}" stroke-width="0.4"/>')
            b.append(f'<line x1="128" y1="{yy}" x2="220" y2="{yy}" stroke="{RULE}" stroke-width="0.4"/>')

        badge_bg = GOLD if j == 5 else ("#e5e4df" if j < 5 else "#ffffff")
        badge_fg = "#ffffff" if j == 5 else INK
        b.append(f'<circle cx="{xc}" cy="{yc:.1f}" r="7.2" fill="{badge_bg}" stroke="{GOLD if j==5 else RULE}" stroke-width="0.8"/>')
        b.append(f'<text x="{xc}" y="{yc+0.2:.1f}" text-anchor="middle" dominant-baseline="central" {SERIF} font-size="7.2" font-weight="700" fill="{badge_fg}">{j}</text>')

        col_L = BLU if j >= 5 else INK
        b.append(f'<text x="20" y="{yc+0.2:.1f}" text-anchor="middle" dominant-baseline="central" {MONO} font-size="7.6" font-weight="{"700" if j==5 else "400"}" fill="{col_L}">{L["b"]}</text>')
        b.append(f'<text x="48" y="{yc+0.2:.1f}" text-anchor="middle" dominant-baseline="central" {SERIF} font-size="7.6" fill="{INK}">{L["TN"]}</text>')
        rf_L = BLU_SOFT if L["r"] == 0 else ACC_SOFT
        rc_L = BLU if L["r"] == 0 else ACC
        b.append(f'<rect x="69.0" y="{yc-6.5:.1f}" width="14" height="13.0" rx="2.2" fill="{rf_L}" stroke="{rc_L}" stroke-width="0.75"/>')
        b.append(f'<text x="76" y="{yc+0.2:.1f}" text-anchor="middle" dominant-baseline="central" {MONO} font-size="7.8" font-weight="700" fill="{rc_L}">{L["r"]}</text>')
        b.append(f'<text x="97" y="{yc+0.2:.1f}" text-anchor="middle" dominant-baseline="central" {SERIF} font-size="7.8" font-weight="700" fill="{BLU if j>=5 else INK2}">{L["N_next"]}</text>')

        col_R = ACC if j >= 5 else INK
        b.append(f'<text x="135" y="{yc+0.2:.1f}" text-anchor="middle" dominant-baseline="central" {SERIF} font-size="7.8" font-weight="700" fill="{ACC if j>=5 else INK2}">{R["N_next"]}</text>')
        rf_R = BLU_SOFT if R["r"] == 0 else ACC_SOFT
        rc_R = BLU if R["r"] == 0 else ACC
        b.append(f'<rect x="149.0" y="{yc-6.5:.1f}" width="14" height="13.0" rx="2.2" fill="{rf_R}" stroke="{rc_R}" stroke-width="0.75"/>')
        b.append(f'<text x="156" y="{yc+0.2:.1f}" text-anchor="middle" dominant-baseline="central" {MONO} font-size="7.8" font-weight="700" fill="{rc_R}">{R["r"]}</text>')
        b.append(f'<text x="184" y="{yc+0.2:.1f}" text-anchor="middle" dominant-baseline="central" {SERIF} font-size="7.6" fill="{INK}">{R["TN"]}</text>')
        b.append(f'<text x="212" y="{yc+0.2:.1f}" text-anchor="middle" dominant-baseline="central" {MONO} font-size="7.6" font-weight="{"700" if j==5 else "400"}" fill="{col_R}">{R["b"]}</text>')

        if j < 11:
            y_a1, y_a2 = yc + 6.3, yy + row_h + 7.2
            b.append(f'<line x1="97" y1="{y_a1:.1f}" x2="97" y2="{y_a2:.1f}" stroke="{BLU if j>=5 else MUTED}" stroke-width="0.9" marker-end="url(#{"f8-blu" if j>=5 else "f8-ink"})" opacity="0.75"/>')
            b.append(f'<line x1="135" y1="{y_a1:.1f}" x2="135" y2="{y_a2:.1f}" stroke="{ACC if j>=5 else MUTED}" stroke-width="0.9" marker-end="url(#{"f8-acc" if j>=5 else "f8-ink"})" opacity="0.75"/>')

        if j == 5:
            b.append(f'<text x="58" y="{yy+row_h-3.0:.1f}" text-anchor="middle" {SERIF} font-size="5.8" font-weight="700" fill="{BLU}">b&#x2085;=0 &#x21D2; &#x2308;3/2&#x2309; = 2 &#x2191;</text>')
            b.append(f'<text x="174" y="{yy+row_h-3.0:.1f}" text-anchor="middle" {SERIF} font-size="5.8" font-weight="700" fill="{ACC}">b&#x2085;=1 &#x21D2; &#x230A;3/2&#x230B; = 1 &#x2193;</text>')

    y_ft = y0 + 12 * row_h + 4
    b.append(f'<rect x="10" y="{y_ft}" width="96" height="34" rx="2.5" fill="{BLU_SOFT}" stroke="{BLU}" stroke-width="0.75"/>')
    b.append(f'<text x="58" y="{y_ft+11}" text-anchor="middle" {SERIF} font-size="6.8" font-weight="700" fill="{BLU}">+27: ceiling carry</text>')
    b.append(f'<text x="58" y="{y_ft+20}" text-anchor="middle" {SERIF} font-size="6.1" fill="{INK2}">carries lift; crosses at</text>')
    b.append(f'<text x="58" y="{y_ft+29}" text-anchor="middle" {SERIF} font-size="6.1" fill="{INK2}">m = 59 (27 &#x21A6; 23)</text>')

    b.append(f'<rect x="126" y="{y_ft}" width="96" height="34" rx="2.5" fill="{ACC_SOFT}" stroke="{ACC}" stroke-width="0.75"/>')
    b.append(f'<text x="174" y="{y_ft+11}" text-anchor="middle" {SERIF} font-size="6.8" font-weight="700" fill="{ACC}">&#x2212;5: floor carry</text>')
    cycle, bits = orbit(-5, 3)
    assert cycle[-1] == cycle[0] and bits == [row["r"] for row in trm5[:3]]
    path = " &#x2192; ".join(str(x).replace("-", "&#x2212;") for x in cycle)
    period = "".join(map(str, bits))
    b.append(f'<text x="174" y="{y_ft+20}" text-anchor="middle" {SERIF} font-size="6.1" fill="{INK2}">{path}</text>')
    b.append(f'<text x="174" y="{y_ft+29}" text-anchor="middle" {SERIF} font-size="6.1" fill="{INK2}">{period} {period}&#x2026; (never crosses)</text>')

    return wrap_svg(w, h, "\n".join(b), arrow_defs("f8"))


def main() -> None:
    makers = [
        ("F1_seam_cascade.svg", make_f1),
        ("F2_lever_balance.svg", make_f2),
        ("F3_equipoise_semigroup.svg", make_f3),
        ("F4_hamming_cosets.svg", make_f4),
        ("F5_vertical_depth_well.svg", make_f5),
        ("F6_lattice_phase_panoramic.svg", make_f6),
        ("F7_exclusion_window_falsifier.svg", make_f7),
        ("F8_vertical_carry_tower.svg", make_f8),
    ]
    forbidden_entities = ("&#x209A;", "&#x1D63;", "&#x2C7C;", "&#x1D4F;", "&#x1D38;")
    for name, fn in makers:
        svg = fn()
        for bad in forbidden_entities:
            assert bad not in svg, f"{name} contains tofu-risk Unicode entity {bad}"
        (OUT / name).write_text(svg, encoding="utf-8")
        print(f"wrote {OUT / name} ({len(svg):,} bytes)")


if __name__ == "__main__":
    main()
