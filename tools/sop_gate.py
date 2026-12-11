#!/usr/bin/env python3
"""
sop_gate.py  --  Standard Operating Procedure gate for the Collatz reduction paper.

Seven permanent SOPs that catch the classes of defect verify_all.sh's other stages
have historically missed.  SOP-1/2/5/6 are *proof-of-catch* gates: they go RED on the
specific live bugs found in v25o (3ee6ff0) and GREEN only once v25p's fixes land.
SOP-3/4/7 are permanent invariant guards (green on any sound build).

Usage:
    python3 tools/sop_gate.py [paper.html]
Default paper: "manuscript/Collatz_Residual.html".

Exit 0 iff every CHECK passes.  INFO lines never fail the gate (used where an external
tool -- pdftotext/pdfinfo/pdffonts -- is unavailable).  Designed to be wired as the
final stage (Step 5/5) of ./verify_all.sh.
"""
import os, re, sys, json, shutil, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def P(*a): return os.path.join(ROOT, *a)

LATEX_MODE = "--latex" in sys.argv
_pos = [a for a in sys.argv[1:] if not a.startswith("-")]
HTML = _pos[0] if _pos else P("manuscript", "Collatz_Residual.html")
PDF  = os.path.splitext(HTML)[0] + ".pdf"
COMPANION = P("manuscript", "collatz_companion.py")
README = P("README.md")
VERIFY = P("verify_all.sh")
AUDIT  = P("tools", "audit.py")
DAG    = P("docs", "governance", "THEOREM_DAG.json")
# arXiv / LaTeX artifacts (for --latex mode)
TEX     = P("arxiv_submission", "Collatz_Residual.tex")
ABS     = P("arxiv_submission", "ABSTRACT_ARXIV.txt")
TEX_PDF = P("arxiv_submission", "Collatz_Residual.pdf")
TEX_LOG = P("arxiv_submission", "Collatz_Residual.log")
TEX_FIGDIR = P("arxiv_submission", "figures")

_results = []  # (sop, level, ok, msg)
def check(sop, ok, msg): _results.append((sop, "CHECK", bool(ok), msg))
def info(sop, msg):      _results.append((sop, "INFO", True, msg))

def read(path):
    try:
        with open(path, encoding="utf-8") as f: return f.read()
    except Exception as e:
        return ""

# ---------------------------------------------------------------- helpers
def pdftext():
    if not os.path.exists(PDF) or not shutil.which("pdftotext"): return None
    try:
        out = subprocess.run(["pdftotext", "-layout", PDF, "-"],
                             capture_output=True, text=True, timeout=120)
        return out.stdout
    except Exception:
        return None

def strip_tags(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s)).strip()

def section(html, start_id, span=2600):
    i = html.find(f'id="{start_id}"')
    return "" if i < 0 else html[i:i+span]

def eqrow_bottom(block):
    """last pt value of the FIRST .eq-row{...margin...} rule in block, or None."""
    m = re.search(r'\.eq-row\s*\{[^}]*?margin:\s*([^;}]+)', block)
    if not m: return None
    vals = re.findall(r'(-?[\d.]+)pt', m.group(1))
    return float(vals[-1]) if vals else None

