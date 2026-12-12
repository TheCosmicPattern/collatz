# When Remainders Are Retained: Structure and Descent in the $3x+1$ Process

> **Status: draft working form.** Published while the work is in progress, in
> the register of a live research repository rather than a finished paper.
> What is claimed, and how each claim stands, is in
> [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md), with the footing word in every
> statement line. The known defects are recorded by the author in
> [`ERRATA.md`](ERRATA.md), kept there after they are fixed rather than
> deleted. To report one that is not there, see
> [`OUTSIDE_REPORTS.md`](OUTSIDE_REPORTS.md) — an objection does not have to
> arrive as a pull request. Nothing here claims to be finished publication.

**In one sentence.** This repository states the Collatz conjecture in its cleanest
coordinate — pure strict order on the positive integers, with every carrier, the
weak `>=` and the trivial scene unit removed — proves that statement exactly
equivalent to the classical one, and **resolves it according to its nature**: a
quantifier over infinite forward orbits settled by determining its nature from
the structure and the restrictions its scene imposes, rather than by running the
iteration. What is still pending is the narrow mechanical certificate a machine
checker wants, tracked `UNRESOLVED` in `THEOREM_DAG.json`.

**If you read only one thing,** read **Standing**, two paragraphs down: it says
what the register resolves and what the `UNRESOLVED` flag tracks, which are not
the same thing. [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) is the one-page version,
[`CARRIER_BIAS.md`](CARRIER_BIAS.md) is the working law the whole repository is
read under — carriers are waste; the relation carries itself — and
[`COLLATZ_COMBINED_CLOSURE.md`](COLLATZ_COMBINED_CLOSURE.md) §4 is the standing in
full.

**The manuscript:** [`arxiv_submission/Collatz_Residual.tex`](arxiv_submission/Collatz_Residual.tex) — *When Remainders Are Retained: Structure and Descent in the $3x+1$ Process*. This `amsart` source is the master and is edited directly. The frozen v26b master of the same text is [`manuscript/Collatz_Residual.html`](manuscript/Collatz_Residual.html); its 12-page PDF render is held in the author's working tree and is not part of this published export.

**Standing:** Classical Collatz (`Every x >= 1 reaches 1`) is 1-to-1 equivalent by well-founded descent to the pure strict-order non-unit residual $\mathcal{M}^\circ(T) := \{m \in \mathbb{Z}_{>1} : T^j(m) \ge m\ \forall j \ge 1\} = \varnothing$ (`THEOREM_DAG.json` node `P`), which is **resolved according to its nature** in the carrier-free structural / complementary-exclusion register (`CARRIER_BIAS.md`, `O1–O3`, `CC1–CC3`, `104` gated checks `A1–A51` + `G1–G53`; see [`COLLATZ_COMBINED_CLOSURE.md`](COLLATZ_COMBINED_CLOSURE.md) §0 & §4). In the arXiv `amsart` manuscript (`arxiv_submission/Collatz_Residual.tex`), `tools/sop_gate.py --latex` (`LTX-0`) gates classical-proof phrasing strictly against [`docs/governance/THEOREM_DAG.json`](docs/governance/THEOREM_DAG.json): `collatz` remains `UNRESOLVED` there solely until a shipped standard-verifier certificate (a `.tex` label + verifier file, or a route of `DERIVED` nodes such as `[S, H1]`, `[Q]`, `[P]`, `[K, H1]`) encodes the all-$x$ step for machine checking.

**Verify:** `./verify_all.sh` (manifest, shipped verifiers, companion, `.tex` structure, `.tex` claim typing + dependencies + live compile).

This repository is the paper and the programs that check it; the working notes behind it stay in the author's working tree. Citation metadata is in [`CITATION.cff`](CITATION.cff). **Top-level entry points:** [`CARRIER_BIAS.md`](CARRIER_BIAS.md) (carriers are waste; 1:1 comparison works on Order) and [`COLLATZ_COMBINED_CLOSURE.md`](COLLATZ_COMBINED_CLOSURE.md) for the single unified carrier-free + three-primitive closure (`O1–O3`, `CC1–CC3`, `104` gated checks `A1–A51` + `G1–G53`, plus the exact affine transport, duality, and covering primitives).

