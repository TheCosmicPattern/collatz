#!/usr/bin/env python3
"""Automated HTML <-> amsart LaTeX 1:1 parity & arXiv readiness verifier (Session S6)."""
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
    check("Author line Jacob T. Probasco", r"\author{Jacob T. Probasco}" in tex)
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

    # 7. Source SVGs free of tofu-risk Unicode subscript/superscript entities (ERRATA L99)
    bad_entities = ("&#x209A;", "&#x1D63;", "&#x2C7C;", "&#x1D4F;", "&#x1D38;")
    svg_hits = []
    for svg in sorted(SVGDIR.glob("F*.svg")):
        s = svg.read_text(encoding="utf-8")
        found = [e for e in bad_entities if e in s]
        if found:
            svg_hits.append(f"{svg.name}:{found}")
    check("All 8 source SVGs free of tofu-risk Unicode entities", not svg_hits, f"hits={svg_hits}")

    svg = (SVGDIR/"F1_seam_cascade.svg").read_text(encoding="utf8")
    check("F1 matches its generator",
          runpy.run_path(str(SVGDIR/"gen_v22_figs.py"))["make_f1"]() == svg)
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
    paper = ROOT / "manuscript" / "Collatz_Residual.html"
    if paper.is_file():
        figures = re.findall(r'<figure\b[^>]*\bid="fig8"[^>]*>\s*(<svg\b.*?</svg>)',
                             paper.read_text(encoding="utf-8"), re.S)
        check("F8: HTML drawing follows the same start", len(figures) == 1 and check_cycle_figure(figures[0]))

    if fails:
        print(f"\nPARITY FAILED ({len(fails)} issue(s)): {fails}")
        return 1
    print("\nALL S6 ARXIV PARITY CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