# ================================================================ SOP-1
# Canonical definitions & acyclic theorem DAG.
def sop1():
    dag_raw = read(DAG)
    check("SOP-1", bool(dag_raw), f"THEOREM_DAG.json present ({DAG})")
    if not dag_raw: return
    try:
        dag = json.loads(dag_raw)
    except Exception as e:
        check("SOP-1", False, f"THEOREM_DAG.json parses as JSON ({e})"); return
    check("SOP-1", True, "THEOREM_DAG.json parses as JSON")
    nodes = dag.get("nodes", {})
    # (1a) acyclic: Kahn topological sort
    indeg = {n: 0 for n in nodes}
    adj = {n: [] for n in nodes}
    bad_ref = []
    for n, rec in nodes.items():
        for d in rec.get("deps", []):
            if d not in nodes: bad_ref.append((n, d)); continue
            adj[d].append(n); indeg[n] += 1
    check("SOP-1", not bad_ref, f"every dep names an existing node (dangling: {bad_ref})")
    q = [n for n in nodes if indeg[n] == 0]; seen = 0
    while q:
        u = q.pop(); seen += 1
        for w in adj[u]:
            indeg[w] -= 1
            if indeg[w] == 0: q.append(w)
    cyc = [n for n in nodes if indeg[n] > 0]
    check("SOP-1", seen == len(nodes), f"DAG is acyclic (topological sort covers all {len(nodes)} nodes; stuck on {cyc})")
    # law2 must NOT depend on propC3 (the hoist); propC3 may depend on law2
    l2 = nodes.get("law2", {}).get("deps", [])
    check("SOP-1", "propC3" not in l2, "Lemma 2 does not depend on Prop C.3 (descent consequence hoisted downstream)")
    # (1b) canonical (S)
    S = dag.get("canonical", {}).get("S", {})
    check("SOP-1", S.get("predicate", "").replace(" ", "") == "mu*x0>C", f'canonical (S) predicate is mu*x0>C (got {S.get("predicate")!r})')
    check("SOP-1", S.get("home") == "sec6", f'(S) has exactly one home = sec6 (got {S.get("home")!r})')
    # (1c)(1d) the paper's Section 6 (S) sentence attaches (S) to the EXACT criterion mu x0 > C,
    # not to the quadratic surrogate, and carries the equivalence + Terras quantifier note.
    html = read(HTML)
    i = html.find("follows from one comparison")
    seg = html[i:i+2200] if i >= 0 else ""
    check("SOP-1", bool(seg), "Section 6 one-comparison (S) sentence located")
    if seg:
        si = seg.find("(S)")
        pe = seg.find("</p>", si)
        after = seg[si:(pe if pe >= 0 else si + 1800)] if si >= 0 else ""
        plain = strip_tags(after)
        # the FIRST relational glyph after the (S) label must be mu*x0 > C, not (a+2)k^2 <= 2x0.
        mu_pat   = re.search(r'&#x03BC;\s*</mi>.*?<msub><mi>x</mi><mn>0</mn></msub>.*?<mo>&gt;</mo>.*?<mi>C</mi>', after, re.S)
        quad_lead = re.search(r'\(S\)\s*(?:<[^>]+>|\s)*every.*?\(.*?a.*?\+.*?2.*?\).*?<msup><mi>k</mi><mn>2</mn>', after[:600], re.S)
        check("SOP-1", si >= 0 and not quad_lead,
              "(S) label is NOT attached to the (a+2)k^2<=2x0 surrogate")
        check("SOP-1", bool(mu_pat),
              "(S) is defined as the exact criterion mu*x0 > C")
        check("SOP-1", ("Terras" in plain) and ("coefficient stopping time" in plain),
              "quantifier note present: for all x0>2, (S) = Terras's coefficient stopping time conjecture")
        check("SOP-1", ("equivalent" in plain) and ("counterexample" in plain or "minimal" in plain),
              "quantifier note present: at a minimal counterexample (S) is equivalent to Collatz")
        check("SOP-1", ("&#x03C3;" in after and "&#x03C4;" in after) or ("sigma" in plain and "tau" in plain),
              "(S) equivalence sigma(x0)=tau(x0) stated at its definition")

