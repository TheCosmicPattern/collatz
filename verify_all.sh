#!/usr/bin/env bash
# verify_all.sh -- the one gate. The manuscript master is arxiv_submission/Collatz_Residual.tex.
#
#   ./verify_all.sh          the 5-stage .tex & exact-verifier gate (default)
#
# Stages, in order:
#   1. tools/check_manifest.py        every file in the workspace has one row in the README manifest
#   2. explore/verification/*         every shipped verifier runs and exits 0 (new files join automatically)
#   3. manuscript/collatz_companion.py   exact integers and the shipped HTML paper
#   4. tools/check_tex_parity.py      .tex structure, constants, citations; anc/ companion is a byte copy
#   5. tools/sop_gate.py --latex      LTX-0 claim typing against THEOREM_DAG.json `open` (S, H1, collatz);
#                                     LTX-1 statements and % \uses{} deps; LTX-2 figures; LTX-3 abstract;
#                                     LTX-4 live tectonic compile (0 overfull > 1pt, 0 undefined refs,
#                                     0 Type-3, every named result renders). INFO-skips without tectonic.
#
# Exits non-zero on the first failure. Standard library only; cc is used for *.c verifiers when present;
# The figure checks require Poppler's pdffonts and pdfimages.
# The manuscript checks use pdftotext and tectonic when available.
set -euo pipefail
cd "$(dirname "$0")"

N=5

echo "== 1/$N  workspace manifest (tools/check_manifest.py) =="
python3 -B tools/check_manifest.py

echo "== 2/$N  shipped verifiers (explore/verification/) =="
BUILD="$(mktemp -d)"; trap 'rm -rf "$BUILD"' EXIT
ran=0; skipped=0
run_v() {  # run_v <label> <command...>: show the last line on success, the tail of the output on failure
  local label="$1" out; shift
  if ! out="$("$@" 2>&1)"; then printf '%s\n' "$out" | tail -30; echo "   FAIL  $label"; exit 1; fi
  echo "   PASS  $label  |  $(printf '%s\n' "$out" | tail -1 | cut -c1-96)"; ran=$((ran + 1))
}
skip_v() { echo "   SKIP  $1 ($2)"; skipped=$((skipped + 1)); }
for f in explore/verification/*.py explore/verification/*.c; do
  [ -e "$f" ] || continue
  case "$f" in
    *.c)
      if command -v cc >/dev/null 2>&1; then
        cc -O3 -o "$BUILD/$(basename "$f" .c)" "$f"; run_v "$f" "$BUILD/$(basename "$f" .c)"
      else skip_v "$f" "no C compiler"; fi ;;
    *)
      if grep -q '^import numpy\|^from numpy' "$f"; then
        echo "   FAIL  $f (non-stdlib numpy import violates SECURITY.md)"; exit 1
      else run_v "$f" python3 -B -I "$f"; fi ;;
  esac
done
if [ -x "$BUILD/sieve_B32" ]; then
  # The sieve must refuse a range it cannot read, an empty range, a negative one and one past 64 bits:
  # each of these once printed PASS over no starts, or ran without end.
  for bad in invalid 0 -1 12x 99999999999999999999999; do
    if "$BUILD/sieve_B32" "$bad" >/dev/null 2>&1; then
      echo "   FAIL  sieve_B32 accepted the range '$bad'"; exit 1
    fi
  done
  # The same program built for 3x+5 must report the cycle 19 -> 31 -> 49 -> 76 -> 38 -> 19, which is
  # back at 19 at its first crossing (2^5 > 3^3).  3x-1 cannot be the control: it always descends there.
  cc -O3 -DSIEVE_ADD=5 -o "$BUILD/sieve_B32_plus5" explore/verification/sieve_B32.c
  if twin="$("$BUILD/sieve_B32_plus5" 1000 2>&1)"; then
    echo "   FAIL  the 3x+5 build of sieve_B32 reported no failure"; exit 1
  fi
  case "$twin" in
    *"FAIL crossed j=5 u=19 v=19"*) ;;
    *) echo "   FAIL  the 3x+5 build of sieve_B32 stopped for another reason: $twin"; exit 1 ;;
  esac
  echo "   PASS  sieve_B32 refuses five unusable ranges; its 3x+5 build fails at start 19"
fi
echo "   $ran verifier(s) passed, $skipped skipped"

echo "== 3/$N  paper companion, exact integers (manuscript/collatz_companion.py) =="
python3 -B -I manuscript/collatz_companion.py manuscript/Collatz_Residual.html

echo "== 4/$N  .tex structure and ancillary copy (tools/check_tex_parity.py) =="
python3 -B tools/check_tex_parity.py

echo "== 5/$N  .tex claim typing, dependencies, compile (tools/sop_gate.py --latex) =="
python3 -B tools/sop_gate.py --latex

echo
if (( skipped > 0 )) || ! command -v tectonic >/dev/null || ! command -v pdftotext >/dev/null; then
  echo "Partial verification: $ran standalone verifiers passed, $skipped skipped."
  if ! command -v tectonic >/dev/null; then
    echo "The TeX compilation and rendered-name checks were skipped."
  elif ! command -v pdftotext >/dev/null; then
    echo "The rendered-name check was skipped."
  fi
else
  echo "ALL VERIFIERS PASSED."
fi
