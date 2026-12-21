# Reporting a problem

For a suspected security issue in the code or workflows, use **Report a vulnerability** on the [Security tab](https://github.com/TheCosmicPattern/collatz/security) if that button is available. If it is unavailable, [ask a maintainer for a private contact](https://github.com/TheCosmicPattern/collatz/issues/new). Keep the technical details private until you have that contact.

## What runs and what is published

The [release gate](verify_all.sh) runs the shipped verifiers and companion, checks the manuscript, and compiles the TeX when Tectonic is available. It uses a C compiler for the C verifiers. Some finite enumerations take appreciably longer than the examples. The [Pages workflow](.github/workflows/pages.yml) publishes the two PDFs, a static landing page and the theorem graph.

## Mathematical and verification reports

- If a claimed implication fails, identify the proposition and the step or counterexample in a [proof-gap report](https://github.com/TheCosmicPattern/collatz/issues/new?template=proof-gap.yml) or [counterexample report](https://github.com/TheCosmicPattern/collatz/issues/new?template=counterexample.yml).
- If a verifier accepts an incorrect result or a published number fails to reproduce, include the command, Python version, actual output and expected result in a [verifier report](https://github.com/TheCosmicPattern/collatz/issues/new?template=verifier-bug.yml).

The [open statements](OPEN_STATEMENTS.md) and [theorem graph](docs/governance/THEOREM_DAG.json) identify the scope of the proofs, including the unresolved universal termination claim. [Outside reports](OUTSIDE_REPORTS.md) explains how objections and confirmed corrections are recorded.