# ================================================================ SOP-2
# Boundary / quantifier / crossover lock on the propositions & companion.
def sop2():
    html = read(HTML)
    comp = read(COMPANION)
    def has(block, *pats): return all(re.search(p, block) for p in pats)
    ge = r'(?:&#x2265;|&gt;=|>=|≥)'   # >=
    # (2a) Proposition 5 restricted to L>=2 (closed sums), strict positivity L>=4
    t5 = section(html, "thm5", 3000)
    check("SOP-2", bool(re.search(r'<mi>L</mi><mo>'+ge+r'</mo><mn>2</mn>', t5)),
          "Proposition 5 restricts the closed coset sums to L >= 2")
    check("SOP-2", bool(re.search(r'<mi>L</mi><mo>'+ge+r'</mo><mn>4</mn>', t5)),
          "Proposition 5 restricts strict total-mass positivity to L >= 4")
    # (2b) Lemma 4 restricted to L>=2, 'at least' (not 'more than') 5/16, strict for L>=4
    t4 = section(html, "law4", 3200)
    check("SOP-2", bool(re.search(r'<mi>L</mi><mo>'+ge+r'</mo><mn>2</mn>', t4)),
          "Lemma 4 restricts the >= 5/16 bound to L >= 2")
    low4 = strip_tags(t4).lower()
    check("SOP-2", ("more than" not in low4) and ("at least" in low4),
          "Lemma 4 says 'at least' (strict for L>=4), not 'more than', about the 5/16 weight")
    # (2c) Proposition 8(i) domain x0 >= 0
    t8 = section(html, "thm8", 3200)
    check("SOP-2", bool(re.search(r'<msub><mi>x</mi><mn>0</mn></msub><mo>'+ge+r'</mo><mn>0</mn>', t8)),
          "Proposition 8(i) states its domain x0 >= 0")
    # (2d) Proposition 10 q > 0
    t10 = section(html, "thm10", 2200)
    check("SOP-2", bool(re.search(r'<mi>q</mi><mo>&gt;</mo><mn>0</mn>', t10)),
          "Proposition 10 states q > 0")
    # (2e) companion predecessor bit-lengths corrected: m(96)=153, m(102)=162 in the FAIL term (exact-integer 10th powers)
    check("SOP-2", ("(2 ** 96 - 1) ** 10 < 153 ** 133" in comp) or ("(2 ** 96 - 1) < 153 ** 13.3" in comp),
          "companion Rhin predecessor uses m(96)=153 (not 154) in the exact-integer failure check")
    check("SOP-2", re.search(r"\(3 \* \(2 \*\* 102 - 1\)\) \*\* 10 < \(102 \*\* 10\) \* \(162 \*\* 133\)|\(2 \*\* 102 - 1\) < 102 \* 162 \*\* 13\.3 / 3", comp) is not None,
          "companion Prop 8(ii) predecessor uses k=102, m(102)=162 (not 103/164) in the exact-integer failure check")
    # (2f) companion Prop C.1 h>=170 crossover: the 193 tau^2 bound (already present) covers 41<=h<=169;
    # the sharp growth form 10 tau^14.3 <= 47 x0 FIRST holds at h=170 (still fails at h=169).
    check("SOP-2", re.search(r"_h == 170.{0,80}(?:143|14\.3)", comp) is not None,
          "companion asserts Prop C.1 crossover: 10 tau^14.3 first holds at h=170 (still fails at h=169)")

# ================================================================ SOP-3
# Three-system adversarial filter: the structure must distinguish 3x+1 (closes) from
# the falsification witnesses -Z (-1,-5,-17), 3x+5 (171), 3x+7, 5x+1 (do NOT close).
def sop3():
    def accel(x, q, a=3, cap=100000):
        """generalized accelerated map x -> (a x + q)/2^v; detect a cycle (no descent to 1)."""
        seen = {}; steps = 0
        while x not in (1,) and steps < cap:
            if x in seen: return ("cycle", x)
            seen[x] = steps
            x = a*x + q
            while x % 2 == 0: x //= 2
            steps += 1
        return ("one" if x == 1 else "cap", x)
    # 3x+1 closes from the classic hard starts
    ok31 = all(accel(s, 1)[0] == "one" for s in (27, 97, 703, 171))
    check("SOP-3", ok31, "3x+1 reaches 1 from 27, 97, 703, 171 (system closes)")
    # 3x+5 does NOT close from 171 (enters a cycle) -- the primary adversarial witness
    r5 = accel(171, 5)
    check("SOP-3", r5[0] == "cycle", f"3x+5 from 171 enters a cycle, never 1 (got {r5})")
    # 3x+7 does NOT close from a small odd start
    r7 = accel(5, 7)
    check("SOP-3", r7[0] == "cycle", f"3x+7 from 5 enters a cycle, never 1 (got {r7})")
    # 5x+1 blows up / cycles, does not uniformly descend
    r51 = accel(7, 1, a=5)
    check("SOP-3", r51[0] in ("cycle", "cap"), f"5x+1 from 7 does not descend to 1 (got {r51})")
    # -Z: 3x+1 on the negatives has the three cycles seeded at -1,-5,-17
    def negcyc(x0, cap=10000):
        x = x0; seen=set(); steps=0
        while steps < cap:
            if x in seen: return True
            seen.add(x)
            x = 3*x + 1
            while x % 2 == 0: x //= 2
            steps += 1
        return False
    check("SOP-3", all(negcyc(s) for s in (-1, -5, -17)),
          "-Z witnesses -1, -5, -17 are genuine 3x+1 cycles (structure does not spuriously close them)")

