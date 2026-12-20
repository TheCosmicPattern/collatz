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
7. **Give every new file a manifest row.** The [workspace manifest](#workspace-manifest) below is checked by `tools/check_manifest.py`; uncovered files and unused rows fail the check.

## Workspace manifest

Run `python3 -B tools/check_manifest.py --list` to see the current files and assigned roles. The first matching pattern takes precedence. The following table is the checked source of those roles, not a second copy of the repository inventory.

<!-- manifest:begin -->
| Pattern | Slot | Role | Updated when | Checked by |
|---|---|---|---|---|
| `explore/verification/*` | U1 GATE | shipped standalone verifiers: assertions plus a control that can fail | a cited number or identity is produced | gate stage 2 runs every file |
| `arxiv_submission/Collatz_Residual.tex` | U2 | the manuscript master; `DERIVED` statements only | a statement is proved or corrected | gate stages 4-5; Check 2: read the diff |
| `docs/governance/THEOREM_DAG.json` | U3 | theorem dependencies and, under the key `open`, the statements whose standard-verifier certificate is pending: (S), H1, collatz | any `.tex` theorem or its deps change | gate stage 5 (LTX-0, LTX-1); Check 3 |
| `manuscript/collatz_companion.py` | U4 GATE | the paper's exact-integer verifier (master copy) | a `.tex` statement gains or changes a computed claim | gate stage 3 |
| `arxiv_submission/anc/*` | U4 | arXiv ancillary: byte copy of the companion + run instructions | copy after every companion edit | gate stage 4 (byte identity) |
| `arxiv_submission/ABSTRACT_ARXIV.txt` | U4 | arXiv metadata abstract (1,920-char cap) | the abstract changes | gate stages 4-5 |
| `arxiv_submission/figures/*` | U4 | the 8 vector figure PDFs the `.tex` includes | rebuilt by `tools/build_arxiv_figs.py` when a source SVG changes | gate stages 4-5 (0 Type-3, 0 raster) |
| `manuscript/figures/*` | U4 | figure sources: `gen_v22_figs.py` and its `F1..F8.svg` | a figure changes | rebuilt PDFs pass gate stage 5 |
| `README.md` | REF | reader's entry, example, statement and proof routes | a result or reader route changes | review links and standing |
| `CARRIER_BIAS.md` | REF | the carrier-bias working law, stated upfront at the top level; read first | the author rules on the law | read before any discovery pass |
| `COLLATZ_COMBINED_CLOSURE.md` | REF | top-level single entry point for the unified structural/classical combined closure (`O1–O3`, `CC1–CC3`, `E1–E33`, `104` gated checks, `AXIOMS` + `RH` imports) | the combined closure updates | read alongside `CARRIER_BIAS.md` |
| `verify_all.sh` | GATE | the one gate | a gate stage is added | Check 1 |
| `tools/check_manifest.py` | GATE | gate stage 1 | the slot vocabulary changes | runs itself |
| `tools/check_tex_parity.py` | GATE | gate stage 4 | the `.tex` structure counts change | gate |
| `tools/sop_gate.py` | GATE | gate stage 5 (`--latex`); legacy SOP-1..7 without the flag | a new invariant is worth locking | gate |
| `tools/build_arxiv_figs.py` | U4 | SVG to pure-vector PDF | never, unless the figure pipeline changes | its output passes gate stage 5 |
| `tools/build_pages.py` | REF | generates the static GitHub Pages landing page and inline SVG theorem DAG from `THEOREM_DAG.json` | a Pages layout or DAG visual changes | `.github/workflows/pages.yml` |
| `examples/*` | REF | 10-second runnable tour (`worked_run_7.py`) of complement transfer, semigroup gap, carrier collapse, and oriented `b_{6k+4} <= 0` | a headline worked example changes | `python3 -B -I examples/worked_run_7.py` |
| `CITATION.cff` | REF | citation metadata | a release | — |
| `.gitignore` | REF | ignores compiled PDFs and LaTeX intermediates | a new generated file type appears | gate stage 1 sees what is not ignored |
| `manuscript/Collatz_Residual.*` | LEGACY | frozen v26b HTML render of the same text | never | — |
| `LICENSE` | REF | Apache-2.0, with the Section 3 patent grant | never | gate stage 1 |
| `NOTICE` | REF | copyright, the defensive prior-art disclosure, and the standing of the mathematics in one place | the standing of a statement changes | gate stage 1 |
| `AGENTS.md` | REF | how an agent works here: the shared inquiry protocol, the local starting distinction, and where a finding returns | the collaboration protocol changes | gate stage 1 |
| `CONTRIBUTING.md` | U8 | review priorities and the workspace manifest | a file is added, moved or removed; a gate or claim changes | gate stage 1 |
| `CODE_OF_CONDUCT.md` | REF | participation terms | never | gate stage 1 |
| `AI_USE.md` | REF | what AI tooling was used, what it was not, and the written constraints it ran under, which predate the results | the constraints change | gate stage 1 |
| `SECURITY.md` | REF | execution and threat model, and where to send a defect | a script gains a dependency | gate stage 1 |
| `.github/workflows/*` | GATE | the same gate on every push and pull request: `./verify_all.sh`, the companion on Python 3.9 and 3.12, the claim-typing invariant, and auto-built GitHub Pages PDFs + theorem DAG | a gate stage is added | runs itself |
| `.github/ISSUE_TEMPLATE/*` | REF | structured issue forms for counterexamples, proof gaps, and verifier bugs | the reporting schema changes | gate stage 1 |
| `shipping_pack/*` | REF | outward-facing drafts: the standalone note and its brief, prepared for an external reader and quarantined from the working documents | a unit is prepared for submission | the note's own verifiers in U1 |
| `ERRATA.md` | REF | this repository's own defect record: what is wrong, how it is known, and what the fix is — kept after a defect is fixed rather than deleted, so the record of having been wrong survives the correction. Generated from the release liability ledger, not hand-written | a liability is filed, fixed or retyped | `RELEASE/bin/make_draft_release.py --check`; gate stage 1 |
| `OPEN_STATEMENTS.md` | REF | every unit this repository carries with the footing word that appears in its own statement line, and what holds any blocked unit. Generated from the release footing ledger | a unit's footing or status changes | `RELEASE/bin/make_draft_release.py --check`; gate stage 1 |
| `OUTSIDE_REPORTS.md` | REF | the declared channel for an outside objection, so one need not arrive as a pull request; states what this repository claims, so a reader knows what to attack | the claim or the reporting route changes | gate stage 1 |
<!-- manifest:end -->

## Licensing

By submitting a contribution you agree that it is licensed under the
[Apache License, Version 2.0](LICENSE), including its Section 3 patent grant.
The mathematics is published as public prior art; see [`NOTICE`](NOTICE).
