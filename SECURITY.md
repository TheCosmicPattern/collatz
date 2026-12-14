# Security Policy

## What this repository is

A mathematics manuscript, its exact-integer verifier, and the release gate that
keeps the two in agreement. There is no service, no network listener and no
deployed artifact.

## Execution & threat model

- **Dependencies.** `manuscript/collatz_companion.py`, `tools/*.py` and
  everything under `explore/verification/` run on the Python standard library
  alone (plus `cc -O3` for the two standalone C verifiers). `./verify_all.sh`
  additionally invokes `tectonic` for the live LaTeX compile stage; that stage
  is skipped with an `INFO` line, not failed, when `tectonic` is absent.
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

This paper proves that two statements together imply the Collatz conjecture —
**(S)**, descent at every first crossing, and **H1**, that every positive start
reaches a first crossing — and shows these are 1-to-1 equivalent in pure strict
order to $\mathcal{M}^\circ(T) = \varnothing$, to the zero-seam odd/even pair
collapse $(\forall y \ge 1,\ \exists s, t,\ T^s(6y+1) = T^t(y))$, and to the
one-sided oriented inequality $(\forall k \ge 0,\ b_{6k+4} \le 0)$.

It establishes at every length all-base ($b \ge 2$) pure-order overtake
uniqueness, four independent properties isolating $b = 2$ from $b \ge 3$,
multi-branch inward coalescence, cone-free partial-order collapse, the uniform
$-2$ odd-step complement-carry defect, and explicit falsification witnesses
against $3x + q$, $5x + 1$, and $-\mathbb{Z}$ (the concluding section of
`arxiv_submission/Collatz_Residual.tex` and `shipping_pack/D2_Carrier_Bias_Order_Note.tex`).

Universal termination ($\forall x \ge 1,\ \exists t,\ T^t(x) = 1$), along with
(S) and H1, remains recorded as `UNRESOLVED` under `open` in
`docs/governance/THEOREM_DAG.json`, and `tools/sop_gate.py --latex` (`LTX-0`)
fails the build if the manuscript claims more than that file types as `DERIVED`.

So the highest-value report this repository can receive is one of:

1. a statement in `arxiv_submission/Collatz_Residual.tex` that is typed
   `DERIVED` but whose proof does not close;
2. a cited numerical claim that does not reproduce from the companion;
3. a place where the prose claims more than `THEOREM_DAG.json` types as
   `DERIVED`.

Each will be recorded with your attribution.
