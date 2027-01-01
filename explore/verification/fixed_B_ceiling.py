#!/usr/bin/env python3
"""
explore/verification/fixed_B_ceiling.py -- exact ceiling u_max(B) for a first-crossing failure with B odd runs.

STATEMENT (paper, Proposition C.3, for general B):  a 3x+1 first crossing with k >= 2 odd steps in B odd
runs that does not descend has        u + 1 >= 2^(c_B k),   c_B = (alpha - 1)/(alpha^B - 1),  alpha = log_2 3,
and                                   u < B * 3^k / mu,     mu/3^k = 2^m/3^k - 1 > Lambda = m ln 2 - k ln 3.

WHAT THIS FILE CHECKS, with 120-digit decimals and assertions (no floats decide anything):
  (i)   a cutoff k_R(B): for every k >= k_R, Rhin's measure Lambda >= m^-13.3 (m >= 220) gives
        2^(c_B k) > B m^13.3 + 1, so no failure.  Asserted at k_R together with monotonicity beyond it.
        The "+ 1" is carried by the threshold itself (rhin_need below), not by a fixed constant.
  (ii)  below k_R, Lambda(k) is at least the gap of the last upper (semi)convergent record q <= k of
        log_2 3 -- EVERY intermediate semiconvergent is enumerated -- so u <= floor(B/gap); a record is
        feasible only if 2^(c_B q) <= u + 1.  u_max(B) = the largest feasible ceiling.
  (iii) u_max(B) <= SIEVE_BOUND for every B <= 32, the bound to which sieve_B32.c checks every start
        exactly by default (6 s), and u_max(B) <= EXTENDED_SIEVE_BOUND for every B <= 39, the bound of the
        longer run recorded below.  The table printed at the end gives the bound each further B needs.

RECORDED RUN (2026-11-22, this machine, single core, 6 min 21 s):
    cc -O3 -o sieve explore/verification/sieve_B32.c && ./sieve 368468581089
    -> U_MAX = 368468581089, I_20 survivors = 27328 / 1048576, checked survivors = 9603032454,
       max tau = 547 at x0 = 14500812391, exit 0 (zero failures, zero overflows).

CONTROLS (each can fail):
  + B = 13 must reproduce the companion's independently coded ceiling u_max = 31,623, and the companion's
    cutoff 165,412 must be valid (it is not sharp: the sharp cutoff is 165,103).
  - dropping the intermediate semiconvergents (endpoints only, as the earlier float script did) is run
    side by side; where it gives a smaller ceiling the difference is printed.
  - at k_R - 1 the Rhin inequality must FAIL (the cutoff is sharp, not padded).

PROVENANCE (PROOF_METHOD_PRECEDENCE.rules, Rule 2): the exclusion of B <= B0 is DERIVED from Proposition
C.3 + Rhin's theorem; (i)-(iii) and the sieve are the finite transcription of the set it leaves.

WHAT THIS ROUTE CANNOT DO: c_B decays like alpha^-B, so the cutoff and the ceiling grow without bound in B
(each new upper convergent of log_2 3 lifts the ceiling).  Every fixed B is a finite computation; no finite
computation covers all B.  The paper's other route (Proposition C.3 with the 2^40 sweep) already gives
B >= 47; this file's contribution is the part that needs no external sweep: B >= 40.

Run:  python3 -B -I explore/verification/fixed_B_ceiling.py          (about a second)
"""
from decimal import Decimal as D, getcontext

getcontext().prec = 120
LN2, LN3 = D(2).ln(), D(3).ln()
ALPHA = LN3 / LN2
SIEVE_BOUND = 6_081_563_214          # every start <= this is checked exactly by sieve_B32.c (default run)
EXTENDED_SIEVE_BOUND = 368_468_581_089   # every start <= this was checked by the recorded run above
SLACK = D(10) ** -40                 # decimal rounding only (120 digits carried); the "+1" is in rhin_need
K_RHIN_MIN = 139                     # least k with first-crossing length m = ceil(k alpha) >= 220