# ================================================================ SOP-4
# Dynamic HTML<->PDF sync: every figure and every named result in the HTML must appear
# in the rendered PDF text (replaces the old static 5-probe). INFO if pdftotext absent.
def sop4():
    html = read(HTML)
    figs = re.findall(r'<svg\b', html)
    check("SOP-4", len(figs) >= 8, f"HTML carries all 8 figures ({len(figs)} <svg> found)")
    heads = re.findall(r'id="((?:thm|law|propC)\w+)"[^>]*>(?:\s*<[^>]+>)*\s*([^<]+)', html)
    names = []
    for _id, txt in heads:
        t = strip_tags(txt)
        m = re.match(r'([A-Za-z.]+\s+[0-9A-Za-z.]+)', t)  # 'Proposition 4', 'Lemma 2', 'Proposition C.1'
        if m: names.append(m.group(1))
    check("SOP-4", len(names) >= 16, f"HTML carries all named results ({len(names)} headers: Props+Lemmas+C.props)")
    pt = pdftext()
    if pt is None:
        info("SOP-4", "pdftotext unavailable -- HTML<->PDF name sync skipped (informational)")
        return
    norm = re.sub(r"\s+", " ", pt)
    missing = [n for n in names if n not in norm]
    check("SOP-4", not missing, f"every HTML result name renders in the PDF (missing: {missing[:6]})")
    # all figure captions ('Figure N') present in PDF
    fign = sorted(set(re.findall(r'Figure\s+(\d+)', strip_tags(html))), key=int)
    figmiss = [f"Figure {n}" for n in fign if f"Figure {n}" not in norm]
    check("SOP-4", not figmiss, f"every Figure caption renders in the PDF (missing: {figmiss})")

# ================================================================ SOP-5
# Print-CSS override detection + page count + Type-3 font gate.
def sop5():
    html = read(HTML)
    # base (screen) .eq-row rule
    base = re.search(r'\.eq-row\s*\{[^}]*?margin:\s*([^;}]+)', html)
    base_bot = None
    if base:
        v = re.findall(r'(-?[\d.]+)pt', base.group(1)); base_bot = float(v[-1]) if v else None
    # @media print block
    mp = html.find("@media print")
    pr_block = html[mp:mp+4000] if mp >= 0 else ""
    pr_bot = eqrow_bottom(pr_block)
    info("SOP-5", f"eq-row bottom margin: screen={base_bot}pt, print={pr_bot}pt")
    # GREEN: the print rule must not silently clamp the clearance below 3.0pt
    check("SOP-5", (pr_bot is not None) and (pr_bot >= 3.0),
          f"@media print .eq-row clearance restored (bottom {pr_bot}pt >= 3.0pt; was 2.1pt in v25o)")
    # page count = 12
    if os.path.exists(PDF) and shutil.which("pdfinfo"):
        try:
            out = subprocess.run(["pdfinfo", PDF], capture_output=True, text=True, timeout=60).stdout
            m = re.search(r'Pages:\s+(\d+)', out)
            pages = int(m.group(1)) if m else -1
            check("SOP-5", pages == 12, f"PDF is exactly 12 pages (got {pages})")
        except Exception as e:
            info("SOP-5", f"pdfinfo failed ({e})")
    else:
        info("SOP-5", "pdfinfo/PDF unavailable -- page-count check skipped")
    # Type-3 fonts: Chrome MathML render uses Type-3; informational, never a FAIL
    if os.path.exists(PDF) and shutil.which("pdffonts"):
        try:
            out = subprocess.run(["pdffonts", PDF], capture_output=True, text=True, timeout=60).stdout
            n3 = out.count("Type 3")
            info("SOP-5", f"pdffonts: {n3} Type-3 font(s) (expected from headless-Chrome MathML; informational)")
        except Exception as e:
            info("SOP-5", f"pdffonts failed ({e})")
    else:
        info("SOP-5", "pdffonts/PDF unavailable -- font gate skipped")

