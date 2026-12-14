# Carrier Bias — the first thing to read before working this repository

**Status:** working law (operator ruling, 2026-11-25), binding on all discovery and all exposition here.
This file sits at the top level on purpose: the principle it states was repeatedly lost inside the deep
discovery folders, and losing it is the single most expensive failure mode this project has. Read it first.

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

This is made literal on disk. On the odd integers `[1..255]` ([`explore/verification/verify_fractal_coverage_and_coinvariant.py`](explore/verification/verify_fractal_coverage_and_coinvariant.py) Gate `G52` and [`shipping_pack/D2_Carrier_Bias_Order_Note.tex`](shipping_pack/D2_Carrier_Bias_Order_Note.tex)):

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

The discovery arc (`R118–R130`, archived permanently in git tag `pre-tier-abc-consolidation-2026-12-14`) was
one repeated instance of this failure: each time a terminus was reached, a carrier was grabbed to "finish,"
and each had to be dissolved again, in this exact order the author sent:

> `tower → gcd → range → arc → orbit → coset → subgroup → group → log → exponent → base relativity → mod →`
> `mod again → cycle / pinch / linearity → "connecting member" / twin / involution → log → mod → duality →`
> `log → Baker/pinch/exponents`

with the author's closing reading: **"Order itself determines the relation from the whole."** The STEP
requirement (insisting the determination be reached by one more inferential *step*) was itself the deepest
carrier; and the `H` horizon is an *alignment/diagnostic* (the `arctan` to the size-`tangent`), never an
inline lever — it does not *give* a bound, it says which alignment the orbit occupies.

## 5. Where this law lives in the repository

- **This file** — the top-level statement of the law.
- [`shipping_pack/D2_Carrier_Bias_Order_Note.tex`](shipping_pack/D2_Carrier_Bias_Order_Note.tex) & [`shipping_pack/D2_CARRIER_BIAS_PROOF_NOTE.md`](shipping_pack/D2_CARRIER_BIAS_PROOF_NOTE.md) — standalone `amsart` note establishing all-base ($b \ge 2$) downward-inversion uniqueness, the 4-way $b = 2$ exclusivity interlock, cone-free poset seam collapse, zero-seam odd/even pair collapse (`odd_even_pair_collapse_T31`), and Corollary 5.1 (oriented $b_{6k+4} \le 0$ reconstruction & $3x - 1$ sign-flip).
- [`docs/research/ORIENTED_B6K4_CLOSURE.md`](docs/research/ORIENTED_B6K4_CLOSURE.md) — focused derivation of the $b = 2$ specialization $f(x) = \sum_{y \in \mathrm{path}_R(x),\, y = 4k+3} b_{6k+4}$ and its $3x - 1$ failing twin ($b_7 = b_{25} = -1$).
- [`explore/verification/verify_three_primitive_closure.py`](explore/verification/verify_three_primitive_closure.py), [`explore/verification/verify_oriented_b6k4_closure.py`](explore/verification/verify_oriented_b6k4_closure.py), & [`explore/verification/verify_fractal_coverage_and_coinvariant.py`](explore/verification/verify_fractal_coverage_and_coinvariant.py) — shipped zero-float, zero-`gcd` executable audits of pure-order uniqueness, $b = 2$ exclusivity, 5-lens poset collapse, native scene-floor exclusion, and oriented $b_{6k+4} \le 0$ reconstruction.
- [`COLLATZ_COMBINED_CLOSURE.md`](COLLATZ_COMBINED_CLOSURE.md) & [`docs/MASTER_QUILT.md`](docs/MASTER_QUILT.md) — cross-manuscript synthesis and typed knowledge base.
- [`docs/governance/THEOREM_DAG.json`](docs/governance/THEOREM_DAG.json) & [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) — exact standing of the classical statement `collatz` and its remaining certificate bar.

## 6. What carrier bias does NOT license

Dissolving carriers is not itself a shortcut around proof. The carrier-free restatement makes the single
determination visible in its own terms — pure strict order `<` with the scene unit `{1, 2}` removed instead
of wedged into the doorway by weak `≥`: the non-unit non-descending locus
$$\mathcal{M}^\circ(T) = \{m \in \mathbb{Z}_{>0} \setminus \{1\} : \forall t \ge 1,\; T^t(m) \ge m\}$$
is empty if and only if every positive integer reaches `1` (`D2` Proposition 3, `THEOREM_DAG.json` node `P`).
Removing a carrier clarifies the exact relation without adding one; the gated `DERIVED` stamp for `collatz`
in `THEOREM_DAG.json` follows a standalone proof through `./verify_all.sh`.

One thing the carrier-free, pure-order register is **not**: a weaker or separate closure. It is 1-to-1
equivalent to the classical conjecture (`D2` Propositions 3–5 and Corollary 5.1;
[`COLLATZ_COMBINED_CLOSURE.md`](COLLATZ_COMBINED_CLOSURE.md) §0 & §4). See
[`docs/research/COLLATZ_OMNIFOLD_REPORT.md`](docs/research/COLLATZ_OMNIFOLD_REPORT.md) for the broader
cross-domain synthesis.
