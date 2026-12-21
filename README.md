# Collatz — Exact Trajectory Reconstruction, All-Base Uniqueness & Descent

**Pure strict order alone uniquely selects the Collatz map $T_b$ among all integer maps with $F(bk)=k$, four independent structural locks isolate base `2` from every $b \ge 3$, and a uniform `-2` 2-adic carry defect breaks the false mirror between `3x+1` and `3x-1`.** This repository combines an arXiv-formatted `amsart` manuscript, `22` zero-float Python/C verifiers, Lean 4 formalizations, and an exhaustive 128-bit C covering reaching **99.139%** of residue classes mod `2¹⁸·3¹⁴` — while keeping universal termination explicitly separated as **`UNRESOLVED`** in [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) and [`docs/governance/THEOREM_DAG.json`](docs/governance/THEOREM_DAG.json).

[![Verify](https://github.com/TheCosmicPattern/collatz/actions/workflows/verify.yml/badge.svg)](https://github.com/TheCosmicPattern/collatz/actions/workflows/verify.yml)
[![Compiled PDFs & Theorem DAG](https://img.shields.io/badge/PDFs_%26_Theorem_DAG-live-1d4ed8)](https://thecosmicpattern.github.io/collatz/)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-green.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/Python-stdlib_only_+_C-0f766e)](verify_all.sh)

**Read the compiled PDFs & live Theorem DAG (no LaTeX install needed):** **[https://thecosmicpattern.github.io/collatz/](https://thecosmicpattern.github.io/collatz/)**

## Headline Findings

Every theorem below is paired with an exact zero-float verifier and failing twin (`./verify_all.sh`); universal convergence ($\forall x \ge 1, \exists t, T^t(x) = 1$) remains explicitly open.

| Finding | Bottom-Line Result | Verification | Source |
|---|---|---|---|
| **All-Map Pure-Order Uniqueness** | Downward inversion counts $\mathrm{Inv}_F^\downarrow(x) = x$ ($b \nmid x$) uniquely determine $T_b$ among **all** maps $F(bk) = k$ on $\mathbb{Z}_{>0}$ with **zero affine or monotonicity assumptions**. | Lean 4 + exhaustive across **`14,641`** maps ($b=2$) & **`4,096`** ($b=3$) | [`CARRIER_BIAS.md`](CARRIER_BIAS.md) · [`shipping_pack/D2_Carrier_Bias_Order_Note.tex`](shipping_pack/D2_Carrier_Bias_Order_Note.tex) |
| **Four-Way Base-2 Exclusivity** | Four structural conditions — unit shift torque $b(b-1)/2 = 1$, $b^3(b+1)$ seam-zero collapse ($T_3$ cycles at `7`, $T_4$ at `23`), singleton negative fixed point $\{-1\}$, and linear balance $T_b + \overline{T}_b = \frac{b+2}{b}I$ — hold **exclusively at $b = 2$**. | Exact proof + multi-base failing twins | [`COLLATZ_COMBINED_CLOSURE.md`](COLLATZ_COMBINED_CLOSURE.md) |
| **Uniform `-2` Carry Defect** | Ordinary negation preserves **`4096/4096`** length-12 parity words while two's-complement $V(x) = -1-x$ preserves **`0/4096`** and deposits a uniform **`-2` 2-adic carry defect** across every odd step, breaking the `3x+1`/`3x-1` mirror at $n = 0$. | Exact rational + Lean 4 | [`shipping_pack/D2_CARRIER_BIAS_PROOF_NOTE.md`](shipping_pack/D2_CARRIER_BIAS_PROOF_NOTE.md) |
| **99.139% Exhaustive 128-Bit Covering** | Exhaustive 128-bit C sieve certifies **99.139%** whole-class descent mod **`2¹⁸·3¹⁴ = 1,253,826,625,536`**, alongside analytic forced-zero density $\mu_2(Z_\infty) \ge 1/3$ ($> 0.43025$ at $L = 20$) and linear carry-based failure ceiling $n \ge 2k/3$. | Standalone C11 + exact Python | [`explore/verification/`](explore/verification/) · [`COLLATZ_COMBINED_CLOSURE.md`](COLLATZ_COMBINED_CLOSURE.md#a-finite-ordinary-integer-trajectory-count-from-the-complete-prefix-scene) |
| **Cone-Free Collapse Equivalences** | Well-founded induction alone equates classical termination 1-to-1 with odd/even pair collapse ($\forall y \ge 1, \exists s,t, T^s(6y+1) = T^t(y)$) and the one-sided oriented boundary $b_{6k+4} \le 0$ (which reverses on `3x-1` at $b_7 = b_{25} = -1$). | Exact proof + `48/48` SOP/LaTeX gate | [`arxiv_submission/Collatz_Residual.tex`](arxiv_submission/Collatz_Residual.tex) · [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) |

**Worked compatibility check — can the transfers `5, −3, 1` occur together?** The first stretch occurs at `10`. The last stretch occurs at `−6`. Their shared transfer `−3` belongs to different integers: at `10` the actual sequence is `5, −3, 4`. The [proof in §1](arxiv_submission/Collatz_Residual.tex) shows exactly how much overlap suffices for a list of any length. For arbitrary positive odd offsets, [every finite collection of contractive primitive cyclic words can coexist](COLLATZ_COMBINED_CLOSURE.md#how-many-prescribed-cycles-can-coexist-at-one-positive-odd-offset) at an explicitly determined common offset; ordinary Collatz fixes that offset to `1`, making its divisibility obligation distinct. Run [the worked example](examples/worked_run_7.py) for the transfers and descent witness:

```bash
git clone https://github.com/TheCosmicPattern/collatz.git && cd collatz
python3 -B -I examples/worked_run_7.py   # four worked examples, Python standard library only
./verify_all.sh                          # full 5-stage gate: manifest, 22 verifiers, companion, LaTeX
```

<p align="center">
  <img src="manuscript/figures/F1_seam_cascade.svg" alt="All twelve steps from seven through the return to two. Steps four and seven fall thirteen and five units. The same residues also allow a rise of three from negative six. Each signed change is distributed over eight boundary positions." width="100%">
</p>

**How to read the crossing counts.** At 7 the bitwise complement is −8. Half the even value is $h=-4$. Thus 7 rises by 4 and its complement changes by −4. The complement of the arrival is −12. Starting a separate orbit from −8 would give −4. In every row an odd transfer changes parity, whether positive or negative. Ordinary negation preserves parity. Bitwise NOT reverses it.

Compare the columns through step 7. Offset 0 records four crossings in each direction. Its zero balance differs from a fixed state with no crossings at all. Offset 7 records a net −1. Since 7 was the starting value, this certifies the drop below 7. The test works at **every positive integer width**, with the offset taken from the actual start. The proof also shows how all the columns change together under subdivision.

**Which step carries when the crossings cancel?** Read the last two rows as $1+1=2$ and $2+(-1)=1$. Add the least nonnegative residues at width $m$. At $m=2$ the fall carries and the rise does not. At every larger width the fall has no carry and the rise adds $2+(m-1)$. The total stays one. At either fixed state the total is zero. Across a finite collection, even with the steps shuffled, the [crossings and carries together](https://github.com/TheCosmicPattern/dossiers/blob/a2bc1a1f5025e630806fe75a5711e43990694b1c/RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#recovering-the-signed-starts-with-every-step-out-of-order) recover the multiplicity of each moving start. The proof uses varying widths and multipliers. The eight columns here show one width.

**Which continuation is excluded, and why?** From 10 the next transfer after 5 will be −3. It will not be −8, though −8 follows the same transfer from −11. No integer with transfer 5 can continue with −7. At 0 and −1 an arbitrarily long list of zero transfers leaves the initial parity open. Only the signed extension uses negative starts. The convergence question concerns $T(2n)=n$, $T(2n+1)=3n+2$ on $(\mathbb{Z}_{>0},<,1)$.

- **Pure-order equivalence (no iteration cap, no uniform bound):** Removing the trivial cycle $\{1, 2\}$ leaves the non-unit non-descending locus $`\mathcal{M}^\circ(T) = \{m > 1 : \forall t \ge 1,\ T^t(m) \ge m\}`$. By well-founded induction on $`(\mathbb{Z}_{>0}, <)`$, $`\mathcal{M}^\circ(T) = \varnothing`$ is 1-to-1 equivalent to classical convergence ($`\forall x \ge 1,\ \exists t,\ T^t(x) = 1`$), to the odd/even pair collapse ($`\forall y \ge 1,\ \exists s, t,\ T^s(6y+1) = T^t(y)`$), and to the one-sided oriented boundary inequality $`b_{6k+4} \le 0`$ for all $k \ge 0$.
- **Why the scene breaks false symmetry:** Read flat on a single residue, $\neg x = -1 - x$ looks like a symmetric mirror onto $3x - 1$'s positive cycles (`-1, -5, -17`). Read within its 2-adic carry scene and well-founded floor $u = 1$, clean negation $x \mapsto -x$ preserves `4096/4096` length-12 parity words while $V(x) = -1 - x$ preserves `0/4096` and deposits a **uniform `-2` complement-carry defect** across every odd step $(x, 2x + 1)$ — breaking the mirror cleanly at $n = 0$.
- **Carrier-free characterization across all radices $b \ge 2$:** In pure strict order $`(\mathbb{Z}_{>0}, <)`$, downward inversions $`\mathrm{Inv}_F^\downarrow(x) = x`$ ($b \nmid x$) uniquely identify $`T_b`$ among *all* maps $F(bk) = k$ (zero affine or monotonicity assumption, checked exhaustively across $`11^4 = 14{,}641`$ maps at $b = 2$ and $`4{,}096`$ maps at $b = 3$), while four independent structural conditions isolate $b = 2$ from every $b \ge 3$ (dissolving `(4, 6, 16, 24)` into $`(b^2, b(b+1), b^4, b^3(b+1))`$).

**The same drop in the run equation.** The first seven steps give `1110100`, $W=128$, $M=81$, $\mu=47$ and $C=73=128\cdot5-81\cdot7=47\cdot7-128\cdot2$. The last factor 2 is the drop. Here 73 is a gap of $\langle81,47\rangle$. For the rule $3x+7$ on `1100`, $W=16$, $M=9$, $\mu=7$, $C=5$ and $7C=35=5\cdot7$ belongs to $\langle9,7\rangle$. The start 5 returns to 5.

> **Master manuscript:** [`arxiv_submission/Collatz_Residual.tex`](arxiv_submission/Collatz_Residual.tex) · **Standalone order note:** [`shipping_pack/D2_Carrier_Bias_Order_Note.tex`](shipping_pack/D2_Carrier_Bias_Order_Note.tex) · **Standing:** [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) · **Errata:** [`ERRATA.md`](ERRATA.md) · **Objections:** [`OUTSIDE_REPORTS.md`](OUTSIDE_REPORTS.md).

---

## 1. Start at the Right Hub

| What you want to inspect | Open this hub |
| :--- | :--- |
| **10-second runnable tour (`<0.1s`, zero deps)** — complement half-transfer, `<81, 47>` gap, carrier collapse, & `b_{6k+4} <= 0` | **[`examples/worked_run_7.py`](examples/worked_run_7.py)** *(run first)* |
| **Why imposed numeral bases hide the obstruction** (pure strict order vs. radix collapse) | **[`CARRIER_BIAS.md`](CARRIER_BIAS.md)** *(read first)* |
| **Scene-aware pure-order & three-primitive synthesis** (all-base exclusivity, multi-branch inward coalescence, partial-order collapse, & standing) | **[`COLLATZ_COMBINED_CLOSURE.md`](COLLATZ_COMBINED_CLOSURE.md)** |
| **Full arXiv `amsart` manuscript & 8 vector figures** (Main Structural Theorem, Propositions 1–11, Lemmas 1–9, Appendices A–C) | **[`arxiv_submission/Collatz_Residual.tex`](arxiv_submission/Collatz_Residual.tex)** · frozen HTML: [`manuscript/Collatz_Residual.html`](manuscript/Collatz_Residual.html) |
| **Standalone pure-order & virtual-lens proof note** (`D2`, byte-identical to [`notes`](https://github.com/TheCosmicPattern/notes)) | **[`shipping_pack/D2_Carrier_Bias_Order_Note.tex`](shipping_pack/D2_Carrier_Bias_Order_Note.tex)** · [`D2_CARRIER_BIAS_PROOF_NOTE.md`](shipping_pack/D2_CARRIER_BIAS_PROOF_NOTE.md) |
| **Exact standing, open certificate bar, & theorem DAG** | **[`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md)** · **[`docs/governance/THEOREM_DAG.json`](docs/governance/THEOREM_DAG.json)** |
| **Zero-float executable verifiers & failing twins** (`22` programs + exact companion) | **[`explore/verification/`](explore/verification/)** · **[`manuscript/collatz_companion.py`](manuscript/collatz_companion.py)** |

---

## 2. Verify in One Command (Zero Floats, Zero `gcd`)

```bash
./verify_all.sh
```

Runs all five stages end-to-end: (1) workspace manifest coverage (`tools/check_manifest.py`), (2) all `22` shipped Python stdlib and C verifiers (`0` skipped, `0` third-party packages), (3) exact-integer paper companion (`manuscript/collatz_companion.py`), (4) arXiv `.tex` parity and vector figure checks (`0` tofu entities), and (5) claim-typing, `THEOREM_DAG.json` dependencies, and live `tectonic` compile of both `Collatz_Residual.tex` and `D2_Carrier_Bias_Order_Note.tex` (`tools/sop_gate.py --latex`, `48/48` checks, `0` overfull boxes, `0` Type-3 fonts).

---

## 3. Core Structure & Undivided Standing

Across any $L$-step run ($k$ odd, $n = L - k$ even), the step matrices multiply into one run matrix and its $V$-conjugate:

```math
R = \begin{pmatrix} M & C \\ 0 & W \end{pmatrix}, \qquad VRV = \begin{pmatrix} M & -Z \\ 0 & W \end{pmatrix}, \qquad W = 2^L,\;\; M = 3^k,\;\; \mu = W - M,\;\; Z = C + \mu,
```

with situational complement barycenters $c = C / \mu$, $\bar{c} = -Z / \mu$ satisfying $c + \bar{c} = -1$. Every established result aligns across four exact pillars (details and proofs in [`COLLATZ_COMBINED_CLOSURE.md`](COLLATZ_COMBINED_CLOSURE.md) and [`arxiv_submission/Collatz_Residual.tex`](arxiv_submission/Collatz_Residual.tex)):

1. **Tight packing & affine-line covering:** extended Hamming cosets $`\mathcal{H}_L`$ (`7,696 / 3,600 / 4,080` at $L = 8$), sweep-free $B \le 39$ ($B \ge 91$ under Bařina's $2^{71}$), unconditional signed repetition settling ($1 \le |q| \le a - 2$), and exhaustive 128-bit C covering reaching `99.139%` whole-class exclusion mod $`2^{18} 3^{14} = 1{,}253{,}826{,}625{,}536`$ (`verify_inverted_covering_c.c`).
2. **Co-equal horizon modes & ones-block packing:** exact complement sums $c + \bar{c} = -1$, $\Delta + \bar{\Delta} = \mu$, $`T + \overline{T}_1 = 2I`$, packing distance $`\mathcal{S}_V(r) = \lVert P_- r\rVert^2`$, and forced-zero minimal family $`\mathcal{G}_0`$ proving $`\mu_2(Z_\infty) \ge 1/3`$ analytically ($> 0.43025$ at $L = 20$).
3. **All-base overtake uniqueness, four-way $b = 2$ exclusivity, & uniform `-2` carry defect (`Gates 6C, 7H, 7J`):** for every radix $b \ge 2$, $`\mathrm{Inv}_F^\downarrow(x) = x`$ ($b \nmid x$) uniquely selects $`T_b`$ among *all* maps $F(bk) = k$ on $`\mathbb{Z}_{>0}`$, with universal root diamond $`T_b^3(b^2 w + b - 1) = T_b(w)`$ and seam offset $`T_b(b^2 m + br + b - 1) - b T_b(bm + r) = r`$ dissolving `(4, 6, 16, 24)` into $`(b^2, b(b+1), b^4, b^3(b+1))`$, while unit shift torque $`b(b-1)/2 = 1`$, $`b^3(b+1)`$ seam-zero collapse $`\iff b \mid 2`$ ($`T_3`$ cycles at $7$, $`T_4`$ at $23$), singleton $`\mathrm{Fix}_{<0}(T_b) = \{-1\}`$, and global linear balance $`T_b + \overline{T}_b = \tfrac{b+2}{b}I`$ hold *exclusively at $b = 2$*; clean negation preserves `4096/4096` words while $V(x) = -1 - x$ preserves `0/4096` and deposits a uniform `-2` carry defect across every odd step $(x, 2x + 1)$; and the scene floor $u = 1$ excludes odd shifts $q \ge 3$, negative shifts $q \le -3$, and $`T_{3,-1}`$ natively inside $`\mathbb{Z}_{>0}`$ ($`\{5, 7, 10\} \cap \{1, 2, 3, 4\} = \varnothing`$ at $5 \to 3$).
4. **Cone-free partial-order collapse & scene-aware multi-branch coalescence (`Gates 7I–7J`):** on any well-founded $(X, \prec, u)$ and poset $(V, \sqsubseteq, \bot)$, $`(\forall y \in \mathrm{Seam}(R),\, L(y) \sqsubseteq L(R(y))) \iff L \equiv \bot`$ by antisymmetry alone — zero vector spaces, zero cones, zero `gcd` splits — transporting across five order-faithful lenses, while comparing full associative evaluation against early masking $`q_{\mathrm{mask}}`$ exposes `96/343` distinct carry chords and sends coalescing trajectories inward into $`W_w M_x x - W_x M_w w = W_x C_w - W_w C_x`$ (specializing at $b = 2$ onto `{0,1}` differences as $`b_{24i+16} \le 0 \iff b_{6k+4} \le 0`$, reversing on `3x - 1` at $`b_7 = b_{25} = -1`$).

**Standing — Scene Separation vs. Mechanical Certificate Bar:**
- **Proved across the multi-system scene comparison ([`CARRIER_BIAS.md`](CARRIER_BIAS.md), [`COLLATZ_COMBINED_CLOSURE.md`](COLLATZ_COMBINED_CLOSURE.md) §0, §3A, §4):** classical convergence, $`\mathcal{M}^\circ(T) = \varnothing`$, $`\mathcal{Q}_0(T) = \{[1]\}`$, $`(\forall y \ge 1,\ \exists s, t,\ T^s(6y+1) = T^t(y))`$, and $`(\forall k \ge 0,\ b_{6k+4} \le 0)`$ are proved 1-to-1 equivalent, and $(b, a, q) = (2, 3, 1)$ is uniquely separated across $(b \ge 2, a, q, T)$ from $`T_b`$ ($b \ge 3$), $3x + q$ ($q \ge 5$), $5x + 1$, and $-\mathbb{Z}$ (`-1, -5, -17`) with explicit failing twins.
- **`LTX-0` universal-termination gate ([`docs/governance/THEOREM_DAG.json`](docs/governance/THEOREM_DAG.json)):** `tools/sop_gate.py --latex` (`LTX-0`) keeps `collatz` recorded **`UNRESOLVED`** in the arXiv `amsart` theorem graph until a standalone bound-free `.tex` proof + verifier directly discharges universal termination ($`\forall x \ge 1,\ \exists t,\ T^t(x) = 1`$).

---

## 4. Workspace Manifest — Where Every File Sits

[Report a discrepancy](OUTSIDE_REPORTS.md) · [Contribute a repair](CONTRIBUTING.md) · [Check the latest revision](https://github.com/TheCosmicPattern/collatz/actions/workflows/verify.yml)

Run `python3 -B tools/check_manifest.py --list` for the current file list. The first matching pattern assigns each file its roles. The check catches uncovered files and unused rows. Review the role descriptions when the work changes.

[File responsibilities and update conditions](CONTRIBUTING.md#workspace-manifest) live with the contribution procedure, where the checker reads them.


---

*Part of [`TheCosmicPattern`](https://github.com/TheCosmicPattern) — formalized in Lean 4 inside [`relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction) (`CollatzOrder.lean`), sharing minimal-packing axioms with [`axioms`](https://github.com/TheCosmicPattern/axioms) (`axioms/discrete_incidence.md`), and shipping byte-identical `D2` TeX with [`notes`](https://github.com/TheCosmicPattern/notes). Citation: [`CITATION.cff`](CITATION.cff) · License: [Apache-2.0](LICENSE) + [`NOTICE`](NOTICE).*

[Explore connected scenes](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#where-did-the-missing-contribution-go) · [Workshop map](https://github.com/TheCosmicPattern/TheCosmicPattern).
