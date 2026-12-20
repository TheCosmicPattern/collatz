#!/usr/bin/env python3
"""tools/check_manifest.py -- every file in the workspace has one place in the session process.

The manifest is the table in CONTRIBUTING.md between `<!-- manifest:begin -->` and `<!-- manifest:end -->`:

    | `pattern` | SLOT | role | updated when | checked by |

A pattern is matched with fnmatch against the repo-relative path; `*` also crosses `/`. The FIRST matching
row places a file. The published roles and update conditions are in CONTRIBUTING.md:

    BOOT-1..4   read at session start, in that order
    U1..U8      updated at session end, in that order, when the pass changed them
    GATE        run by ./verify_all.sh (Check step 1)
    LAB         written during the work; a result leaves the lab only through U1
    REF         read when its topic comes up; not part of the per-session order
    LEGACY      historical HTML retained for comparison
    FROZEN      history; read-only
    QUARANTINE  kept until the operator signs off on deletion

FAILS when: a file (tracked, or untracked and not git-ignored) matches no row; a row matches no file;
a row carries an empty or unknown slot; a REQUIRED role has no file; a BOOT file is missing.

Run:  python3 -B tools/check_manifest.py        (--list prints every file with its slot)
"""
from __future__ import annotations

import fnmatch
import os
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SLOT = re.compile(r"^(BOOT-[1-4]|U[1-8]|GATE|LAB|REF|LEGACY|FROZEN|QUARANTINE)$")
REQUIRED = ["U1", "U2", "U3", "U4", "U8", "GATE"]  # the published tree: the paper and what checks it


def manifest_rows():
    text = (ROOT / "CONTRIBUTING.md").read_text(encoding="utf-8")
    m = re.search(r"<!-- manifest:begin -->(.*?)<!-- manifest:end -->", text, flags=re.S)
    if not m:
        sys.exit("FAIL  CONTRIBUTING.md has no <!-- manifest:begin --> ... <!-- manifest:end --> block")
    rows = []
    for line in m.group(1).splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 5 or not cells[0].startswith("`"):
            continue
        rows.append((cells[0].strip("`"), cells[1].split(), cells[2]))
    return rows


def workspace_files():
    out = subprocess.run(["git", "ls-files", "-coz", "--exclude-standard"], cwd=ROOT, capture_output=True)
    if out.returncode != 0:
        sys.exit("FAIL  git ls-files failed: " + os.fsdecode(out.stderr).strip())
    return sorted(os.fsdecode(name) for name in out.stdout.split(b"\0") if name and not name.startswith(b".claude/"))


def main() -> int:
    rows, files = manifest_rows(), workspace_files()
    fails, hits, placed = [], Counter(), {}
    for pat, slots, _ in rows:
        if not slots:
            fails.append(f"row `{pat}` has no slot")
        for s in slots:
            if not SLOT.match(s):
                fails.append(f"row `{pat}` has unknown slot {s!r}")
    for f in files:
        if not (ROOT / f).is_file():
            fails.append(f"listed path is missing or is not a file: {f!r}")
        for i, (pat, slots, _) in enumerate(rows):
            if fnmatch.fnmatchcase(f, pat):
                hits[i] += 1
                placed[f] = slots
                break
        else:
            fails.append(f"no manifest row places {f}")
    for i, (pat, _, _) in enumerate(rows):
        if not hits[i]:
            fails.append(f"row `{pat}` places no file (stale row, or shadowed by an earlier row)")
    used = Counter(s for slots in placed.values() for s in slots)
    for s in REQUIRED:
        if not used[s]:
            fails.append(f"contract step {s} has no file in the manifest")
    for f, slots in placed.items():
        if any(s.startswith("BOOT") for s in slots) and not (ROOT / f).is_file():
            fails.append(f"boot file missing: {f}")

    if "--list" in sys.argv:
        for f in files:
            print(f"{' '.join(placed.get(f, ['??'])):<14} {f}")
    order = REQUIRED + ["LAB", "REF", "LEGACY", "FROZEN", "QUARANTINE"]
    print(f"manifest: {len(files)} files, {len(rows)} rows | " + "  ".join(f"{s}:{used[s]}" for s in order))
    if fails:
        print("\n".join("FAIL  " + x for x in fails[:60]))
        if len(fails) > 60:
            print(f"      ... and {len(fails) - 60} more")
        print(f"\nMANIFEST CHECK FAILED ({len(fails)} issue(s)). Give each file a row in CONTRIBUTING.md, or remove the stale row.")
        return 1
    print("PASS  every file has one place in the session process; every row places at least one file")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