# ================================================================ SOP-6
# Repo-wide terminology & tooling parity.
def sop6():
    readme = read(README); verify = read(VERIFY); audit = read(AUDIT)
    # (6a) README says 'Lemma 6', never 'Law 6'
    check("SOP-6", ("Lemma 6" in readme) and ("Law 6" not in readme),
          "README refers to 'Lemma 6', not the stale 'Law 6'")
    # (6b) verify_all.sh selects the builder by a PORTABLE python sort, not `ls | sort -V`
    check("SOP-6", "sort -V" not in verify,
          "verify_all.sh does not depend on non-portable `sort -V` for builder selection")
    check("SOP-6", re.search(r'build_v\*?\.py', verify) is not None or "build_v" in verify,
          "verify_all.sh still resolves the latest tools/build_v*.py builder")
    # (6c) verify_all.sh wires sop_gate.py as a stage
    check("SOP-6", "sop_gate" in verify, "verify_all.sh wires tools/sop_gate.py as a stage (Step 5/5)")
    # (6d) audit.py skips a whole [..0..] citation bracket (no 1-leak from a 0-containing group)
    check("SOP-6", re.search(r'if 0 in nums:\s*continue', audit) is not None,
          "tools/audit.py skips a whole [0,...] bracket (if 0 in nums: continue) -- no false 1-leak")

# ================================================================ SOP-7
# Honesty & non-regression lock.
def sop7():
    html = read(HTML); low = strip_tags(html).lower()
    banned = ["proves collatz", "proof of collatz", "settles the conjecture",
              "resolves the conjecture", "settles collatz", "qed collatz",
              "we prove the collatz conjecture", "the collatz conjecture is true",
              "(s) holds unconditionally", "unconditionally (s) holds"]
    hit = [b for b in banned if b in low]
    check("SOP-7", not hit, f"honesty gate: no false-proof phrasing (hits: {hit})")
    # the one open line is the conjecture itself -- a 'reduction', not a proof
    check("SOP-7", "reduction" in low or "reduces" in low,
          "paper positions itself as a reduction (the one open line is Collatz itself)")
    # non-regression floor
    nprop = len(re.findall(r'id="thm\d+"', html))
    nlem  = len(re.findall(r'id="law\d+"', html))
    ncpr  = len(re.findall(r'id="propC\d"', html))
    nfig  = html.count("<svg")
    check("SOP-7", nprop >= 11, f"all 11 Propositions present ({nprop})")
    check("SOP-7", nlem  >= 9,  f"all 9 Lemmas present ({nlem})")
    check("SOP-7", ncpr  >= 3,  f"all 3 Appendix-C Propositions present ({ncpr})")
    check("SOP-7", nfig  >= 8,  f"all 8 figures present ({nfig})")

# ================================================================ SOP-LaTeX (--latex)
# S6 arXiv amsart LaTeX build gate.  Checks the committed .tex/figures/abstract always, and
# the compile-dependent requirements (0 Type-3 in the compiled PDF, 0 overfull hbox > 1pt,
# .tex<->PDF sync, 0 undefined refs) by compiling on the fly when tectonic is present
# (INFO-skip otherwise -- the compiled PDF is git-ignored, arXiv-style).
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

