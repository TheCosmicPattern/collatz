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
    ("Prop 8 2^j <= 3^{o(j)}",    r"${2}^{j}\le {3}^{o(j)}$"),
    ("Prop 8 Rhin 640-digit CF",  r"$640$-digit continued fraction"),
    ("Lemma 2 B=1 justification", r"$u\equiv -1\pmod{{2}^{k}}$ forces"),
    ("Prop C.1 descent x0>2",     r"this forces descent for every ${x}_{0}>2$."),
    ("Prop C.1 at least 5/16",    r"holds at least $5/16$"),
    ("Prop 4 mu=1 case",          r"while $\mu =1$ ($L=2$, $k=1$, vectors \texttt{10}"),
    ("Prop 7 gcd/Legendre",       r"Reducing $L/k={L}_{0}/{k}_{0}$ to lowest terms"),
    ("Prop C.3 P-elimination",    r"${x}_{0}<{S}_{w}({3}^{k}/\mu +1)$"),
]


def without_tex_comments(tex):
    """Remove percent comments in ordinary manuscript text, preserving escaped symbols."""
    return re.sub(r"\\[^\n]|%[^\n]*", lambda m: "" if m[0].startswith("%") else m[0], tex)


def rendered_headings(text):
    """Numbered theorem headings and figure captions in this paper's layout."""
    headings = set()
    for line in text.splitlines():
        match = re.match(r"(Proposition (?:C\.)?\d+|Lemma \d+)[ \t]+\(|(Figure \d+)\.[ \t]+", line.lstrip())
        if match:
            headings.add(match[1] or match[2])
    return headings


def dependency_errors(tex, nodes):
    """Check the manuscript's declaration syntax and the declared graph."""
    if not nodes or not any(row.get("deps") for row in nodes.values()):
        return ["missing theorem dependencies"]
    errors = []
    graph = {}
    declarations = {}
    active = without_tex_comments(tex)
    for match in re.finditer(r"(?m)^[ \t]*%[ \t]*\\uses\b(.*)$", tex):
        previous = without_tex_comments(tex[:match.start()].rstrip().split("\n")[-1])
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
        if active.count("\\label{" + name + "}") != 1:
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


def registered_routes(open_entries):
    """Return the alternatives for each named claim, retaining all prerequisites in each."""
    routes = {}
    for name, entry in open_entries.items():
        if not isinstance(entry, dict):
            if name.startswith("_"):
                continue
            raise ValueError(f"{name}: expected an open claim record")
        alternatives = entry.get("routes", [])
        if not isinstance(alternatives, list):
            raise ValueError(f"{name}: routes must be a list of prerequisite lists")
        if not alternatives and entry.get("deps"):
            alternatives = [entry["deps"]]
        for route in alternatives:
            if not isinstance(route, list) or any(not isinstance(dep, str) or not dep for dep in route):
                raise ValueError(f"{name}: expected a list of claim names for each route")
        routes[name] = [route for route in alternatives if route]
    for name, alternatives in routes.items():
        for route in alternatives:
            missing = set(route).difference(routes)
            if missing:
                raise ValueError(f"{name}: unknown open-route prerequisites {sorted(missing)}")
    return routes


def supported_open_claims(entries, routes, tex, *, emitted_labels=None):
    """Check the registry's evidence for DERIVED labels, including alternative routes."""
    if "collatz" not in routes:
        raise ValueError("missing collatz entry in open-claim registry")
    valid = set()
    derived = set()
    labels = set(re.findall(r"\\label\{([^{}]+)\}", without_tex_comments(tex)))
    if emitted_labels is not None:
        labels.intersection_update(emitted_labels)
    for name in routes:
        entry = entries[name]
        if entry.get("status") == "UNRESOLVED":
            continue
        if entry.get("status") != "DERIVED":
            raise ValueError(f"{name}: expected UNRESOLVED or DERIVED")
        derived.add(name)
        label, verifier = entry.get("label"), entry.get("verifier")
        if not isinstance(verifier, str) or not isinstance(label, str) or label not in labels:
            continue
        path = os.path.realpath(P(verifier))
        if os.path.commonpath([os.path.realpath(ROOT), path]) == os.path.realpath(ROOT) and os.path.isfile(path):
            valid.add(name)
    while True:
        new = {name for name in derived - valid
               if any(valid.issuperset(route) for route in routes[name])}
        if not new:
            break
        valid.update(new)
    if derived != valid:
        raise ValueError(f"unsupported DERIVED entries: {sorted(derived - valid)}")
    return valid


