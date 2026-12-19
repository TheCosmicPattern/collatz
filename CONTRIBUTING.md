# Contributing

Report a [proof gap](https://github.com/TheCosmicPattern/collatz/issues/new?template=proof-gap.yml), [counterexample](https://github.com/TheCosmicPattern/collatz/issues/new?template=counterexample.yml) or [verifier failure](https://github.com/TheCosmicPattern/collatz/issues/new?template=verifier-bug.yml). A specific reason to doubt a step is enough. [See work across the workshop](https://github.com/users/TheCosmicPattern/projects/2/views/2).

## What this repository claims, so you know what to attack

This paper proves that two statements together imply the Collatz conjecture —
**(S)**, descent at every first crossing, and **H1**, that every positive start
reaches a first crossing — and proves these are 1-to-1 equivalent in pure strict
order to $\mathcal{M}^\circ(T) = \varnothing$, to the zero-seam odd/even pair
collapse $(\forall y \ge 1,\ \exists s, t,\ T^s(6y+1) = T^t(y))$, and to the
one-sided oriented inequality $(\forall k \ge 0,\ b_{6k+4} \le 0)$.

Across all radices $b \ge 2$, it proves pure-order overtake uniqueness
$\mathrm{Inv}_F^\downarrow(x) = x\ (b \nmid x) \iff F = T_b$, four
independent properties isolating $b = 2$ from $b \ge 3$, multi-branch inward
coalescence, cone-free partial-order collapse, the uniform $-2$ odd-step
complement-carry defect, and explicit falsification witnesses separating $3x+1$
on $\mathbb{Z}_{>0}$ from $3x+q$, $5x+1$, and $-\mathbb{Z}$ (see
`arxiv_submission/Collatz_Residual.tex` and
`shipping_pack/D2_Carrier_Bias_Order_Note.tex`).

[`docs/governance/THEOREM_DAG.json`](docs/governance/THEOREM_DAG.json) keeps
**(S)**, **H1**, and `collatz` recorded as `UNRESOLVED` under `open` until a
standalone proof derives universal termination
($\forall x \ge 1,\ \exists t,\ T^t(x) = 1$), and `tools/sop_gate.py --latex`
(`LTX-0`) **fails** if the manuscript claims more than that file types as
`DERIVED`.

Any route to the classical statement counts. A proof need not pass through (S)
or H1; it adds its own statements and a route, to that same file.

## The highest-value contributions, in order

1. **A `DERIVED` statement whose proof does not close.** If a theorem in
   `arxiv_submission/Collatz_Residual.tex` is typed `DERIVED` but its proof has
   a gap, say so with the line number. This is the defect the repository most
   wants found, and it will be recorded with your attribution.
2. **A cited number that does not reproduce** from
   `manuscript/collatz_companion.py`.
3. **Prose that claims more than `THEOREM_DAG.json` types as `DERIVED`.** What
   is proved at every length across $(b \ge 2, a, q, T)$, and what the
   mechanical `LTX-0` gate still requires for universal termination
   ($\forall x \ge 1,\ \exists t,\ T^t(x) = 1$), must be stated accurately without conflating
   their machine-verification scopes.
4. **A counterexample** to a stated identity, bound, barrier or exclusion —
   including against `3x+q` and the negative integers, where the paper's four
   sharp barriers live.
5. **A verifier that cannot fail.** Every check in
   `explore/verification/` must carry a control that does fail.

## Verifying locally

```bash
./verify_all.sh
```

Five stages: workspace manifest, the shipped verifiers (Python stdlib + C), the
companion, the `.tex` structure, and the `.tex` claim typing with dependencies
plus a live compile. Legacy v26b HTML replay files are preserved in git tag
`pre-tier-abc-consolidation-2026-12-14`.

Run the check on the base revision and again with your change. For a broken base, link the [failed run](https://github.com/TheCosmicPattern/collatz/actions/workflows/verify.yml) and show how the proposed repair changes that outcome. Check the hosted result before merging. Local runs can skip compilation when Tectonic is missing.

## Rules for a change

1. **Exact integers and rationals only.** The companion verifier uses `int` and
   `fractions.Fraction`. No floating point, so a reported identity is never a
   rounding artifact.
2. **Finite computation is not a proof.** A sweep to `2^40` is a sweep to
   `2^40`. Say the bound; never let it stand for the universal statement.
3. **One meaning per symbol.** Symbols in the manuscript are deliberately
   detangled so each single letter carries one meaning. Keep it that way.
4. **Type every claim.** Compare the hypotheses in the proof with its
   `% \uses{…}` declaration and the dependencies in the
   [theorem graph](docs/governance/THEOREM_DAG.json). Agreement of the lists
   can still miss a hypothesis omitted from both. [See the correction to
   Proposition C.3](https://github.com/TheCosmicPattern/collatz/pull/4).
5. **The manuscript is the master.** `arxiv_submission/Collatz_Residual.tex` is
   edited directly (alongside standalone note `shipping_pack/D2_Carrier_Bias_Order_Note.tex`);
   compiled PDFs are rebuilt on demand via `tectonic` and are not committed sources.
6. **Shipped verifiers stay standalone and manifest-registered.** New verifiers
   go under `explore/verification/` using Python stdlib or pure C with an explicit
   failing twin, and join `./verify_all.sh` automatically.
7. **Give every new file a manifest row.** `README.md` holds the manifest and
   `tools/check_manifest.py` fails if a file has no row or a row has no file.

## Licensing

By submitting a contribution you agree that it is licensed under the
[Apache License, Version 2.0](LICENSE), including its Section 3 patent grant.
The mathematics is published as public prior art; see [`NOTICE`](NOTICE).
