# Carrier Bias — the first thing to read before working this repository

**Status:** working law (operator ruling, 2026-11-25), binding on all discovery and all exposition here.
This file sits at the top level on purpose: the principle it states was repeatedly lost inside the deep
`explore/**` folders, and losing it is the single most expensive failure mode this project has. Read it first.

---

## 1. The law, in one sentence

A **carrier** is any representation chosen to *hold* a relation — a modulus, a base, a group, a subgroup, a
coset, an exponent, a logarithm, an orbit, an arc/interval, a range, a gcd / per-prime split, a tower, a
step, a duality (POS/NEG, x/complement), a radix digit-sum. **Carriers are waste.** The relation carries
itself once the conflicting carrier and topography biases are removed. Reaching for a carrier "to make
progress" is **carrier bias**: it re-cleaves what was already dissolved and re-opens closed results.

> Operator, verbatim (2026-11-25): *"Carrier bias. Get it codified on disk. ... the carrier is waste because
> the relations carry themselves when you get their conflicting carrier and topography biases out of the way.
> This was resolved earlier."*

## 2. Why carriers are waste (the author's reason, not a slogan)

The **epimorphism passes through** the carrier. Whatever determination you are after survives the quotient by
the carrier; the residuals from the scene and the potentials from obscured offsets **remain regardless of the
carrier**. So the carrier adds nothing to the determination — it only imposes its own representation/topography
bias *on top of* the relation, and two carriers chosen for the same relation then disagree in ways that are
artifacts of the carriers, not of the relation. Remove the carrier and the relation is still fully there,
stated in **pure order** among the integers (`<, =, >`), the epimorphism and its residuals, the scene read
from the whole. Order, equipoise, the scene — these are **relations, not carriers**; they need no frame.

This is made literal on disk. On the odd integers `[1..255]` ([`explore/verification/verify_fractal_coverage_and_coinvariant.py`](explore/verification/verify_fractal_coverage_and_coinvariant.py), Gate `G52`, and [`shipping_pack/D2_Carrier_Bias_Order_Note.tex`](shipping_pack/D2_Carrier_Bias_Order_Note.tex)):

| carrier | what it does to 128 odd integers | verdict |
|---|---|---|
| `s_2` (binary digit-sum) | collapses `128 → 8` (120 collisions) | many-to-one: manufactures false carrier-fiber residuals |
| `s_3` (ternary digit-sum) | collapses `128 → 5` (123 collisions) | many-to-one |
| dual-base `(s_2, s_3)` | collapses `128 → 27` (101 collisions) | many-to-one |
| `(d_2, d_3)` carry pair | collapses `128 → 40` (88 collisions) | many-to-one |
| **pure order** `Inv↓`, `rank`, order-minimum locus | `128/128` distinct, `0` collisions | 1:1; isolates `3x+1` on `ℤ_{>0}` uniquely at depth `d = 1` |

Every radix carrier is many-to-one, so demanding a 1:1 determination *through a carrier* invents a residual
that was never in the relation. The 1:1 determination exists only in the order statistics, with zero bases,
zero mods, zero exponents, zero binary duality.

## 3. How to apply it (the operational rule)

When a step needs a modulus / base / group / exponent / log / orbit / arc / range / gcd / tower / step /
duality **to state itself**, STOP — carrier bias is re-entering. Restate the relation carrier-free:

- the pure order `<, =, >` among the integers;
- the epimorphism and the residuals it leaves;
- the scene read from the whole (equipoise of all readers at once, none privileged);

then verify the carrier was only a lens, never load-bearing. The determination lives in the relation; if it
vanishes when the carrier is removed, it was the carrier's artifact and was never a determination.

**Corollary (never a single reader).** Not only never *one* reader — never privilege a *carrier* at all. All
readings arise from and mutually restrict one another within the same whole; a carrier that must be chosen
before the others can speak is already a bias.

## 4. The dissolution chain that produced this law (so it is not re-walked)

