#!/usr/bin/env python3
"""Automated HTML <-> amsart LaTeX 1:1 parity & arXiv readiness verifier."""
from __future__ import annotations
import re
import runpy
import xml.etree.ElementTree as ET
import subprocess
import sys
from pathlib import Path

if __package__:
    from .sop_gate import without_tex_comments
else:
    from sop_gate import without_tex_comments


ROOT = Path(__file__).resolve().parent.parent
TEX = ROOT / "arxiv_submission" / "Collatz_Residual.tex"
ABS = ROOT / "arxiv_submission" / "ABSTRACT_ARXIV.txt"
SVGDIR = ROOT / "manuscript" / "figures"
ANC = ROOT / "arxiv_submission" / "anc" / "collatz_companion.py"

fails: list[str] = []


def check(label: str, ok: bool, detail: str = "") -> None:
    if ok:
        print(f"PASS  {label}" + (f" ({detail})" if detail else ""))
    else:
        print(f"FAIL  {label}" + (f" -- {detail}" if detail else ""))
        fails.append(label)


def incorrect_steps(root):
    """Reconstruct the printed rows from the rule and individual levels."""
    groups = [g for g in root.findall("{*}g") if g.get("id","").startswith("step-")]
    if len(groups) != 12:
        return ["row count"]
    bad = []
    x = 7
    for j,g in enumerate(groups,1):
        v = (3*x+1)//2 if x%2 else x//2
        levels = [0]*8
        for n in range(min(x,v)+1,max(x,v)+1):
            levels[n%8] += 1 if v>x else -1
        expected = [str(j),str(x),"→",str(v),str(~x),"→",str(~v),
                    "EO"[x%2]+" → "+"EO"[v%2]]
        expected.extend(f"{z:+d}" if z else "0" for z in (x-v,v-x,~(x-v),*levels))
        nodes = sorted(g.findall("{*}text"),key=lambda t:float(t.attrib["x"]))
        values = [t.text.replace("−","-") for t in nodes]
        if g.get("id") != f"step-{j}" or values != expected:
            bad.append(j)
        x = v
    return bad


def check_cycle_figure(svg):
    """Read the drawn cycle in the order of the displayed start at -5."""
    start = -5
    x = start
    states = [x]
    bits = []
    for _ in range(3):
        bits.append(x % 2)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        states.append(x)
    word = "".join(map(str, bits))
    labels = ["".join(node.itertext()) for node in ET.fromstring(svg).findall("{*}text")]
    path = " → ".join(str(x).replace("-", "−") for x in states)
    return (x == start and all(3 ** sum(bits[:m]) > 2 ** m for m in (1, 2, 3))
            and labels.count(path) == 1 and labels.count(f"{word} {word}… (never crosses)") == 1)


