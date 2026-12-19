#!/usr/bin/env python3
"""
sop_gate.py  --  LaTeX, claim-typing, dependency-DAG, and live-compile gate.

Enforces LTX-0..LTX-4 against arxiv_submission/Collatz_Residual.tex,
shipping_pack/D2_Carrier_Bias_Order_Note.tex, arxiv_submission/figures/F1..F8.pdf,
arxiv_submission/ABSTRACT_ARXIV.txt, and docs/governance/THEOREM_DAG.json.

Usage:
    python3 -B tools/sop_gate.py [--latex]

Exit 0 iff every CHECK passes. INFO lines never fail the gate (used when tectonic
or pdftotext is unavailable). Wired as Stage 5/5 of ./verify_all.sh.
"""
import graphlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def P(*a):
    return os.path.join(ROOT, *a)


DAG = P("docs", "governance", "THEOREM_DAG.json")
TEX = P("arxiv_submission", "Collatz_Residual.tex")
D2_TEX = P("shipping_pack", "D2_Carrier_Bias_Order_Note.tex")
ABS = P("arxiv_submission", "ABSTRACT_ARXIV.txt")
TEX_FIGDIR = P("arxiv_submission", "figures")

_results = []  # (sop, level, ok, msg)


def check(sop, ok, msg):
    _results.append((sop, "CHECK", bool(ok), msg))


def info(sop, msg):
    _results.append((sop, "INFO", True, msg))


