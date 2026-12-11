#!/usr/bin/env bash
# verify_all.sh -- the one gate. The manuscript master is arxiv_submission/Collatz_Residual.tex.
#
#   ./verify_all.sh          the .tex gate (default; what a session runs at Check step 1)
#   ./verify_all.sh --html   the .tex gate, then the legacy checks of the frozen v26b HTML/PDF render
#
# The .tex gate, in order:
#   1. tools/check_manifest.py        every file in the workspace has one row in the README manifest
#   2. explore/verification/*         every shipped verifier runs and exits 0 (new files join automatically)
#   3. manuscript/collatz_companion.py   the paper's exact-integer verifier (mathematics only)
#   4. tools/check_tex_parity.py      .tex structure, constants, citations; anc/ companion is a byte copy
#   5. tools/sop_gate.py --latex      LTX-0 claim typing against THEOREM_DAG.json `open` (S, H1, collatz);
#                                     LTX-1 statements and % \uses{} deps; LTX-2 figures; LTX-3 abstract;
#                                     LTX-4 live tectonic compile (0 overfull > 1pt, 0 undefined refs,
#                                     0 Type-3, every named result renders). INFO-skips without tectonic.
#
# Legacy (--html), unchanged from v26b: builder --check, tools/audit.py, tools/peer_deep_audit.py,
# the companion's prose/numeric needles against the HTML and PDF, tools/sop_gate.py SOP-1..7.
#
# Exits non-zero on the first failure. Standard library only; cc is used for *.c verifiers when present;
# pdftotext/pdffonts and tectonic are used when present.
set -euo pipefail
cd "$(dirname "$0")"

MODE="${1:-tex}"
case "$MODE" in tex|--html) ;; *) echo "usage: ./verify_all.sh [--html]" >&2; exit 64 ;; esac
N=5; [ "$MODE" = "--html" ] && N=10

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
        if python3 -B -c 'import numpy' >/dev/null 2>&1; then run_v "$f" python3 -B "$f"
        else skip_v "$f" "numpy not installed"; fi
      else run_v "$f" python3 -B -I "$f"; fi ;;
  esac
done
echo "   $ran verifier(s) passed, $skipped skipped"

echo "== 3/$N  paper companion, exact integers (manuscript/collatz_companion.py) =="
python3 -B manuscript/collatz_companion.py

echo "== 4/$N  .tex structure and ancillary copy (tools/check_tex_parity.py) =="
python3 -B tools/check_tex_parity.py

echo "== 5/$N  .tex claim typing, dependencies, compile (tools/sop_gate.py --latex) =="
python3 -B tools/sop_gate.py --latex

if [ "$MODE" = "--html" ]; then
  HTML="manuscript/Collatz_Residual.html"
  PDF="manuscript/Collatz_Residual.pdf"
  BUILDER="$(python3 -c "import glob; print(sorted(glob.glob('tools/build_v[0-9]*.py'))[-1])")"
  echo "== 6/$N  legacy: frozen HTML is byte-identical to its generator ($BUILDER --check) =="
  python3 -B "$BUILDER" --check
  echo "== 7/$N  legacy: HTML honesty + structure audit (tools/audit.py) =="
  python3 -B tools/audit.py "$HTML"
  echo "== 8/$N  legacy: multi-axis peer audit, HTML + PDF (tools/peer_deep_audit.py) =="
  python3 -B tools/peer_deep_audit.py "$HTML" "$PDF"
  echo "== 9/$N  legacy: companion needles against HTML + PDF =="
  python3 -B manuscript/collatz_companion.py "$HTML" "$PDF"
  echo "== 10/$N legacy: SOP-1..7 on the HTML (tools/sop_gate.py) =="
  python3 -B tools/sop_gate.py "$HTML"
fi

echo
echo "ALL VERIFIERS PASSED."