def sop_latex():
    source = read(TEX)
    tex = without_tex_comments(source)
    check("LTX-1", bool(tex), f"arXiv .tex present ({TEX})")
    # At length two the affected coset is empty. A reference to
    # the length elsewhere cannot witness its zero contribution.
    prop = tex.partition(r"\label{thm5}")[2].partition(r"\end{proof}")[0]
    check("LTX-1", all(t in prop for t in
          (r"$L=2$", "Deletion empties one", r"$3,1,1$", r"nW-\sum M", r"3^k>W+E")),
          "Prop 5 removes a word from the count and the multiplier sum")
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
        raw_open = json.loads(read(DAG))["open"]
        routes = registered_routes(raw_open)
        opn = {key: raw_open[key] for key in routes}
        valid = supported_open_claims(opn, routes, tex)
        check("LTX-0", True, f"open registry: {len(opn)} named entries, {len(valid)} supported DERIVED labels")
        closed = "collatz" in valid
        hit = [b for b in banned if b in low]
        check("LTX-0", closed or not hit, f".tex claims the conjecture only when `collatz` is validly DERIVED (phrases: {hit})")
        check("LTX-0", closed or "implies the conjecture" in tex,
              ".tex Standing table states (S) 'implies the conjecture' while `collatz` is UNRESOLVED")
        info("LTX-0", "open statements: " + ", ".join(f"{k}={v.get('status')}" for k, v in opn.items())
             + " | routes to collatz: " + str(routes.get("collatz", [])))
    except Exception as e:
        check("LTX-0", False, f"could not read the open statements from THEOREM_DAG.json: {e}")

    # LTX-1b: Lean-Blueprint `% \uses{...}` annotations on every dependent theorem
    try:
        dag = json.loads(read(DAG))
        nodes = dag["nodes"]
        errors = dependency_errors(source, nodes)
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
    inspection = subprocess.run([sys.executable, "-B", P("tools", "build_arxiv_figs.py"), "--check"])
    check("LTX-2", inspection.returncode == 0, "Eight named figures inspected for Type 3 fonts and raster images")

    # LTX-3: arXiv abstract cap + citation-free
    ab = read(ABS).strip()
    check("LTX-3", len(ab) <= 1920, f"arXiv abstract <= 1920 chars ({len(ab)})")
    check("LTX-3", not re.search(r"\[\d+", ab), "arXiv abstract is citation-free")

    # LTX-4: live tectonic compiles of Collatz_Residual.tex and D2_Carrier_Bias_Order_Note.tex
    if not shutil.which("tectonic"):
        info("LTX-4", "tectonic unavailable -- compile checks skipped")
        return
    with tempfile.TemporaryDirectory() as td:
        r = subprocess.run(["tectonic", "--keep-logs", "--keep-intermediates", "--outdir", td, TEX],
                           capture_output=True, text=True, cwd=os.path.dirname(TEX))
        pdf = os.path.join(td, "Collatz_Residual.pdf")
        log = os.path.join(td, "Collatz_Residual.log")
        logtxt = read(log) + r.stderr
        check("LTX-4", r.returncode == 0 and os.path.exists(pdf), f"amsart .tex compiles cleanly (tectonic rc={r.returncode})")
        if os.path.exists(pdf):
            aux = read(os.path.join(td, "Collatz_Residual.aux"))
            emitted = set(re.findall(r"(?m)^\\newlabel\{([^{}]+)\}", aux))
            dag = json.loads(read(DAG))
            expected = set(dag["nodes"]) | {f"eq:{i}" for i in range(1, 9)}
            missing_labels = sorted(expected - emitted)
            check("LTX-4", not missing_labels, f"Registered statements and equations have compiled labels: missing {missing_labels}")
            supported_open_claims(dag["open"], registered_routes(dag["open"]), source, emitted_labels=emitted)
            overfull = [float(x) for x in re.findall(r"Overfull \\[hv]box \(([0-9.]+)pt", logtxt)]
            big = [x for x in overfull if x > 1.0]
            check("LTX-4", not big, f"Horizontal and vertical overflow limit 1pt (worst {max(overfull,default=0)}pt)")
            check("LTX-4", not re.search(r"undefined (?:reference|citation)|LaTeX Warning: (?:Reference|Citation)", logtxt, re.I),
                  "0 undefined references or citations")
            fonts = subprocess.run(["pdffonts", pdf], capture_output=True, text=True)
            rows = fonts.stdout.splitlines()
            check("LTX-4", fonts.returncode == 0 and len(rows) >= 2
                  and rows[0].startswith("name ") and all("Type 3" not in row for row in rows[2:]),
                  "Font inventory of compiled paper succeeds and contains no Type 3 font")
            if shutil.which("pdftotext"):
                pt = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True, check=True)
                # TeX can turn two hyphens into one en dash. A correct
                # source command then fails when pasted from the paper.
                flags = re.findall(r"\\texttt\{(--[a-z][a-z0-9-]*(?: [0-9]+)*)\}",
                                   tex.replace("-{}-", "--"))
                # The two striped examples both start with --sweep 39.
                # Neither can stand in for the unstriped invocation.
                printed = re.findall(r"(?<!\S)--[a-z][a-z0-9-]*(?: [0-9]+)*(?=[.,;:)\s]|$)",
                                     " ".join(pt.stdout.split()))
                missing_flags = [flag for flag in set(flags)
                                 if printed.count(flag) < flags.count(flag)]
                check("LTX-4", "--family 5 32" in flags and not missing_flags,
                      f"Copyable companion flags in print (missing {sorted(missing_flags)})")
                headings = rendered_headings(pt.stdout)
                names = ([f"Proposition {i}" for i in range(1, 12)] + [f"Lemma {i}" for i in range(1, 10)] +
                         [f"Proposition C.{i}" for i in range(1, 4)] + [f"Figure {i}" for i in range(1, 9)])
                missing = [name for name in names if name not in headings]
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