def read(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except Exception:
        return ""


_POLISH_SIGS = [
    ("Lemma 4 L>=2 intro",        r"So for every $L\ge 2$"),
    ("Prop 5 L=2 immediate",      r"and $L=2$ is immediate."),
    ("Prop 8 2^j <= 3^{o(j)}",    r"${2}^{j}\le {3}^{o(j)}$"),
    ("Prop 8 Rhin 640-digit CF",  r"$640$-digit continued fraction"),
    ("Lemma 2 B=1 justification", r"$u\equiv -1\pmod{{2}^{k}}$ forces"),
    ("Prop C.1 descent x0>2",     r"this forces descent for every ${x}_{0}>2$."),
    ("Prop C.1 at least 5/16",    r"holds at least $5/16$"),
    ("Prop 4 mu=1 case",          r"while $\mu =1$ ($L=2$, $k=1$, vectors \texttt{10}"),
    ("Prop 7 gcd/Legendre",       r"Reducing $L/k={L}_{0}/{k}_{0}$ to lowest terms"),
    ("Prop C.3 P-elimination",    r"${x}_{0}<{S}_{w}({3}^{k}/\mu +1)$"),
]


def _fig_t3_raster(pdf):
    t3 = 0
    if shutil.which("pdffonts"):
        out = subprocess.run(["pdffonts", pdf], capture_output=True, text=True).stdout
        t3 = sum(1 for r in out.splitlines()[2:] if "Type 3" in r)
    try:
        raster = len(re.findall(rb"/Subtype\s*/Image", open(pdf, "rb").read()))
    except Exception:
        raster = -1
    return t3, raster


def dependency_errors(tex, nodes):
    """Check the manuscript's declaration syntax and the declared graph."""
    if not nodes or not any(row.get("deps") for row in nodes.values()):
        return ["missing theorem dependencies"]
    errors = []
    graph = {}
    declarations = {}
    for match in re.finditer(r"(?m)^[ \t]*%[ \t]*\\uses\b(.*)$", tex):
        previous = tex[:match.start()].rstrip().split("\n")[-1].split("%", 1)[0]
        label = re.search(r"\\label\{([^{}]+)\}\s*$", previous)
        entry = re.fullmatch(r"\{([^{}]+)\}\s*", match.group(1))
        if not label or label[1] not in nodes or not entry:
            errors.append(f"unattached or malformed declaration: {match[0]}")
            continue
        name = label[1]
        if name in declarations:
            errors.append(f"{name}: multiple declarations")
        declarations[name] = [v.strip() for v in entry[1].split(",")]
    for name, node in nodes.items():
        if tex.count("\\label{" + name + "}") != 1:
            errors.append(f"{name}: expected one label")
        expected = node["deps"]
        actual = declarations.get(name, [])
        if len(set(expected)) != len(expected) or len(set(actual)) != len(actual):
            errors.append(f"{name}: repeated dependency")
        if set(actual) != set(expected):
            errors.append(f"{name}: manuscript {actual}, graph {expected}")
        unknown = set(expected).difference(nodes)
        if unknown:
            errors.append(f"{name}: unknown dependencies {sorted(unknown)}")
        graph[name] = expected
    try:
        graphlib.TopologicalSorter(graph).prepare()
    except graphlib.CycleError as exc:
        errors.append(f"dependency cycle: {exc.args[1]}")
    # The last inference of C.3 identifies x_i, u_b and v_a at simultaneous
    # zero carry. PR #4 repaired the same omission on both sides of the check.
    if "law9" not in graph.get("propC3", ()):
        errors.append("propC3: zero-carry argument requires law9")
    return errors


def sop_latex():
    tex = read(TEX)
    check("LTX-1", bool(tex), f"arXiv .tex present ({TEX})")
    for name, sig in _POLISH_SIGS:
        check("LTX-1", sig in tex, f"polishing present: {name}")

    # LTX-0: claim typing on the .tex master against THEOREM_DAG.json `open`.
    low = tex.lower()
    banned = [
        "proves collatz", "proof of collatz", "settles the conjecture", "resolves the conjecture",
        "settles collatz", "we prove the collatz conjecture", "the collatz conjecture is true",
        "(s) holds unconditionally", "unconditionally (s) holds", "the conjecture is proved",
        "the conjecture is now proved", "closes collatz",
    ]
    try:
        opn = {k: v for k, v in json.loads(read(DAG)).get("open", {}).items() if isinstance(v, dict)}
        check("LTX-0", "collatz" in opn, f"THEOREM_DAG.json `open` carries `collatz` ({sorted(opn)})")
        bad_status = [k for k, v in opn.items() if v.get("status") not in ("UNRESOLVED", "DERIVED")]
        check("LTX-0", not bad_status, f"every open entry is typed UNRESOLVED or DERIVED (bad: {bad_status})")

        def routes_of(v):
            return [r for r in (v.get("routes") or ([v["deps"]] if v.get("deps") else [])) if r]

        dangling = sorted({d for v in opn.values() for r in routes_of(v) for d in r if d not in opn})
        check("LTX-0", not dangling, f"every route names existing open entries (dangling: {dangling})")

        def direct(v):
            lab, ver = v.get("label"), v.get("verifier")
            return bool(lab) and f"\\label{{{lab}}}" in tex and bool(ver) and os.path.exists(P(*str(ver).split("/")))

        valid, grew = set(), True
        while grew:
            grew = False
            for k, v in opn.items():
                if k in valid or v.get("status") != "DERIVED":
                    continue
                if direct(v) or any(all(d in valid for d in r) for r in routes_of(v)):
                    valid.add(k)
                    grew = True
        unsupported = sorted(k for k, v in opn.items() if v.get("status") == "DERIVED" and k not in valid)
        check("LTX-0", not unsupported,
              f"every DERIVED entry has a .tex label + shipped verifier or DERIVED route (unsupported: {unsupported})")
        closed = "collatz" in valid
        hit = [b for b in banned if b in low]
        check("LTX-0", closed or not hit, f".tex claims the conjecture only when `collatz` is validly DERIVED (phrases: {hit})")
        check("LTX-0", closed or "implies the conjecture" in tex,
              ".tex Standing table states (S) 'implies the conjecture' while `collatz` is UNRESOLVED")
        info("LTX-0", "open statements: " + ", ".join(f"{k}={v.get('status')}" for k, v in opn.items())
             + " | routes to collatz: " + str(routes_of(opn.get("collatz", {}))))
    except Exception as e:
        check("LTX-0", False, f"could not read the open statements from THEOREM_DAG.json: {e}")

    # LTX-1b: Lean-Blueprint `% \uses{...}` annotations on every dependent theorem
    try:
        dag = json.loads(read(DAG))
        nodes = dag["nodes"]
        errors = dependency_errors(tex, nodes)
        check("LTX-1", not errors,
              f"Manuscript dependencies and acyclicity across {len(nodes)} nodes: {errors or 'OK'}")
    except Exception as e:
        check("LTX-1", False, f"could not verify \\uses annotations: {e}")

    # LTX-1c: TeX hygiene & theorem presence
    bad_q = re.findall(r"(?<!, )\\qquad\s*(?:\\neg|\\mathrm\{mod\}|\(\\mathrm\{mod\})", tex)
    check("LTX-1", not bad_q, f"0 mid-expression \\qquad defects (got {len(bad_q)})")
    check("LTX-1", not re.search(r"(?<!\\mathrm\{)RM\(", tex), "0 italic RM( (uses \\mathrm{RM})")
    check("LTX-1", not re.search(r"\\langle[^$]*\$,\s*\$[^$]*\\rangle", tex),
          "0 split-comma \\langle ...$, $...\\rangle semigroup generators")
    for tag, needle in [
        ("sweep-free B<=13", r"B\le 13"),
        ("Rhin k>=165,412", "165,412"),
        ("exact u<=31,623", "31,623"),
        ("Barina B<=90", r"B\le 90"),
        ("cyclic matrix A_r=2P-D_r", r"{A}_{r}=2P-{D}_{r}"),
        ("both-face box ceil(Z/M)", r"\lceil Z/M\rceil"),
        ("Walsh-Fourier C-hat(w)", r"\widehat{C}(w)"),
        ("coset offset residual |H_L|/2", r"|{\mathcal{H}}_{L}|/2"),
        ("horizon lock u=R_r+H_r-2(R_r^H_r)", r"u={R}_{r}+{H}_{r}-2({R}_{r}\wedge {H}_{r})"),
        ("nonsymmetric coset spine", "taken nonsymmetrically through the equipoise"),
    ]:
        check("LTX-1", needle in tex, f"result present in .tex: {tag}")

    # LTX-2: every figure PDF is pure vector (0 Type-3, 0 raster)
    for i in range(1, 9):
        matches = [f for f in os.listdir(TEX_FIGDIR) if f.startswith(f"F{i}_") and f.endswith(".pdf")] if os.path.isdir(TEX_FIGDIR) else []
        if not matches:
            check("LTX-2", False, f"figure F{i} PDF present")
            continue
        t3, raster = _fig_t3_raster(os.path.join(TEX_FIGDIR, matches[0]))
        check("LTX-2", t3 == 0 and raster == 0, f"figure {matches[0]}: 0 Type-3, 0 raster (got {t3} Type-3, {raster} raster)")

    # LTX-3: arXiv abstract cap + citation-free
    ab = read(ABS).strip()
    check("LTX-3", len(ab) <= 1920, f"arXiv abstract <= 1920 chars ({len(ab)})")
    check("LTX-3", not re.search(r"\[\d+", ab), "arXiv abstract is citation-free")

    # LTX-4: live tectonic compiles of Collatz_Residual.tex and D2_Carrier_Bias_Order_Note.tex
    if not shutil.which("tectonic"):
        info("LTX-4", "tectonic unavailable -- compile checks skipped")
        return
    with tempfile.TemporaryDirectory() as td:
        r = subprocess.run(["tectonic", "--keep-logs", "--outdir", td, TEX],
                           capture_output=True, text=True, cwd=os.path.dirname(TEX))
        pdf = os.path.join(td, "Collatz_Residual.pdf")
        log = os.path.join(td, "Collatz_Residual.log")
        logtxt = read(log) + r.stderr
        check("LTX-4", r.returncode == 0 and os.path.exists(pdf), f"amsart .tex compiles cleanly (tectonic rc={r.returncode})")
        if os.path.exists(pdf):
            overfull = [float(x) for x in re.findall(r"Overfull \\[hv]box \(([0-9.]+)pt", logtxt)]
            big = [x for x in overfull if x > 1.0]
            check("LTX-4", not big, f"Horizontal and vertical overflow limit 1pt (worst {max(overfull,default=0)}pt)")
            check("LTX-4", not re.search(r"undefined (?:reference|citation)|LaTeX Warning: (?:Reference|Citation)", logtxt, re.I),
                  "0 undefined references or citations")
            t3 = 0
            if shutil.which("pdffonts"):
                out = subprocess.run(["pdffonts", pdf], capture_output=True, text=True).stdout
                t3 = sum(1 for rr in out.splitlines()[2:] if "Type 3" in rr)
            check("LTX-4", t3 == 0, f"compiled arXiv PDF has 0 Type-3 fonts (got {t3})")
            if shutil.which("pdftotext"):
                pt = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True).stdout
                norm = re.sub(r"\s+", " ", pt)
                names = ([f"Proposition {i}" for i in range(1, 12)] + [f"Lemma {i}" for i in range(1, 10)] +
                         [f"Proposition C.{i}" for i in range(1, 4)] + [f"Figure {i}" for i in range(1, 9)])
                missing = [n for n in names if n not in norm]
                check("LTX-4", not missing, f".tex<->PDF sync: all 11 Props + 9 Lemmas + 3 C-props + 8 Figures render (missing {missing[:5]})")
            else:
                info("LTX-4", "pdftotext unavailable -- .tex<->PDF name sync skipped")

        if os.path.exists(D2_TEX):
            r_d2 = subprocess.run(["tectonic", "--keep-logs", "--outdir", td, D2_TEX], capture_output=True, text=True)
            d2_pdf = os.path.join(td, "D2_Carrier_Bias_Order_Note.pdf")
            d2_log = read(os.path.join(td, "D2_Carrier_Bias_Order_Note.log")) + r_d2.stdout + r_d2.stderr
            check("LTX-4", r_d2.returncode == 0 and os.path.exists(d2_pdf) and not re.search(r"undefined (?:reference|citation)", d2_log, re.I),
                  "shipping_pack/D2_Carrier_Bias_Order_Note.tex compiles cleanly via tectonic (0 undefined refs)")
            if os.path.exists(d2_pdf):
                d2_overfull = [float(x) for x in re.findall(r"Overfull \\[hv]box \(([0-9.]+)pt", d2_log)]
                d2_big = [x for x in d2_overfull if x > 1.0]
                check("LTX-4", not d2_big,
                      f"D2 horizontal and vertical overflow limit 1pt (worst {max(d2_overfull,default=0)}pt)")


def main():
    try:
        sop_latex()
    except Exception as e:
        check("LTX", False, f"gate raised {type(e).__name__}: {e}")
    fails = 0
    cur = None
    for sop, level, ok, msg in _results:
        if sop != cur:
            print(f"\n[{sop}]")
            cur = sop
        if level == "INFO":
            print(f"   info  {msg}")
        else:
            print(f"   {'PASS' if ok else 'FAIL'}  {msg}")
            if not ok:
                fails += 1
    nchecks = sum(1 for r in _results if r[1] == "CHECK")
    print(f"\nsop_gate: {nchecks - fails}/{nchecks} CHECKS passed, {fails} FAIL")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