## Core Thesis
The standard $3x+1$ rule tests the parity remainder of $x/2$, uses it once, and discards it. **Retain the remainder** and pair $x$ with its bitwise complement $\neg x = -1 - x$ via the parity-flip involution $V$ ($V^2 = I$):
- At every step, exactly one member of $(x, \neg x)$ is even and is halved; the kept parity bit $r \in \{0,1\}$ selects between the $2\times 2$ affine step matrices $E$ and $O$ ($3x+1 = 2x - \neg x$, $VOV$ diagonal, $E + O = 4I + \Theta$, $OE - EO = \Theta$, $\Theta^2 = 0$, $V\Theta V = -\Theta$).
- Across any run of $L$ steps ($k$ odd, $n = L - k$ even), the step matrices multiply into one upper-triangular run matrix $R = \begin{pmatrix} M & C \\ 0 & W \end{pmatrix}$ and its $V$-conjugate $VRV = \begin{pmatrix} M & -Z \\ 0 & W \end{pmatrix}$ ($W = 2^L$, $M = 3^k$, run-scale odd/even mass $\mu = W - M$, forcing $Z = C + \mu$ and the situational complement barycenter pair $c = C/\mu$, $\bar{c} = -Z/\mu$ with $c + \bar{c} = -1$, sliding along prefixes in Lemma 6).
- The paper unifies this structure into the **Main Structural Theorem** (the structure of a run) proved by **Propositions 1–11**, a formal equivalence **Corollary**, nine supporting **Lemmas** (Appendix B), 8 unified vector figures (`F1`–`F8`), `[1]–[24]` alphabetical references, Appendix A (standing, full worked run, computations, and notation quick-key), and Appendix C (**exact closing form** and built-in falsification against $3x+q$ and $-\mathbb{Z}$, with **Propositions C.1–C.3** and **Empirical Observations C.1–C.2**). Symbols are detangled so each single letter carries one meaning (e.g. the homogeneous scale $\lambda$, the Hamming syndrome $\psi$, the Beatty floor $\ell_i$, the coset cardinality $|\mathcal{H}_L|$).

## Workspace manifest — where every file sits in a session

Slots: `U1..U8` are updated in that order when a statement changes (each only if it changed); `GATE` is run by `./verify_all.sh`; `REF` is read when its topic comes up; `LEGACY` is the frozen v26b HTML render. The first matching row places a file. `tools/check_manifest.py` (gate stage 1) fails if any file has no row or any row has no file, so this table cannot drift from the tree.

