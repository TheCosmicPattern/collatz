# Security Policy

## What this repository is

A mathematics manuscript, its exact-integer verifier, and the release gate that
keeps the two in agreement. There is no service, no network listener and no
deployed artifact.

## Execution & threat model

- **Dependencies.** `manuscript/collatz_companion.py`, `tools/*.py` and
  everything under `explore/verification/` run on the Python standard library
  alone. `./verify_all.sh` additionally invokes `pdflatex` for the live compile
  stage; that stage is skipped, not failed, when TeX is absent.
- **Deterministic local computation.** Every script performs exact integer and
  rational computation in memory. No script opens a socket, interpolates a
  shell command, calls `eval` or `exec` on untrusted input, or unpickles data.
- **Exact arithmetic only.** The companion verifier uses Python `int` and
  `fractions.Fraction`; it does not use floating point, so a reported identity
  is not a rounding artifact.
- **Long-running checks.** Some exploratory suites under `explore/` enumerate
  large finite ranges by design. They are bounded and local; treat a long run
  as a long run, not a hang.

## Reporting

For a defect in a verifier — an assertion that passes when it should fail, a
control that cannot fail, a cited constant that does not reproduce — open a
GitHub issue with the exact command, your Python version, and the output.

For anything with a security dimension (an algorithmic-complexity denial of
service in a script, a CI workflow misconfiguration), use **GitHub Private
Vulnerability Reporting** rather than a public issue.

## A note on mathematical claims

A wrong theorem is not a vulnerability, but it is the defect this repository
most wants reported.

This paper proves that (S) and H1 together give the Collatz conjecture —
1-to-1 equivalent in pure order to $\mathcal{M}^\circ(T) = \varnothing$,
$\mathcal{Q}_0(T) = \{[1]\}$, and seam monotonicity $[y] \sqsubseteq [R(y)]$ —
and closes rule selection and the boundary field nonsymmetrically across the
undivided variable-interactivity comparator $(b \ge 2, a, q, T)$: no reading
invariant under $x \mapsto -x$ can close the boundary field on the positive
integers, whereas all-base pure-order overtake uniqueness
$\mathrm{Inv}_F^\downarrow(x) = x\ (b \nmid x) \iff F = T_b$, the 4-way
multiplicity-of-exclusivity interlock isolating $b = 2$ (dissolving
$(4, 6, 16, 24)$ into $(b^2, b(b+1), b^4, b^3(b+1))$), unmasked-vs.-early-masked
inward coalescence, the well-founded scene floor $u = 1$, and the uniform $-2$
odd-step complement-carry defect across $n = 0$ do (the concluding section of
`arxiv_submission/Collatz_Residual.tex`). `"Without scene"` is merely the
early-masking projection $q_{\mathrm{mask}}$ withholding $(b, a, q, T)$;
`docs/governance/THEOREM_DAG.json` keeps (S), H1, and `collatz` `UNRESOLVED`
until a shipped standard-verifier certificate derives universal termination
($\forall x \ge 1,\ \exists t,\ T^t(x) = 1$, simplified without any seam or
modular grid to odd/even $(u, 3u+1)$ collapse:
$\forall y \ge 1,\ \exists s, t,\ T^s(6y+1) = T^t(y)$), and the gate fails if the manuscript claims more than that
file types as `DERIVED`.

So the highest-value report this repository can receive is one of:

1. a statement in `arxiv_submission/Collatz_Residual.tex` that is typed
   `DERIVED` but whose proof does not close;
2. a cited numerical claim that does not reproduce from the companion;
3. a place where the prose claims more than `THEOREM_DAG.json` types as
   `DERIVED`.

Each will be recorded with your attribution.
