Ancillary Verification Script for:
"When Remainders Are Retained: Structure and Descent in the 3x+1 Process"
Author: TheCosmicPattern

File: anc/collatz_companion.py
Requirements: Python 3.9+ (standard library only; zero third-party packages).
Optional C/OpenMP helpers (embedded inside collatz_companion.py): gcc -O3 -fopenmp.

Quick verification (all exact-integer identities, Propositions 1-11, C.1-C.3,
Lemmas 1-9, 2x2 affine algebra, zero-winding separation, sweep-free B<=13 odd-run exclusion,
Barina 2^71 B>=91 extension, inversion differential g, nearest-rounding monotonicity,
cyclic carry matrix A_r = 2P - D_r, 10-witness exact Q^10 Farkas certificate, Theorem U
ceiling-staircase dominance, Theorem C zero-turn jump, Theorem I congruence non-closure,
and |x| <= 2^29 sweep):

    python3 anc/collatz_companion.py

Full |x| <= 2^40 sweep (requires gcc with OpenMP):

    python3 anc/collatz_companion.py --sweep 40