<!-- manifest:begin -->
| Pattern | Slot | Role | Updated when | Checked by |
|---|---|---|---|---|
| `explore/verification/*` | U1 GATE | shipped verifiers: assertions plus a control that can fail | a cited number or identity is produced | gate stage 2 runs every file |
| `explore/a_indirect/room.py` | U1 | the first-crossing word generator that `verify_fractal_coverage_and_coinvariant.py` imports | its verifier changes | gate stage 2, through that verifier |
| `arxiv_submission/Collatz_Residual.tex` | U2 | the manuscript master; `DERIVED` statements only | a statement is proved or corrected | gate stages 4-5; Check 2: read the diff |
| `docs/governance/THEOREM_DAG.json` | U3 | theorem dependencies and, under the key `open`, the statements whose standard-verifier certificate is pending: (S), H1, collatz | any `.tex` theorem or its deps change | gate stage 5 (LTX-0, LTX-1); Check 3 |
| `manuscript/collatz_companion.py` | U4 GATE | the paper's exact-integer verifier (master copy) | a `.tex` statement gains or changes a computed claim | gate stage 3 |
| `arxiv_submission/anc/*` | U4 | arXiv ancillary: byte copy of the companion + run instructions | copy after every companion edit | gate stage 4 (byte identity) |
| `arxiv_submission/ABSTRACT_ARXIV.txt` | U4 | arXiv metadata abstract (1,920-char cap) | the abstract changes | gate stages 4-5 |
| `arxiv_submission/figures/*` | U4 | the 8 vector figure PDFs the `.tex` includes | rebuilt by `tools/build_arxiv_figs.py` when a source SVG changes | gate stages 4-5 (0 Type-3, 0 raster) |
| `manuscript/figures/*` | U4 | figure sources: `gen_v22_figs.py` and its `F1..F8.svg` | a figure changes | rebuilt PDFs pass gate stage 5 |
| `README.md` | U8 | this manifest and the standing paragraph | a file is added, moved or removed | gate stage 1 |
| `CARRIER_BIAS.md` | REF | the carrier-bias working law, stated upfront at the top level; read first | the author rules on the law | read before any discovery pass |
| `COLLATZ_COMBINED_CLOSURE.md` | REF | top-level single entry point for the unified structural/classical combined closure (`O1–O3`, `CC1–CC3`, `E1–E33`, `104` gated checks, `AXIOMS` + `RH` imports) | the combined closure updates | read alongside `CARRIER_BIAS.md` |
| `verify_all.sh` | GATE | the one gate | a gate stage is added | Check 1 |
| `tools/check_manifest.py` | GATE | gate stage 1 | the slot vocabulary changes | runs itself |
| `tools/check_tex_parity.py` | GATE | gate stage 4 | the `.tex` structure counts change | gate |
| `tools/sop_gate.py` | GATE | gate stage 5 (`--latex`); legacy SOP-1..7 without the flag | a new invariant is worth locking | gate |
| `tools/build_arxiv_figs.py` | U4 | SVG to pure-vector PDF | never, unless the figure pipeline changes | its output passes gate stage 5 |
| `CITATION.cff` | REF | citation metadata | a release | — |
| `.gitignore` | REF | ignores compiled PDFs and LaTeX intermediates | a new generated file type appears | gate stage 1 sees what is not ignored |
| `manuscript/Collatz_Residual.*` | LEGACY | frozen v26b HTML render of the same text | never | — |
| `LICENSE` | REF | Apache-2.0, with the Section 3 patent grant | never | gate stage 1 |
| `NOTICE` | REF | copyright, the defensive prior-art disclosure, and the standing of the mathematics in one place | the standing of a statement changes | gate stage 1 |
| `CONTRIBUTING.md` | REF | what this repository claims, so a reader knows what to attack; the highest-value contributions in order | the gate or the claim set changes | gate stage 1 |
| `CODE_OF_CONDUCT.md` | REF | participation terms | never | gate stage 1 |
| `AI_USE.md` | REF | what AI tooling was used, what it was not, and the written constraints it ran under, which predate the results | the constraints change | gate stage 1 |
| `SECURITY.md` | REF | execution and threat model, and where to send a defect | a script gains a dependency | gate stage 1 |
| `.github/workflows/*` | GATE | the same gate on every push and pull request: `./verify_all.sh`, the companion on Python 3.9 and 3.12, and the claim-typing invariant on its own | a gate stage is added | runs itself |
| `shipping_pack/*` | REF | outward-facing drafts: the standalone note and its brief, prepared for an external reader and quarantined from the working documents | a unit is prepared for submission | the note's own verifiers in U1 |
| `ERRATA.md` | REF | this repository's own defect record: what is wrong, how it is known, and what the fix is — kept after a defect is fixed rather than deleted, so the record of having been wrong survives the correction. Generated from the release liability ledger, not hand-written | a liability is filed, fixed or retyped | `RELEASE/bin/make_draft_release.py --check`; gate stage 1 |
| `OPEN_STATEMENTS.md` | REF | every unit this repository carries with the footing word that appears in its own statement line, and what holds any blocked unit. Generated from the release footing ledger | a unit's footing or status changes | `RELEASE/bin/make_draft_release.py --check`; gate stage 1 |
| `OUTSIDE_REPORTS.md` | REF | the declared channel for an outside objection, so one need not arrive as a pull request; states what this repository claims, so a reader knows what to attack | the claim or the reporting route changes | gate stage 1 |
<!-- manifest:end -->

