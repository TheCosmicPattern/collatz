# Contributing

## What this repository claims, so you know what to attack

This paper proves that two statements together give the Collatz conjecture —
**(S)**, descent at every first crossing, and **H1**, that every start has a
first crossing (1-to-1 equivalent in pure order to
$\mathcal{M}^\circ(T) = \varnothing$, $\mathcal{Q}_0(T) = \{[1]\}$, and seam
monotonicity $[y] \sqsubseteq [R(y)]$) — and closes rule selection and the
boundary field nonsymmetrically across the undivided variable-interactivity
comparator $(b \ge 2, a, q, T)$: no reading invariant under $x \mapsto -x$ can
close the boundary field on the positive integers, whereas all-base pure-order
overtake uniqueness $\mathrm{Inv}_F^\downarrow(x) = x\ (b \nmid x) \iff F = T_b$,
the 4-way multiplicity-of-exclusivity interlock isolating $b = 2$ (dissolving
$(4, 6, 16, 24)$ into $(b^2, b(b+1), b^4, b^3(b+1))$), unmasked-vs.-early-masked
inward coalescence, the well-founded scene floor $u = 1$, and the uniform $-2$
odd-step complement-carry defect across $n = 0$ do (the concluding section of
`arxiv_submission/Collatz_Residual.tex`). `"Without scene"` is merely the
early-masking projection $q_{\mathrm{mask}}$ withholding $(b, a, q, T)$, never
a rival mathematical register; [`docs/governance/THEOREM_DAG.json`](docs/governance/THEOREM_DAG.json)
keeps (S), H1, and `collatz` `UNRESOLVED` under `open` until a shipped
standard-verifier certificate derives universal termination
$\forall x \ge 1,\ \exists t,\ T^t(x) = 1$ (simplified without any seam or
modular grid to odd/even $(u, 3u+1)$ collapse:
$\forall y \ge 1,\ \exists s, t,\ T^s(6y+1) = T^t(y)$), and
the release gate **fails** if the manuscript claims more than that file types
as `DERIVED`.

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

Five stages: workspace manifest, the shipped verifiers, the companion, the
`.tex` structure, and the `.tex` claim typing with dependencies plus a live
compile. Add `--html` to include the legacy checks of the frozen v26b render.

The gate must be **green before** a change is proposed and green after it.

## Rules for a change

1. **Exact integers and rationals only.** The companion verifier uses `int` and
   `fractions.Fraction`. No floating point, so a reported identity is never a
   rounding artifact.
2. **Finite computation is not a proof.** A sweep to `2^40` is a sweep to
   `2^40`. Say the bound; never let it stand for the universal statement.
3. **One meaning per symbol.** Symbols in the manuscript are deliberately
   detangled so each single letter carries one meaning. Keep it that way.
4. **Type every claim.** A new statement goes into
   `arxiv_submission/Collatz_Residual.tex` with its type tag and into
   `docs/governance/THEOREM_DAG.json` with its dependencies. The gate checks
   that the manuscript and DAG agree.
5. **The manuscript is the master.** `arxiv_submission/Collatz_Residual.tex` is
   edited directly. `manuscript/Collatz_Residual.html` is a frozen v26b render
   and is not a source.
6. **Everything found is preserved.** `explore/` takes any directory, any name,
   with no bounds. Nothing there is judged; a result is judged only when it
   leaves through a shipped verifier.
7. **Give every new file a manifest row.** `README.md` holds the manifest and
   `tools/check_manifest.py` fails if a file has no row or a row has no file.

## Licensing

By submitting a contribution you agree that it is licensed under the
[Apache License, Version 2.0](LICENSE), including its Section 3 patent grant.
The mathematics is published as public prior art; see [`NOTICE`](NOTICE).