def upper_records(k_max):
    """All upper convergents and upper semiconvergents (m, k) of log_2 3 with k <= k_max, in order of k,
    each with its gap Lambda = m ln 2 - k ln 3 > 0.  These are exactly the successive minima of
    ceil(k alpha) ln 2 - k ln 3, so Lambda(k) >= gap(last record <= k) for every k >= 1."""
    x, convs = ALPHA, []
    p0, q0, p1, q1 = 0, 1, 1, 0
    while q1 <= k_max * 10 ** 6:
        a = int(x)
        p0, q0, p1, q1 = p1, q1, a * p1 + p0, a * q1 + q0
        convs.append((a, p1, q1))
        x = 1 / (x - a)
    recs = []
    for j in range(1, len(convs) - 1, 2):          # odd index = upper convergent
        (_, pp, qp), (_, pe, qe), a_next = convs[j], convs[j + 1], convs[j + 2][0] if j + 2 < len(convs) else 0
        for t in range(a_next):
            m, k = pp + t * pe, qp + t * qe
            if k > k_max:
                return recs
            gap = m * LN2 - k * LN3
            assert gap > 0 and (not recs or gap < recs[-1][2]), "records must be strictly decreasing gaps"
            recs.append((k, m, gap, t == 0))
    return recs


def c_of(B):
    return (ALPHA - 1) / (ALPHA ** B - 1)


def rhin_margin(B, k):
    """f(k) = k c_B ln 2 - ln B - 13.3 ln(k alpha + 1), so that 2^(c_B k) = e^f P with P = B (k alpha + 1)^13.3."""
    return k * c_of(B) * LN2 - D(B).ln() - D("13.3") * (k * ALPHA + 1).ln()


def rhin_need(B, k):
    """What f(k) must exceed for 2^(c_B k) > B m^13.3 + 1.

    P = B (k alpha + 1)^13.3 >= B m^13.3 because m <= k alpha + 1.  e^f P > P + 1 exactly when
    f > ln(1 + 1/P), and ln(1 + 1/P) < 1/P.  So f > 1/P gives 2^(c_B k) > P + 1 >= B m^13.3 + 1.
    SLACK is added for decimal rounding.  1/P decreases in k, so where f increases the bound persists.

    A fixed 10^-40 in place of 1/P proves the "+ 1" only where P > 10^40.  At the cutoff for B = 2,
    k = 311, P is about 1.3 * 10^36 and 1/P about 7.5 * 10^-37.  From B = 3 (k = 693, P about 8.4 * 10^40)
    on, P exceeds 10^40.  The margin f there is 0.2, so no cutoff moves; the proof of that one now closes."""
    return 1 / (D(B) * (k * ALPHA + 1) ** D("13.3")) + SLACK


def rhin_cutoff(B):
    lo, hi = 2, 4
    while rhin_margin(B, hi) <= rhin_need(B, hi) or c_of(B) * LN2 <= D("13.3") * ALPHA / (hi * ALPHA + 1):
        hi *= 2
    while hi - lo > 1:                              # exact integer bisection on a function increasing past its minimum
        mid = (lo + hi) // 2
        ok = rhin_margin(B, mid) > rhin_need(B, mid) and c_of(B) * LN2 > D("13.3") * ALPHA / (mid * ALPHA + 1)
        lo, hi = (lo, mid) if ok else (mid, hi)
    k = max(hi, K_RHIN_MIN)                                             # Rhin's measure is used for m >= 220 only
    assert rhin_margin(B, k) > rhin_need(B, k)                          # holds at the cutoff, "+ 1" included
    assert c_of(B) * LN2 > D("13.3") * ALPHA / (k * ALPHA + 1)          # f' > 0 from the cutoff on
    if k > K_RHIN_MIN:
        assert not (rhin_margin(B, k - 1) > rhin_need(B, k - 1))        # negative control: sharp
    assert int(k * ALPHA) + 1 >= 220
    return k