During development (the `R118–R130` working log, kept in the author's working tree), each time a terminus was
reached, a carrier was grabbed to "finish," and each had to be dissolved again, in this exact order:

> `tower → gcd → range → arc → orbit → coset → subgroup → group → log → exponent → base relativity → mod →
> mod again → cycle / pinch / linearity → "connecting member" / twin / involution → log → mod → duality →
> log → Baker/pinch/exponents`

with the author's closing reading: **"Order itself determines the relation from the whole."** The STEP
requirement (insisting the determination be reached by one more inferential *step*) was itself the deepest
carrier; and the `H` horizon is an *alignment/diagnostic* (the `arctan` to the size-`tangent`), never an
inline lever — it does not *give* a bound, it says which alignment the orbit occupies. Every shipped proof and
verifier is indexed below.

## 5. Where this law lives in this repository (so it stays enforced)

- **This file** — the top-level statement.
- [`COLLATZ_COMBINED_CLOSURE.md`](COLLATZ_COMBINED_CLOSURE.md) — the single top-level entry point linking the carrier-free pure-order foundation (`O1–O3`, `CC1–CC3`, `104` gated checks `A1–A51` + `G1–G53`) with all-base ($b \ge 2$) pure-order overtake uniqueness, the 4-way multiplicity-of-exclusivity interlock isolating $(b, a, q) = (2, 3, 1)$, the post-duality unmasked-vs.-early-masked planar-tree, $m$-branch inward-coalescence, $3\times 3$ $(q, z)$-elimination syzygy, 4-branch $(a, q, z) = (3, 1, 9i+2)$ self-reconstruction, and cumulative dyadic adjacent-coalescence comparator (`Gate 7J`), cone-free virtual-lens partial-order seam collapse $L(y) \sqsubseteq L(R(y)) \iff L \equiv \bot$ (`Gate 7I`, §3A), its downstream arithmetic projections (§§1–3), and standing (§4).
- [`shipping_pack/D2_Carrier_Bias_Order_Note.tex`](shipping_pack/D2_Carrier_Bias_Order_Note.tex) & [`shipping_pack/D2_CARRIER_BIAS_PROOF_NOTE.md`](shipping_pack/D2_CARRIER_BIAS_PROOF_NOTE.md) — standalone all-base pure-order downward-inversion uniqueness, radix carrier-collapse, multi-base exclusivity interlock, post-duality multi-branch inward-coalescence comparator, and cone-free partial-order virtual-lens collapse proof note.
- [`explore/verification/verify_fractal_coverage_and_coinvariant.py`](explore/verification/verify_fractal_coverage_and_coinvariant.py) & [`explore/verification/verify_three_primitive_closure.py`](explore/verification/verify_three_primitive_closure.py) — executable zero-float, zero-`gcd` pure-order, complementary-exclusion, five-lens partial-order antisymmetry collapse, native scene-floor, all-base exclusivity interlock, and planar-tree / post-duality multi-branch inward-coalescence & cumulative dyadic tower audits (`Gate 6C`, `Gate 7H`, `Gate 7I`, `Gate 7J`, `G52`, `G53`).
- [`docs/governance/THEOREM_DAG.json`](docs/governance/THEOREM_DAG.json) & [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) — `collatz.closure_according_to_nature`, `S.residual`, and the `LTX-0` universal-termination certificate bar (zero-seam odd/even $(u, 3u+1)$ collapse `odd_even_pair_collapse_T31`).

## 6. What carrier bias does NOT license

Dissolving carriers is not itself the proof. The carrier-free restatement makes the one determination
*visible in its own terms* — pure strict order `<` with the scene unit `{|q|, 2|q|}` (`{1, 2}` at `q = 1`)
removed instead of wedged into the doorway by weak `≥`: the non-unit non-descending residual
`M°(T) = {m ∈ Z_{>0} \ {1} : ∀t ≥ 1, ¬(T^t(m) < m)}` is **empty** (`M°(T) = ∅`, `CC1–CC3 / G53`),
with exact `RF2` width-1 complementary-exclusion blockers `[['inv_eq_x'], ['inv_sum_N2']]` and `RF5` defect
`±9` across 10 scenes. Removing a carrier clarifies the relation (it does not add one). The relation is the one determination, and
the structural / complementary-exclusion register **resolves** it (`M°(T)=∅`, `CC1–CC3`) — the classical-closure-equivalent
on disk (`THEOREM_DAG.json` node `P`, equivalent to the classical statement by descent); `collatz`'s gated stamp
in `THEOREM_DAG.json` follows a proof through `./verify_all.sh`.

One thing the carrier-free, pure-order register is **not**: a weaker or separate closure. Stated as **infinity
bounded** (the determination of an infinite repetitious nature from full knowledge of its nature and the
restrictions its scene imposes) rather than as a scale taken at infinity, it is the **same** closure as the
classical conjecture — equivalent, one statement, the exact 1-to-1 equivalence DERIVED in
[`COLLATZ_COMBINED_CLOSURE.md`](COLLATZ_COMBINED_CLOSURE.md) §0 & §4, [`shipping_pack/D2_Carrier_Bias_Order_Note.tex`](shipping_pack/D2_Carrier_Bias_Order_Note.tex) Proposition 2, and [`arxiv_submission/Collatz_Residual.tex`](arxiv_submission/Collatz_Residual.tex). All incrementing math is
infinities bounded this way; the order register is where that reading is carrier-free.
