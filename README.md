# Collatz — Exact Trajectory Reconstruction, All-Base Uniqueness & Descent

> **Navigation:** [`TheCosmicPattern`](https://github.com/TheCosmicPattern/TheCosmicPattern) › [Scene Atlas: Missing contributions](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#where-did-the-missing-contribution-go) › **`collatz`** · [Carrier Bias (`CARRIER_BIAS.md`)](CARRIER_BIAS.md) · [Combined Closure](COLLATZ_COMBINED_CLOSURE.md) · [Open Statements](OPEN_STATEMENTS.md) · Peers: [`relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction) · [`notes`](https://github.com/TheCosmicPattern/notes) · [`prismatic-lens`](https://github.com/TheCosmicPattern/prismatic-lens) · [`exact-residuals`](https://github.com/TheCosmicPattern/exact-residuals) · [`axioms`](https://github.com/TheCosmicPattern/axioms)

**What distinguishes the `3x + 1` rule from its rivals, and what distinguishes an actual trajectory from a compatible local report?** Pure strict order narrows the candidate family. Signed transfers and retained carries can distinguish continuations with the same slope. An offset participates in the operation. Its effect depends on the incident and the subsequent use of its result. Across an arXiv-formatted `amsart` manuscript, `22` zero-float Python/C verifiers, Lean 4 formalizations, and an exhaustive 128-bit C covering (`99.139%` mod `2¹⁸·3¹⁴`), this repository proves which finite runs are compatible, separates `(2, 3, 1)` from rival maps and higher bases $b \ge 3$ with zero affine assumptions, and keeps classical universal convergence explicitly isolated as **`UNRESOLVED`** in [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) and [`docs/governance/THEOREM_DAG.json`](docs/governance/THEOREM_DAG.json).

[![Verify](https://github.com/TheCosmicPattern/collatz/actions/workflows/verify.yml/badge.svg)](https://github.com/TheCosmicPattern/collatz/actions/workflows/verify.yml)
[![Compiled PDFs & Theorem DAG](https://img.shields.io/badge/PDFs_%26_Theorem_DAG-live-1d4ed8)](https://thecosmicpattern.github.io/collatz/)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-green.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/Python-stdlib_only_+_C-0f766e)](verify_all.sh)

**Read the compiled PDFs & live Theorem DAG (no LaTeX install needed):** **[https://thecosmicpattern.github.io/collatz/](https://thecosmicpattern.github.io/collatz/)**

---

**When can repeating a first-crossing word still give a rise?** With at least two odd steps, the smallest positive odd offset is **53** for two copies and $(16^n+49)/5$ for $n\ge3$ copies. At 53 the start 7 leaves the repeated word while 39 follows it to 71 and then 98. [Proof for every length and every turn](CARRIER_BIAS.md#which-odd-offset-first-survives-repetition).

[Follow each cut of the same path](CARRIER_BIAS.md#which-odd-offset-first-survives-repetition). At fixed odd offset, starts 39 and 71 differ by 32. Their first five parity decisions agree. At time five they reach 71 and 98 and the decisions separate. With time-dependent offsets the [two histories in the Atlas](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#can-the-same-return-move-in-opposite-directions-at-the-same-time) instead share endpoints while their intermediate steps diverge.

## Outstanding Findings

Every established theorem below carries a zero-float verifier and failing twin (`./verify_all.sh`); classical universal convergence ($\forall x \ge 1,\ \exists t,\ T^t(x) = 1$) remains explicitly open:

| Finding | Bottom-Line Verified Result | Verification | Source |
|---|---|---|---|
| **All-Map Pure-Order Uniqueness** | Downward inversion counts $\mathrm{Inv}_F^\downarrow(x) = x$ ($b \nmid x$) uniquely determine $T_b$ among **all** maps $F(bk) = k$ on $\mathbb{Z}_{>0}$ with **zero affine or monotonicity assumptions**. | Lean 4 + exhaustive across **`14,641`** maps ($b=2$) & **`4,096`** ($b=3$) | [`CARRIER_BIAS.md`](CARRIER_BIAS.md) · [`shipping_pack/D2_Carrier_Bias_Order_Note.tex`](shipping_pack/D2_Carrier_Bias_Order_Note.tex) |
| **Four-Way Base-2 Exclusivity** | Four structural conditions — unit shift torque $b(b-1)/2 = 1$, $b^3(b+1)$ seam-zero collapse ($T_3$ cycles at `7`, $T_4$ at `23`), singleton negative fixed point $\{-1\}$, and linear balance $T_b + \overline{T}_b = \frac{b+2}{b}I$ — hold **exclusively at $b = 2$**. | Exact proof + multi-base failing twins | [`COLLATZ_COMBINED_CLOSURE.md`](COLLATZ_COMBINED_CLOSURE.md) |
| **Uniform `-2` Carry Defect & Unique Complement-Pair Conservation** | Ordinary negation preserves **`4096/4096`** length-12 parity words while two's-complement $V(x) = -1-x$ preserves **`0/4096`** and deposits a uniform **`-2` 2-adic carry defect** across every odd step, breaking the `3x+1`/`3x-1` mirror at $n = 0$; bare-`Init` Lean 4 proves **`complement_pair_conservation_iff_3x_plus_1`** (`3x + 1` uniquely achieves exact complement-pair conservation) alongside exact `popcount(3m) - popcount(m)` mean `2/3 - h/3`, variance `b/3 - (h + h²)/9`, and reverse-return uncovered measure `< 12/25` (`dossiers`). | Exact rational + Lean 4 (`190` headline theorems) | [`shipping_pack/D2_CARRIER_BIAS_PROOF_NOTE.md`](shipping_pack/D2_CARRIER_BIAS_PROOF_NOTE.md) · [`verify_scope2_equipoise_closure.py`](explore/verification/verify_scope2_equipoise_closure.py) |
| **99.139% Exhaustive 128-Bit Covering** | Exhaustive 128-bit C sieve certifies **99.139%** whole-class descent mod **`2¹⁸·3¹⁴ = 1,253,826,625,536`**, alongside analytic forced-zero density $\mu_2(Z_\infty) \ge 1/3$ ($> 0.43025$ at $L = 20$) and linear carry failure ceiling $n \ge 2k/3$. | Standalone C11 + exact Python | [`explore/verification/`](explore/verification/) · [`COLLATZ_COMBINED_CLOSURE.md`](COLLATZ_COMBINED_CLOSURE.md#a-finite-ordinary-integer-trajectory-count-from-the-complete-prefix-scene) |
| **Cone-Free Collapse Equivalences** | Well-founded induction alone equates classical termination 1-to-1 with $\mathcal{M}^\circ(T) = \varnothing$, odd/even pair collapse ($\forall y \ge 1,\ \exists s,t,\ T^s(6y+1) = T^t(y)$), and the one-sided boundary $b_{6k+4} \le 0$ (which reverses on `3x-1` at $b_7 = b_{25} = -1$). | Exact proof + `48/48` SOP/LaTeX gate | [`arxiv_submission/Collatz_Residual.tex`](arxiv_submission/Collatz_Residual.tex) · [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) |

---

## Worked Trajectory Mechanics (`examples/worked_run_7.py`)

**Can the transfers `5, −3, 1` occur together?** The first stretch occurs at `10`, the last at `−6`, and their shared `−3` belongs to different integers (`10` continues `5, −3, 4`). The [proof in §1](arxiv_submission/Collatz_Residual.tex) determines the exact overlap required for any length. [A first slope ratio of one half or less](COLLATZ_COMBINED_CLOSURE.md#a-finite-ordinary-integer-trajectory-count-from-the-complete-prefix-scene) gives a linear carry-based failure ceiling: with $k$ odd occurrences, ordinary starts $n \ge 2k/3$ must already descend at that crossing, sharpening the ordinary-integer density estimate without identifying every exceptional start. For arbitrary positive odd offsets, [every finite family of contractive primitive cyclic words can coexist](COLLATZ_COMBINED_CLOSURE.md#how-many-prescribed-cycles-can-coexist-at-one-positive-odd-offset) at a computed common offset; ordinary Collatz fixes that offset to `1`, making its divisibility obligation distinct. Run the four worked witnesses in `< 0.1 s`:

```bash
git clone https://github.com/TheCosmicPattern/collatz.git && cd collatz
python3 -B -I examples/worked_run_7.py   # four worked examples, Python standard library only
./verify_all.sh                          # full 5-stage gate: manifest, 22 verifiers, companion, LaTeX
```

<p align="center">
  <img src="manuscript/figures/F1_seam_cascade.svg" alt="All twelve steps from seven through the return to two. Steps four and seven fall thirteen and five units. The same residues also allow a rise of three from negative six. Each signed change is distributed over eight boundary positions." width="100%">
</p>

- **Crossing counts & width invariance:** At `7`, bitwise complement is `−8` and half the even value is $h = -4$: `7` rises by `4` while its complement shifts by `−4` (arriving at `−12`, distinct from a separate orbit starting at `−8` which hits `−4`). Through step `7`, offset `0` records four crossings in each direction (zero balance ≠ a fixed state with no crossings), while offset `7` records a net `−1`, certifying descent below `7` at **every positive integer width** anchored at the start.
- **Carries when crossings cancel (Conservation of Spectral Information):** Reading the last two rows as $1 + 1 = 2$ and $2 + (-1) = 1$, least nonnegative residues at width $m$ carry on the fall at $m = 2$ and on the rise at every $m > 2$, keeping the total carry locked at `1` (vs. `0` at fixed states) — the same relocated-channel conservation behind **Mask 61** ($d_{\mathrm{vis}} = 0$, $c = 2$) in [`dossiers`](https://github.com/TheCosmicPattern/dossiers/blob/main/demonstrators/spectral_deconvolution_and_secded_stream.py). Across shuffled collections, [crossings and carries together](https://github.com/TheCosmicPattern/dossiers/blob/a2bc1a1f5025e630806fe75a5711e43990694b1c/RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#recovering-the-signed-starts-with-every-step-out-of-order) recover the exact multiplicity of every moving start, while `verify_scope2_equipoise_closure.py` and `verify_prct_seked_differential.py` verify `6,840` rule-pair parity continuations, rewired incoming-capacity preservation, and signed continuations across `-210..210`.
- **Excluded continuations:** After transfer `5` from `10`, the next transfer is `−3` (not `−8`, which follows `5` from `−11`); no integer with transfer `5` continues with `−7`. At `0` and `−1`, arbitrarily long lists of zero transfers leave initial parity open. Only the signed extension uses negative starts; classical convergence acts on $(\mathbb{Z}_{>0}, <, 1)$.
- **Run-equation witness:** The first seven steps (`1110100`) give $W = 128$, $M = 81$, $\mu = 47$, and $C = 73 = 128\cdot 5 - 81\cdot 7 = 47\cdot 7 - 128\cdot 2$ (gap of $\langle 81, 47\rangle$; factor `2` is the drop). By contrast, $3x + 7$ on `1100` gives $W = 16$, $M = 9$, $\mu = 7$, $C = 5$, and $7C = 35 = 5\cdot 7 \in \langle 9, 7\rangle$, closing a cycle at `5`.

> **Master manuscript:** [`arxiv_submission/Collatz_Residual.tex`](arxiv_submission/Collatz_Residual.tex) · **Standalone order note:** [`shipping_pack/D2_Carrier_Bias_Order_Note.tex`](shipping_pack/D2_Carrier_Bias_Order_Note.tex) · **Standing:** [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) · **Errata:** [`ERRATA.md`](ERRATA.md) · **Objections:** [`OUTSIDE_REPORTS.md`](OUTSIDE_REPORTS.md)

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

## 3. Algebraic Core & Standing Boundary

Across any $L$-step run ($k$ odd, $n = L - k$ even), the step matrices multiply into one run matrix and its $V$-conjugate:

```math
R = \begin{pmatrix} M & C \\ 0 & W \end{pmatrix}, \qquad VRV = \begin{pmatrix} M & -Z \\ 0 & W \end{pmatrix}, \qquad W = 2^L,\;\; M = 3^k,\;\; \mu = W - M,\;\; Z = C + \mu,
```

with complement barycenters $c = C / \mu$ and $\bar{c} = -Z / \mu$ obeying $c + \bar{c} = -1$. Four algebraic pillars underpin the headline results ([`COLLATZ_COMBINED_CLOSURE.md`](COLLATZ_COMBINED_CLOSURE.md), [`arxiv_submission/Collatz_Residual.tex`](arxiv_submission/Collatz_Residual.tex)):

1. **Tight packing & affine-line covering:** extended Hamming cosets $`\mathcal{H}_L`$ (`7,696 / 3,600 / 4,080` at $L = 8$), sweep-free $B \le 39$ ($B \ge 91$ under Bařina's $2^{71}$), unconditional signed repetition settling ($1 \le |q| \le a - 2$), and `verify_inverted_covering_c.c`.
2. **Co-equal horizon modes & forced-zero family:** exact balances $\Delta + \bar{\Delta} = \mu$, $`T + \overline{T}_1 = 2I`$, packing functional $`\mathcal{S}_V(r) = \lVert P_- r\rVert^2`$, and minimal forced-zero family $`\mathcal{G}_0`$ giving $\mu_2(Z_\infty) \ge 1/3$.
3. **All-base diamond & floor separation (`Gates 6C, 7H, 7J`):** universal root diamond $`T_b^3(b^2 w + b - 1) = T_b(w)`$ and seam offset $`T_b(b^2 m + br + b - 1) - b T_b(bm + r) = r`$ dissolve `(4, 6, 16, 24)` into $`(b^2, b(b+1), b^4, b^3(b+1))`$, while the floor $u = 1$ natively separates $(2, 3, 1)$ from $q \ge 3$, $q \le -3$, and $T_{3,-1}$ (`{5, 7, 10} ∩ {1, 2, 3, 4} = ∅` at `5 → 3`).
4. **Partial-order collapse & carry-chord coalescence (`Gates 7I–7J`):** on any well-founded $(X, \prec, u)$ and poset $(V, \sqsubseteq, \bot)$, $`(\forall y \in \mathrm{Seam}(R),\, L(y) \sqsubseteq L(R(y))) \iff L \equiv \bot`$ by antisymmetry alone (zero vector spaces, zero cones, zero `gcd` splits), while comparing full evaluation against early masking exposes `96/343` carry chords driving inward coalescence $`W_w M_x x - W_x M_w w = W_x C_w - W_w C_x`$.

**Standing — Scene Separation vs. `LTX-0` Certificate Bar:**
- **Proved multi-system separation ([`CARRIER_BIAS.md`](CARRIER_BIAS.md), [`COLLATZ_COMBINED_CLOSURE.md`](COLLATZ_COMBINED_CLOSURE.md) §0, §3A, §4):** classical convergence, $\mathcal{M}^\circ(T) = \varnothing$, $\mathcal{Q}_0(T) = \{[1]\}$, odd/even pair collapse, and $b_{6k+4} \le 0$ are proved 1-to-1 equivalent, and $(2, 3, 1)$ is uniquely separated from $T_b$ ($b \ge 3$), $3x + q$ ($q \ge 5$), $5x + 1$, and $-\mathbb{Z}$ with failing twins.
- **`LTX-0` universal-termination gate ([`docs/governance/THEOREM_DAG.json`](docs/governance/THEOREM_DAG.json)):** `tools/sop_gate.py --latex` (`LTX-0`) keeps `collatz` recorded **`UNRESOLVED`** in the arXiv theorem graph until a standalone bound-free `.tex` proof and verifier directly discharge $\forall x \ge 1,\ \exists t,\ T^t(x) = 1$.

---

## 4. Workspace Manifest & Peer Repositories

[Report a discrepancy](OUTSIDE_REPORTS.md) · [Contribute a repair](CONTRIBUTING.md) · [Check the latest revision](https://github.com/TheCosmicPattern/collatz/actions/workflows/verify.yml)

Run `python3 -B tools/check_manifest.py --list` for the current file list (first matching pattern assigns roles; catches uncovered files and unused rows; [file responsibilities live in `CONTRIBUTING.md#workspace-manifest`](CONTRIBUTING.md#workspace-manifest)).

*Part of [`TheCosmicPattern`](https://github.com/TheCosmicPattern) — formalized in Lean 4 inside [`relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction) (bare-`Init` `CollatzOrder.lean` + `SceneClosureCommon.lean` · [`CROSS_KERNEL_MAP.md`](https://github.com/TheCosmicPattern/relational-distinction/blob/main/lean/CROSS_KERNEL_MAP.md)), contrasted against positive reduction tracks in [`prismatic-lens`](https://github.com/TheCosmicPattern/prismatic-lens) (`NOTE_reduction_tracks.md`), paired with finite witnesses in [`exact-residuals`](https://github.com/TheCosmicPattern/exact-residuals) and [`dossiers`](https://github.com/TheCosmicPattern/dossiers), grounded in [`axioms/discrete_incidence.md`](https://github.com/TheCosmicPattern/axioms/blob/main/axioms/discrete_incidence.md), and shipping byte-identical `D2` TeX with [`notes`](https://github.com/TheCosmicPattern/notes). Citation: [`CITATION.cff`](CITATION.cff) · License: [Apache-2.0](LICENSE) + [`NOTICE`](NOTICE).*

[Explore connected scenes](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#where-did-the-missing-contribution-go) · [Workshop Root (`TheCosmicPattern`)](https://github.com/TheCosmicPattern/TheCosmicPattern)