def main() -> int:
    source = TEX.read_text(encoding="utf-8")
    tex = without_tex_comments(source)
    abs_txt = ABS.read_text(encoding="utf-8").strip()

    # 1. Abstract cap & citation-free
    check("arXiv metadata abstract <= 1,920 chars", len(abs_txt) <= 1920, f"{len(abs_txt)} chars")
    check("arXiv metadata abstract citation-free", not re.search(r"\[\d+", abs_txt))

    # 2. Structural counts
    check("documentclass amsart", r"\documentclass[11pt,reqno]{amsart}" in tex)
    check("Author line TheCosmicPattern", r"\author{TheCosmicPattern}" in tex)
    check("MSC 2020 present", "11B83" in tex and "11A55" in tex)
    check("All 8 numbered equations \\label{eq:1..8}", all(f"\\label{{eq:{i}}}" in tex for i in range(1, 9)))
    n_prop = tex.count(r"\begin{proposition}")
    n_papp = tex.count(r"\begin{propapp}")
    n_eobs = tex.count(r"\begin{empobs}")
    n_lem = tex.count(r"\begin{lemma}")
    n_tbl = tex.count(r"\begin{tabular}")
    check("All 11 main Propositions (\\begin{proposition})", n_prop == 11, f"count={n_prop}")
    check("All 3 Appendix C Propositions (\\begin{propapp})", n_papp == 3, f"count={n_papp}")
    check("All 2 Empirical Observations (\\begin{empobs})", n_eobs == 2, f"count={n_eobs}")
    check("All 9 Lemmas (\\begin{lemma})", n_lem == 9, f"count={n_lem}")
    check("Main Structural Theorem + Corollary present", r"\begin{theorem*}" in tex and r"\begin{corollary*}" in tex)
    check("All 8 vector figures referenced", tex.count(r"\begin{figure}") == 8 and all(f"F{i}_" in tex for i in range(1, 9)))
    inspected = subprocess.run([sys.executable, "-B", str(ROOT / "tools/build_arxiv_figs.py"), "--check"])
    check("Eight named figure PDFs inspected for Type 3 fonts and raster images", inspected.returncode == 0)
    check("All 12 tables present (\\begin{tabular})", n_tbl == 12, f"count={n_tbl}")
    expected_refs = {f"ref{i}" for i in range(1, 25)}
    entries = re.findall(r"\\bibitem\{([^}]+)\}", tex)
    check("Exactly one bibliography entry for each key ref1..ref24",
          len(entries) == len(expected_refs) and set(entries) == expected_refs)

    # 3. Citation resolution
    cited = set()
    for m in re.finditer(r"\\cite\{([^}]+)\}", tex):
        for k in m.group(1).split(","):
            cited.add(k.strip())
    check("Exact citation bijection ref1..ref24", cited == expected_refs, f"missing={sorted(expected_refs - cited)}, extra={sorted(cited - expected_refs)}")

    # 4. Balanced environments & no leftover HTML/MathML
    begins = re.findall(r"\\begin\{([^}]+)\}", tex)
    ends = re.findall(r"\\end\{([^}]+)\}", tex)
    check("Balanced \\begin / \\end environments", len(begins) == len(ends) and sorted(begins) == sorted(ends), f"begins={len(begins)}, ends={len(ends)}")
    abs_m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", tex, flags=re.S)
    check("Non-empty LaTeX abstract (>400 chars)", bool(abs_m) and len(abs_m.group(1).strip()) > 400, f"{len(abs_m.group(1).strip()) if abs_m else 0} chars")
    check("Zero adjacent empty $$ math collisions", "$$" not in tex, f"count={tex.count('$$')}")
    check("Zero unescaped {0,1} set braces in math", r"\in {0" not in tex and r"{{0, 1}}" not in tex)
    check("Zero leftover HTML/MathML tags", not re.search(r"<(?:math|span|div|figure|table|p|mi|mn|mo)\b", tex))
    check("Zero leftover HTML entities (&amp; / &#x...)", not re.search(r"&#x?[0-9a-fA-F]+;|&(?:nbsp|lt|gt|mdash|ndash);", tex))
    check("Zero unescaped unicode math glyphs outside ASCII/LaTeX",
          not re.search(r"[−×⋅≤≥≠≡¬→↦⇒⇔∞∑∏⌊⌋⌈⌉⟨⟩⊤⊕∪∩ℋℤℚℝℕαβγδεηθκλμνξπρστφχψωΔΘΛΩ]", tex))
    non_ascii = sorted(set((ch, hex(ord(ch))) for ch in source if ord(ch) > 127))
    check("Pure 7-bit ASCII LaTeX (zero non-ASCII inputenc traps)", not non_ascii, f"found={non_ascii}")
    app_part = tex.split(r"\appendix", 1)[1] if r"\appendix" in tex else ""
    app_secs = re.findall(r"\\section\{", app_part)
    check("Exact 3 appendix \\section commands (Appendices A, B, C)", len(app_secs) == 3, f"count={len(app_secs)}")
    odd_dollar = [i for i, par in enumerate(tex.split("\n\n")) if par.replace(r"\$", "").count("$") % 2 != 0]
    check("Zero odd-$ inline-math paragraphs", not odd_dollar, f"odd_paras={odd_dollar}")

    # 5. Headline numerical constants 1:1 parity
    constants = ["17,087,914", "17,087,915", "10,444,046", "10,444,047", "105,000", "2,593",
                 "99,729", "72,058", "1.8137", "26.04", "2.1588", "0.843", "5,093,912", "964", "483", "502,523"]
    missing_c = [c for c in constants if c not in tex]
    check("All 16 headline numerical constants present verbatim in .tex", not missing_c, f"missing={missing_c}")

    # 6. Ancillary companion present and byte-identical to current draft
    check("anc/collatz_companion.py byte-identical to manuscript",
          ANC.exists() and ANC.read_bytes() == (ROOT / "manuscript" / "collatz_companion.py").read_bytes())

    # 7. Source SVGs free of tofu-risk Unicode subscript/superscript entities
    bad_entities = ("&#x209A;", "&#x1D63;", "&#x2C7C;", "&#x1D4F;", "&#x1D38;")
    svg_hits = []
    for svg in sorted(SVGDIR.glob("F*.svg")):
        s = svg.read_text(encoding="utf-8")
        found = [e for e in bad_entities if e in s]
        if found:
            svg_hits.append(f"{svg.name}:{found}")
    check("All 8 source SVGs free of tofu-risk Unicode entities", not svg_hits, f"hits={svg_hits}")
    # The two copies could agree on an empty sweep. Run the shipped
    # companion alone and count prefixes without using its start table.
    import tempfile, shutil
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        tool = root / ANC.name
        shutil.copyfile(ANC, tool)
        guard = subprocess.run([sys.executable,"-IO",str(tool),"--sources","src"],
                               cwd=tmp,capture_output=True,text=True)
        check("Audit requires assertions",guard.returncode!=0 and "requires assertions" in guard.stderr)
        if shutil.which("cc"):
            subprocess.run([sys.executable,"-I",str(tool),"--sources","src"],cwd=tmp,check=True)
            subprocess.run(["cc","-O2","src/sweep.c","-o","sweep"],cwd=tmp,check=True)
            def sweep(*args):
                return subprocess.run([str(root/"sweep"),*map(str,args)],capture_output=True,text=True)
            for args in ((18,2),(18,0,0),(18,2,2),(18,2,"bad"),(18,65536,65535)):
                rejected = sweep(*args)
                check(f"Reject stripe {args}", rejected.returncode==2 and
                      ("usage:" in rejected.stderr or "require 1 <= S" in rejected.stderr))
            live, crossed, sizes = {1:1}, 0, {}
            for m in range(2,40):
                nxt = {}
                for odds,count in live.items():
                    for k in (odds,odds+1):
                        if 2**m>3**k:
                            crossed += count
                        else:
                            nxt[k] = nxt.get(k,0)+count
                live = nxt
                sizes[m] = crossed, 2*sum(live.values())
            def totals(*args):
                result = sweep(*args)
                result.check_returncode()
                return tuple(map(int,re.findall(r"(?:crossings through \d+|lifts followed|longest lift crossing): (\d+)",result.stdout)))
            common = sizes[16][0]
            full = totals(18)
            halves = [totals(18,2,i) for i in range(2)]
            check("Stripe counts share only the early prefix",
                  len(full)==4 and all(len(h)==4 and h[0]==common and h[2]>0 for h in halves)
                  and full[:3]==(common,sizes[18][0]-common,sizes[18][1])
                  and full[1:]==(sum(h[1] for h in halves),sum(h[2] for h in halves),max(h[3] for h in halves)))
            records = re.findall(r"stripe (\d+) of 2: first crossings 2<=m<=39: (\d+)  positive lifts followed: (\d+)",tool.read_text())
            check("Recorded sweep counts conserve the prefix population",
                  sorted(s for s,_,_ in records)==["0","1"] and
                  (sum(int(n) for _,n,_ in records)-common,sum(int(n) for _,_,n in records))==sizes[39])
        else:
            print("SKIP  stripe execution requires cc")
    drawings = runpy.run_path(str(SVGDIR/"gen_v22_figs.py"))
    for n in (1,2,4,5,7):
        page, = SVGDIR.glob(f"F{n}_*.svg")
        check(f"F{n} matches its generator", drawings[f"make_f{n}"]()==page.read_text(encoding="utf8"))

    # Bound log(3)/log(2) independently of the drawing. After n odd
    # powers of z=(x-1)/(x+1), the remaining terms of log(x) are
    # bounded by replacing every denominator with the first omitted one.
    from fractions import Fraction as Q
    def bounds(x,n):
        z = Q(x-1,x+1)
        lower = sum(2*z**j/j for j in range(1,2*n,2))
        return lower, lower + 2*z**(2*n+1)/((2*n+1)*(1-z*z))
    n = 1
    while True:
        a,b = bounds(3,n)
        c,d = bounds(2,n)
        lo,hi = a/d,b/c
        L,k = 17087915,10781274
        if hi-lo < Q(1,4*k*k):
            break
        n *= 2
    gate = ET.parse(SVGDIR/"F5_vertical_depth_well.svg")
    labels = {t.text:t for t in gate.findall("{*}text") if "/" in (t.text or "")}
    # A genuine ratio on the wrong side of the spine tells the opposite
    # story. Check the two ends of each leader against its labelled limit.
    def limit(label, side, verdict):
        if label not in labels:
            return False
        t = labels[label]
        x, y = float(t.get("x")), float(t.get("y"))
        stem = [p for p in gate.findall("{*}line") if p.get("x1")==p.get("x2")
                and p.get("y1")!=p.get("y2")]
        if len(stem)!=1:
            return False
        center = float(stem[0].get("x1"))
        leaders = [p for p in gate.findall("{*}line")
                   if abs(float(p.get("x2"))-x)<3 and abs(float(p.get("y2"))-y)<12]
        if len(leaders)!=1:
            return False
        u,v = (float(leaders[0].get(k)) for k in ("x1","y1"))
        nearby = [p for p in gate.findall("{*}circle")
                  if (float(p.get("cx"))-u)**2+(float(p.get("cy"))-v)**2<4**2]
        return (len(nearby)==1 and (x-center)*side>0
                and (float(nearby[0].get("cx"))-center)*side>0
                and label+" is "+verdict in gate.findtext("{*}desc",""))
    check("F5 exact labels and opposite sides of the band",
          limit(f"{L}/{k}",1,"inside") and limit("10444047/6589460",-1,"outside")
          and Q(L,k)-Q(1,2*k*k) < lo < hi < Q(L,k)
          and Q(10444047,6589460)+Q(1,2*6589460**2) < lo
          and hi < Q(17090000,10780000)-Q(1,2*10780000**2))

    # Count the 1, 14 and 1 words of weights 0, 4 and 8 in H8.
    # Dropping the last word changes both the total and its divisor.
    f4 = ET.parse(SVGDIR/"F4_hamming_cosets.svg")
    labels = f4.findall("{*}text")
    total = 1+14*3**4
    # Read each row across the picture. The dashed unit line calibrates
    # the width even if the labels and all embedded copies still agree.
    def row(name,amount,capacity):
        title = [v for v in labels if v.text==name]
        if len(title)!=1:
            return False
        y = Q(title[0].get("y"))
        bars = [p for p in f4.findall("{*}rect") if Q(p.get("y"))<=y<=Q(p.get("y"))+Q(p.get("height"))]
        unit = [p for p in f4.findall("{*}line") if p.get("stroke-dasharray")
                and p.get("x1")==p.get("x2") and Q(p.get("y1"))<=y<=Q(p.get("y2"))]
        if len(bars)!=1 or len(unit)!=1:
            return False
        x = Q(bars[0].get("x"))
        scale = Q(unit[0].get("x1"))-x
        ratio = f"{amount}/{capacity}"
        return (scale>0 and abs(Q(bars[0].get("width"))-scale*Q(amount,capacity))<=Q(1,200)
                and [v.text for v in labels if Q(v.get("y"))==y and Q(v.get("x"))>x]==[ratio]
                and f"{name}: {ratio}, mass {capacity-amount}." in f4.findtext("{*}desc",""))
    check("F4 changed population",row("Code, all words",total+3**8,16*256)
          and row("Code, omit 11111111",total,15*256)
          and row("Other even cosets",3600,4096) and row("Odd cosets",4080,4096))
    f7 = ET.parse(SVGDIR/"F7_exclusion_window_falsifier.svg")
    limits = [(int(x.get("data-power")),int(x.get("data-longest")))
              for x in f7.findall("{*}rect[@data-power]")]
    check("F7 below four only 3 qualifies, with path 3,5,8,4,2",
          limits[:1]==[(2,4)] and limits[-1:]==[(40,550)])
    points = [(int(x.get("data-length")),int(x.get("data-odd")),float(x.get("cy")))
              for x in f7.findall("{*}circle[@data-length]")]
    sweep = f7.find("{*}rect[@data-power='40']")
    level = float(sweep.get("y"))+float(sweep.get("height"))/2
    check("F7 last neighbour and first open length straddle the sweep",
          [p[:2] for p in points[-2:]]==[(301994,190537),(17087915,10781274)]
          and all(y>level for _,_,y in points[:-1]) and points[-1][2]<level
          and not f7.findall("{*}polyline"))
    # Read the signed observation at each plotted start. Swapping a rise
    # with a return keeps all four returns and all nine rises in the count.
    marks = f7.findall("{*}g[@data-start]")
    # Interpolate from the visible ticks, independently of the chart's
    # source limits. Each tick and point is printed to a tenth of a unit.
    from math import log
    def position(value,axis,low,high):
        def tick(n):
            point, = [t for t in f7.findall("{*}text") if t.text==str(n)
                      and float(t.get("x","0"))>300 and
                      (float(t.get("y","0"))>174)==(axis=="x")]
            return float(point.get(axis)) - (2.4 if axis=="y" else 0)
        return tick(low)+(tick(high)-tick(low))*log(value/low)/log(high/low)
    check("F7 population on the standalone drawing",
          any(t.text=="Positive odd starts < 2^32, coprime to 5, k ≥ 2" for t in f7.findall("{*}text"))
          and "positive odd starts below 2 to the power 32 coprime to five, with at least two odd steps"
          in f7.findtext("{*}desc",""))
    plotted = {}
    for mark in marks:
        x = int(mark.get("data-start"))
        m = int(mark.get("data-steps"))
        gain = int(mark.get("data-gain"))
        y, odd = x, 0
        orbit = [x]
        for j in range(1, m+1):
            odd += y%2
            y = (3*y+5)//2 if y%2 else y//2
            orbit.append(y)
            if 2**j > 3**odd:
                break
        circles = mark.findall("{*}circle")
        check(f"F7 point at {x}",len(circles)==1 and 0<x<2**32 and x%2 and x%5
              and abs(float(circles[0].get("cx"))-position(m,"x",5,500))<=0.1
              and abs(float(circles[0].get("cy"))-position(x,"y",3,350))<=0.1)
        check(f"F7 title at {x}",mark.findtext("{*}title")==
              f"Start {x}, first crossing {j}, arrival {y}, gain {y-x:+d}")
        # The fill answers a question about each first crossing after
        # the first step. The bar answers a different one about the whole.
        start, tails = 1, []
        while start < j:
            multiplier = 1
            for end in range(start+1,j+1):
                if orbit[end-1]%2:
                    multiplier *= 3
                if 2**(end-start)>multiplier:
                    break
            tails.append(orbit[end]-orbit[start])
            start = end
        check(f"F7 tail verdict at {x}",len(circles)==1 and bool(tails)
              and circles[0].get("fill")==("#9e2a1c" if max(tails)<0 else "#ffffff"))
        check(f"F7 signed gain at {x}", j == m and 2**m > 3**odd and odd >= 2
              and y-x == gain >= 0 and bool(mark.findall("{*}path")) == (gain == 0))
        plotted[x] = (m,gain)
    check("F7 returns, rises and the omitted descent",
          len(marks) == len(plotted) == 13 and 379 not in plotted
          and "Four return and nine rise. At step 27, 99 rises by ten, 187 and 347 return."
          in f7.findtext("{*}desc","")
          and {x for x,(_,g) in plotted.items() if g == 0} == {19,23,187,347}
          and {x:g for x,(m,g) in plotted.items() if m == 27} == {99:10,187:0,347:0})
    svg = (SVGDIR/"F1_seam_cascade.svg").read_text(encoding="utf8")
    root = ET.fromstring(svg)
    errors = incorrect_steps(root)
    check("F1 twelve signed transfers and 96 addressed counts", errors == [], str(errors))
    first = root.find("{*}g[@id='step-1']")
    if first is not None and len(first.findall("{*}text")) == 19:
        cells = first.findall("{*}text")[-8:]
        cells[0].text, cells[4].text = cells[4].text, cells[0].text
        check("F1 catches misplaced crossing at equal sum", incorrect_steps(root) == [1])
        root.remove(first)
        check("F1 detects omitted step", incorrect_steps(root) == ["row count"])
    else:
        check("F1 first row available for challenges", False)

    f8 = (SVGDIR / "F8_vertical_carry_tower.svg").read_text(encoding="utf-8")
    check("F8: the displayed start fixes the cyclic word", check_cycle_figure(f8))
    check("F8 rejects the word starting one step later",
          not check_cycle_figure(f8.replace("110 110", "101 101")))
    paper = ROOT/"manuscript"/"Collatz_Residual.html"
    if paper.is_file():
        html = paper.read_text(encoding="utf-8")
        for n in range(1,9):
            page, = SVGDIR.glob(f"F{n}_*.svg")
            figures = re.findall(r'<figure\b[^>]*\bid="fig'+str(n)+r'"[^>]*>\s*(<svg\b.*?</svg>)',
                                 html, re.S)
            check(f"F{n} HTML drawing at its address", figures==[page.read_text().strip()])

    if fails:
        print(f"\nPARITY FAILED ({len(fails)} issue(s)): {fails}")
        return 1
    print("\nALL ARXIV PARITY CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