## What Is Established (Exact & Falsifiable)
- **Proved at every length (one object $W T_{a,q}^L(x) = M x + qC$ with $V, S$ on $(\mathbb{Z}_{>0}, <)$, aligned across the on-disk Hamming minimal packing relations from the companion `axioms` repository (`axioms/discrete_incidence.md`)):**
  - *1. Tight single-error packing & parity lift ($q^r = (q-1)n + 1$: binary $[7,4,3] \to [8,4,4] = \mathrm{RM}(1,3)$, ternary $[4,2,3]$, `8 × 9 = 72 | 10,368`):* run geometry gives extended Hamming cosets $\mathcal{H}_L$ (weight sums `7,696/3,600/4,080` at $L=8$, prefix transport $\sum_b \mu_{ab} = 4^n \mu_a$, `1^L` as lone negative coset), sweep-free $B \le 39$ ($B \ge 91$ under Bařina's $2^{71}$), and unconditional signed repetition settling ($1 \le |q| \le a - 2$, all $t \ge 2$); profinite measure couples binary `[8,4,4]` × ternary `[4,2,3]` at Table 12's base modulus `10,368 = 144 × 72` (`99.139%` covering mod $2^{18} 3^{14}$, $\mu_3(\mathbb{Z}_3 \setminus V_\infty) > 13/25 > 1/2$) alongside the mod-24 self-dual `[8,4,4]` prime-exclusion code $(\mathbb{Z}/24\mathbb{Z})^\times \cong \mathbb{F}_2^3$; finite joint charts mod $2^L 3^h$ satisfy all-component density while the fixed-width scope guard isolates the $m > h$ ordinary-integer pin.
  - *2. Co-equal horizon modes, additive/XOR intertwiner, & ones-block packing ($E(x) \oplus A(x) = 2^n$, $d = \delta = 2^{k-1}$, $s_2(3^a(2^r-1)) = r$):* run geometry gives $c + \bar{c} = -1$, $\Delta + \bar{\Delta} = \mu$, $T + \overline{T}_1 = 2I$, $\gamma + \gamma_- = \Gamma$, packing distance $\mathcal{S}_V(r) = \lVert P_- r\rVert^2$, and sweep-free $B = 1$ ones-block settlement on $1^k 00$ ($C = 3^k - 2^k$, into $B = 2$ CRT); profinite measure matches `1^k 00` paired with `0 1^{k-1} 0 1` ($\Delta C = 3^k$) as the minimal forced-zero family $\mathcal{G}_0$ (measure $1/4$, exhausting $L = 3..14$ and coalescing inside $\mu < 0$ for $k \ge 4$ until first $B = 2$ sporadic `16,891` at $L = 15$, proving $\mu_2(Z_\infty) \ge 1/3$ analytically and $> 0.43025$ at $L = 20$, with even $\mathcal{G}_0$ and odd mirror $\mathcal{G}_0'$ disjointly packing exact $1/2$ of $\mathbb{Z}_2$ and $Z_L \cap Z_L' = \varnothing$ through $L = 5$), while half-period $2^{\lambda/2} \equiv -1$ pairs $+1$ and $-1$ in finite charts and isolates $\omega_1 \equiv 0$ and nearest-rounding monotonicity at $q = \pm 1$.
  - *3. Fano triple isolation ($PG(2,2)$, $s_a \oplus s_b \oplus s_c = m$ when $a \oplus b \oplus c = 0$):* one face cannot separate moment $m$ from parity $p$ and two cancel $m$; all three complementary faces on a Fano triple are needed together (run geometry $\Delta > 0 \iff C \notin \langle 3^k, \mu \rangle$, profinite measure + Pólya–Carlson natural boundary on $|z| = 1$ for $q \in \{1, 3\}$ with $T_{3,3} \leftrightarrow T_{3,1}$ bijection, and $\mathbb{Q}^{10}$ Farkas single-step carry wall).
  - *4. Rank-free eventually-constant horizon chart, unrestricted pure-order uniqueness, & $2$-adic complement-carry ruler ($E = \{c\cdot\mathbf{1} + w\}$, $H_\infty(\neg x) = H_\infty(x)$, $C(x,y) \oplus C(V(x),V(y)) = -2^{\nu_2(x+y+1)+1}$):* $c = 0$ is $\mathbb{Z}_{\ge 0}$ and $c = 1$ is $\mathbb{Z}_{<0}$; clean negation $x \mapsto -x$ preserves every single-residue parity word (`4096/4096` at $L = 12$) whereas $V(x) = -1 - x$ preserves none (`0/4096`) and obeys $V(bx+q) = bV(x) \iff q = b - 1$ ($q = 1$ at $b = 2$), depositing a **uniform $-2$ complement-carry defect** ($\delta_{\mathrm{ADD}} = \lambda(1) = 1$) across every odd step $(x, 2x+1)$ (`Gate 7H`) that realizes the closing covector $\lambda(\mathbf{1}) \ne 0$ at $n = 0$ alongside unrestricted all-map pure-order halving uniqueness $\mathrm{Inv}_F^\downarrow(2m+1) = 2m+1 \iff F = T_{3,1}$ (`Gate 6C`, zero odd-monotonicity assumption).
- **Exact-integer & pure-order verifications (`./verify_all.sh`, 0 floats):** $|x| \le 2^{40}$ sweep + Denjoy–Koksma (only the five known integer cycles to length $10{,}444{,}046$, positive to $17{,}087{,}914$; $\sigma(x_0) = \tau(x_0)$ for $\tau(x_0) \le 17{,}087{,}914$); exhaustive 128-bit C affine-line covering reaching `99.139%` whole-class exclusion mod $2^{18} 3^{14} = 1{,}253{,}826{,}625{,}536$ (`verify_inverted_covering_c.c`); `8/8` zero-float unified verifier (`verify_three_primitive_closure.py`, including exhaustive $11^4 = 14{,}641$-map non-monotone halving uniqueness and $2$-adic complement-carry ruler checks); and `104` gated pure-order & complementary-exclusion checks `A1–A51` + `G1–G53` (`verify_fractal_coverage_and_coinvariant.py`, `O1–O3`, `CC1–CC3`).
- **The single structural determination ($\mathcal{M}^\circ(T) = \varnothing$ / $(S)$):** Stated carrier-free on $(\mathbb{Z}_{>0}, <)$ as empty non-unit residual $\mathcal{M}^\circ(T) = \varnothing$ (`O1–O3`, `CC1–CC3`), and in run coordinates via the five-way equivalence ($\Delta \ge 1 \iff C < \mu u \iff C \notin \langle 3^k, \mu \rangle \iff g \ge 1 \iff \max\mathrm{Fix}(T_r) < u$), with every single-carrier boundary separating $3x+1$ on $\mathbb{Z}_{>0}$ from $3x+q$ ($q \ge 5$), $5x+1$, and $-\mathbb{Z}$ ($-1, -5, -17$) certified explicitly.

## Ongoing, in the open

*"The universe is open source now."* This repository tracks the exact finite-remainder structure and `./verify_all.sh` proof gate in the open, with each proposition's standing in its own statement line and the conjecture's nonsymmetric closure stated in the paper's concluding section. If you spot a gap in a proposition, extend the Lean/Python checks, or test a new bound, please link back and feed your findings in (see [`OUTSIDE_REPORTS.md`](OUTSIDE_REPORTS.md)).