def ceiling(B, k_cut, records, endpoints_only=False):
    c, best = c_of(B), (0, 0)
    for k, m, gap, is_conv in records:
        if k >= k_cut:
            break
        if endpoints_only and not is_conv:
            continue
        umx = int(D(B) / gap)
        if max(2, k) * c * LN2 <= D(umx + 1).ln():                      # feasible: 2^(c k) <= u + 1
            best = max(best, (umx, k))
    return best


def main():
    rows = {}
    for B in (1, 13, 20, 26, 32, 33):
        k_cut = rhin_cutoff(B)
        recs = upper_records(k_cut)
        rows[B] = (k_cut, len(recs), ceiling(B, k_cut, recs), ceiling(B, k_cut, recs, endpoints_only=True))
    print(f"{'B':>3} {'Rhin cutoff k_R':>18} {'records':>8} {'u_max (all records)':>22} {'at k':>14} {'endpoints only':>16}")
    for B, (k_cut, n, (u, k), (u0, _)) in rows.items():
        flag = "" if u0 == u else f"   <- endpoints-only misses {u - u0:,}"
        print(f"{B:3d} {k_cut:18,d} {n:8d} {u:22,d} {k:14,d} {u0:16,d}{flag}")

    # positive control against the companion's independently coded B = 13 block
    # (the paper/companion use the valid, non-sharp cutoff 165,412; the sharp one is 165,103)
    assert rows[13][0] == 165_103 <= 165_412 and rhin_margin(13, 165_412) > rhin_need(13, 165_412) and rows[13][2][0] == 31_623, rows[13]
    # the claim: every B <= 32 has its ceiling inside the exactly sieved range (ceilings grow with B)
    assert all(rows[B][2][0] <= rows[32][2][0] for B in (1, 13, 20, 26)), "ceiling is not monotone in B on the sample"
    for B in range(1, 33):
        kc = rhin_cutoff(B)
        u, _ = ceiling(B, kc, upper_records(kc))
        assert u <= SIEVE_BOUND, (B, u)
    assert rows[33][2][0] > SIEVE_BOUND, "B = 33 should need a larger sieve (else the stated frontier is wrong)"
    # the extended run: B = 33..39 inside it, B = 40 outside it (the frontier is sharp on both sides)
    need = {}
    for B in range(33, 49):
        kc = rhin_cutoff(B)
        need[B] = ceiling(B, kc, upper_records(kc))
    assert all(need[B][0] <= EXTENDED_SIEVE_BOUND for B in range(33, 40)), need
    assert need[39][0] == EXTENDED_SIEVE_BOUND and need[40][0] > EXTENDED_SIEVE_BOUND, (need[39], need[40])
    assert all(need[B][0] <= need[B + 1][0] for B in range(33, 48)), "ceiling is not monotone in B on 33..48"
    print("\n  B   sieve bound needed (= u_max)        at k      log2")
    for B in (33, 34, 39, 40, 44, 45, 46, 47, 48):
        u, k = need[B]
        print(f"{B:3d} {u:28,d} {k:15,d} {float(D(u).ln() / LN2):8.2f}")
    print(f"\nPASS: for every B <= 32, u_max(B) <= {SIEVE_BOUND:,} (the range sieve_B32.c checks exactly by default);")
    print(f"      for every B <= 39, u_max(B) <= {EXTENDED_SIEVE_BOUND:,} (the recorded 6-minute run); B = 40 needs {need[40][0]:,}.")
    print("      B = 13 reproduces the companion ceiling u_max = 31,623 (sharp cutoff 165,103; the paper's 165,412 is valid); cutoffs are sharp at k_R - 1.")


if __name__ == "__main__":
    main()