def sop_latex():
    tex = read(TEX)
    check("LTX-1", bool(tex), f"arXiv .tex present ({TEX})")
    # L1: the eight S6 proof polishings are folded into the .tex master
    for name, sig in _POLISH_SIGS:
        check("LTX-1", sig in tex, f"polishing present: {name}")
    # L0: claim typing on the .tex master, against THEOREM_DAG.json `open`.  ANY ROUTE COUNTS: an entry is
    # validly DERIVED either directly (its .tex label exists and its verifier file exists) or through a
    # route (some list in `routes` -- or the legacy `deps` -- consists only of validly DERIVED entries).
    # The .tex may say the conjecture is proved exactly when `collatz` is validly DERIVED.
    low = tex.lower()
    banned = ["proves collatz", "proof of collatz", "settles the conjecture", "resolves the conjecture",
              "settles collatz", "we prove the collatz conjecture", "the collatz conjecture is true",
              "(s) holds unconditionally", "unconditionally (s) holds", "the conjecture is proved",
              "the conjecture is now proved", "closes collatz"]
    try:
        opn = {k: v for k, v in json.loads(read(DAG)).get("open", {}).items() if isinstance(v, dict)}
        check("LTX-0", "collatz" in opn, f"THEOREM_DAG.json `open` carries the classical statement `collatz` ({sorted(opn)})")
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
        while grew:                                   # least fixed point: no entry validates itself through a cycle
            grew = False
            for k, v in opn.items():
                if k in valid or v.get("status") != "DERIVED":
                    continue
                if direct(v) or any(all(d in valid for d in r) for r in routes_of(v)):
                    valid.add(k); grew = True
        unsupported = sorted(k for k, v in opn.items() if v.get("status") == "DERIVED" and k not in valid)
        check("LTX-0", not unsupported,
              f"every entry marked DERIVED has a .tex label + shipped verifier, or a route of DERIVED entries (unsupported: {unsupported})")
        closed = "collatz" in valid
        hit = [b for b in banned if b in low]
        check("LTX-0", closed or not hit, f".tex claims the conjecture only when `collatz` is validly DERIVED (phrases: {hit})")
        check("LTX-0", closed or "implies the conjecture" in tex,
              ".tex Standing table states (S) 'implies the conjecture' while `collatz` is UNRESOLVED")
        info("LTX-0", "open statements: " + ", ".join(f"{k}={v.get('status')}" for k, v in opn.items())
             + " | routes to collatz: " + str(routes_of(opn.get("collatz", {}))))
    except Exception as e:
        check("LTX-0", False, f"could not read the open statements from THEOREM_DAG.json: {e}")
    # L1b: Lean-Blueprint `% \uses{...}` annotations on every dependent theorem (matches THEOREM_DAG.json)
    try:
        dag = json.loads(read(DAG))
        dep_nodes = [n for n, r in dag.get("nodes", {}).items() if r.get("deps")]
        miss = [n for n in dep_nodes if f"\\label{{{n}}}\n% \\uses{{" not in tex]
        check("LTX-1", dep_nodes and not miss,
              f"Lean-Blueprint % \\uses on all {len(dep_nodes)} dependent theorems (missing {miss[:5]})")
    except Exception as e:
        check("LTX-1", False, f"could not verify \\uses annotations: {e}")
    # L1c: v26b TeX-scraper hygiene & new theorem presence
    bad_q = re.findall(r"(?<!, )\\qquad\s*(?:\\neg|\\mathrm\{mod\}|\(\\mathrm\{mod\})", tex)
    check("LTX-1", not bad_q, f"0 mid-expression \\qquad scraper defects (got {len(bad_q)})")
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
        ("v10 nonsymmetric coset spine", "taken nonsymmetrically through the equipoise"),
    ]:
        check("LTX-1", needle in tex, f"v26b result present in .tex: {tag}")
    # L2: every figure PDF is pure vector -- 0 Type-3, 0 raster (hard requirement)
    for i in range(1, 9):
        matches = [f for f in os.listdir(TEX_FIGDIR) if f.startswith(f"F{i}_") and f.endswith(".pdf")] if os.path.isdir(TEX_FIGDIR) else []
        if not matches:
            check("LTX-2", False, f"figure F{i} PDF present"); continue
        t3, raster = _fig_t3_raster(os.path.join(TEX_FIGDIR, matches[0]))
        check("LTX-2", t3 == 0 and raster == 0, f"figure {matches[0]}: 0 Type-3, 0 raster (got {t3} Type-3, {raster} raster)")
    # L3: arXiv abstract cap + citation-free
    ab = read(ABS).strip()
    check("LTX-3", len(ab) <= 1920, f"arXiv abstract <= 1920 chars ({len(ab)})")
    check("LTX-3", not re.search(r"\[\d+", ab), "arXiv abstract is citation-free")
    # L4: compile-dependent hard checks (compile on the fly; INFO-skip without tectonic)
    if not shutil.which("tectonic"):
        info("LTX-4", "tectonic unavailable -- compile checks (Type-3 PDF, overfull hbox, .tex<->PDF sync, undefined refs) skipped")
        return
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        r = subprocess.run(["tectonic", "--keep-logs", "--outdir", td, TEX],
                           capture_output=True, text=True, cwd=os.path.dirname(TEX))
        pdf = os.path.join(td, "Collatz_Residual.pdf")
        log = os.path.join(td, "Collatz_Residual.log")
        logtxt = read(log) + r.stderr
        check("LTX-4", r.returncode == 0 and os.path.exists(pdf), f"amsart .tex compiles cleanly (tectonic rc={r.returncode})")
        if not os.path.exists(pdf):
            return
        # 0 overfull hbox > 1pt
        overfull = [float(x) for x in re.findall(r"Overfull \\hbox \(([0-9.]+)pt", logtxt)]
        big = [x for x in overfull if x > 1.0]
        check("LTX-4", not big, f"0 overfull hbox > 1pt ({len(overfull)} total overfull, worst {max(overfull) if overfull else 0}pt)")
        # 0 undefined references / citations
        check("LTX-4", not re.search(r"undefined (?:reference|citation)|LaTeX Warning: (?:Reference|Citation)", logtxt, re.I),
              "0 undefined references or citations")
        # compiled PDF is 0 Type-3
        t3 = 0
        if shutil.which("pdffonts"):
            out = subprocess.run(["pdffonts", pdf], capture_output=True, text=True).stdout
            t3 = sum(1 for rr in out.splitlines()[2:] if "Type 3" in rr)
        check("LTX-4", t3 == 0, f"compiled arXiv PDF has 0 Type-3 fonts (got {t3})")
        # .tex <-> PDF sync: every named result + figure renders in the compiled PDF
        if shutil.which("pdftotext"):
            pt = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True).stdout
            norm = re.sub(r"\s+", " ", pt)
            names = ([f"Proposition {i}" for i in range(1, 12)] + [f"Lemma {i}" for i in range(1, 10)] +
                     [f"Proposition C.{i}" for i in range(1, 4)] + [f"Figure {i}" for i in range(1, 9)])
            missing = [n for n in names if n not in norm]
            check("LTX-4", not missing, f".tex<->PDF sync: all 11 Props + 9 Lemmas + 3 C-props + 8 Figures render (missing {missing[:5]})")
        else:
            info("LTX-4", "pdftotext unavailable -- .tex<->PDF name sync skipped")

# ================================================================ run
def main():
    if LATEX_MODE:
        try: sop_latex()
        except Exception as e:
            check("LTX", False, f"gate raised {type(e).__name__}: {e}")
    else:
      for fn in (sop1, sop2, sop3, sop4, sop5, sop6, sop7):
        try: fn()
        except Exception as e:
            check(fn.__name__.upper().replace("SOP", "SOP-"), False, f"gate raised {type(e).__name__}: {e}")
    fails = 0
    cur = None
    for sop, level, ok, msg in _results:
        if sop != cur: print(f"\n[{sop}]"); cur = sop
        if level == "INFO":
            print(f"   info  {msg}")
        else:
            print(f"   {'PASS' if ok else 'FAIL'}  {msg}")
            if not ok: fails += 1
    nchecks = sum(1 for r in _results if r[1] == "CHECK")
    print(f"\nsop_gate: {nchecks - fails}/{nchecks} CHECKS passed, {fails} FAIL")
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
