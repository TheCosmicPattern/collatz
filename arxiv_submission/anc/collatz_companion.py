#!/usr/bin/env python3
"""When Remainders Are Retained: Structure and Descent in the 3x+1 Process -- the companion computations, in one file.
TheCosmicPattern, November 20, 2026.

The default audit checks finite cases. Larger recorded runs have separate commands below.

  python3 collatz_companion.py                    the audit (integer and rational checks, numerical estimates and recorded comparisons)
  python3 collatz_companion.py paper.html [paper.pdf]   also check selected HTML passages and PDF text (PDF needs pdftotext)
  python3 collatz_companion.py --sweep D [S s]    17 <= D <= 39, C compiler, optional OpenMP. Stripe s of S uses 0 <= s < S.
           For the full range run without stripes or collect every stripe once.
           Count shared crossings once, add the later counts and lifts, and take the greatest length.
  python3 collatz_companion.py --longest J        longest first crossing among the integers below 2^j, j <= J (Figure 7(a), blue)
  python3 collatz_companion.py --bend N [j]       greatest c/x0 among starts 2^j <= x0 < 2^N (Appendix, the run in ratio)
  python3 collatz_companion.py --returns X        every start 3 <= x0 < X, every time: where the trajectory is at or above its start under positive mass
  python3 collatz_companion.py --limits           lengths settled by a sweep to 2^40, log_2 3 in fixed point (200 binary places)
  python3 collatz_companion.py --margin LO HI     least descent (and least 3 mu x0 / k 3^k) by octave 2^LO .. 2^HI (Appendix C)
  python3 collatz_companion.py --coupled H [LO c] every start below 2^H that sets a record for c = K 3^k / 3 mu, the barycenter of its own record, and by
                                                  octave the least x0/c, the greatest K and its parts before and after the last binary digit of the start,
                                                  the greatest 3^k/mu (Appendix C); LO c resumes at the octave 2^LO from the record value c printed last
  python3 collatz_companion.py --words L          every first-crossing vector to length L with its least start: the three inequalities of Appendix C
  python3 collatz_companion.py --family q H       3x + q: the starts prime to q below 2^H that do not land below themselves at a first crossing with k >= 2
  python3 collatz_companion.py --tails H [LO]     for each octave 2^LO .. 2^H, the number of starts 3 mod 4 whose first crossing has each length (Appendix C,
                                                  the count past the digits; Appendix A, the longest first crossing)
  python3 collatz_companion.py --records H        every start below 2^H that sets a record for tau, with (m, k) and where it lands (Appendix C)
  python3 collatz_companion.py --weighted H       greatest K (the odd steps counted by where the ratio stands) by octave below 2^H (Appendix C)
  python3 collatz_companion.py --relations        compare the specified columns and populations in Empirical Observation C.2
  python3 collatz_companion.py --sources DIR      write the embedded C and Python sources to DIR

What each part establishes
  audit    Propositions 1-11, Lemmas 1-9 and identities (1)-(8) on all vectors to the stated lengths and starts of both signs (Lemma 2 as one
           start of the class with its arrival and descent; Proposition 10 as the ways to write qC = a mu + b W); Appendix C (Proposition 10 as three points Delta/mu < u/W < v/M with the starts of 3x + q as the fractions p/q between them, the sum of c/W, the count
           past the digits while m <= h and the inequality that would settle (S), the count K = 3 x0 (P - 1), P as a product over the odd runs and K < 3B, both faces of that count as two parts of one sum, the even runs and K-bar < B + 1, a failure with at least 47 odd runs (weight tied to height), the ternary columns of the arrival, the line as a rotation, the record starts
           for c and for the length, the two ends of a failure, the three starts with 3 mu x0 <= k 3^k, the three inequalities on every first crossing to
           length 24, 1100 in 3x + q with the count that proves it, the 13 failures of 3x + 5, the rational starts, every vector to length 18); the sweep of
           |x| <= 2^29 class by class; the limits 17,087,915 / 10,444,047 from 2^40 (Denjoy-Koksma); the partial quotients of log_2 3 (294, greatest 964);
           the comparison (a+2)k^2 <= 2 x0 and its 27 exceptions; the negative staircase; the ratio form on both faces.
  sweep    every 2 < x0 < 2^40 lands below itself at its first crossing; negative starts return only on the cycles of -1, -5, -17.
           Recorded run, D = 39 in two stripes. The old counts each include the same 790 crossings through
           length 16. They give 203601458 + 204834143 - 790 = 408434811 distinct first-crossing words.
             stripe 0 of 2: first crossings 2<=m<=39: 203601458  positive lifts followed: 3575778408  longest first crossing: 550  all descend
             stripe 1 of 2: first crossings 2<=m<=39: 204834143  positive lifts followed: 3647293316  longest first crossing: 547  all descend
             RETURN -1, RETURN -5, RETURN -17
  longest  recorded: 2^5: 59, 2^10: 81, 2^14: 105, 2^16: 135, 2^19: 173, 2^20: 183, 2^21: 224, 2^23: 246, 2^24: 287, 2^25: 298,
           2^26: 376, 2^28: 395, 2^31: 433; from --tails 36, 2^32: 447 and 2^34: 547 (the starts 12235060455 and 14500812391, k = 345);
           from the sweep, 2^40: 550.
  bend     recorded, greatest c/x0 in the octave from 2^j (x0, m): 6: 0.2522 (79, 8); 8: 0.0922 (495, 27); 10: 0.0214 (1147, 8);
           12: 0.0444 (4591, 65); 16: 2.90e-3 (71451, 65); 20: 3.30e-4 (1303879, 65); 24: 4.39e-5 (17288687, 149);
           28: 3.50e-6 (283141439, 233); 30: 9.68e-7 (1236025671, 149).
  returns  recorded, X = 2^30: 593 cases, L/k = 8/5: 5, 27/17: 50, 46/29: 231, 54/34: 2, 65/41: 244, 73/46: 56, 92/58: 5; greatest start 4614;
           first-crossing failures: 0.
  margin   recorded, octaves 2^24 and 2^28: least descent 156792 at 16803695 and 1928155 at 371871359 (least 3 mu x0 / k 3^k: 4222.31 at 28290175
           and 29073.12 at 371871359).
  coupled  recorded, H = 36 (in three pieces: 34; 35 34 2103.203389852878; 36 35 6670.813828853147): 36 records for c after the start 1:
           7, 11, 27, 39, 47, 63, 251, 3431, 4575, 4591, 20327, 27367, 32027, 40655, 42703, 141639, 328351, 2257343, 12147679, 13478651, 14753179,
           17288687, 25857383, 28193919, 28290175, 34476511, 98106619, 206143771, 247729151, 604499583, 1858373695, 5671771675, 6250517663,
           12356466735, 17793716335, 33980539439 (m/k = 485/306, K = 20.468, c = 6670.814).  Greatest K 43.7271 at 63117627879 (k = 133), of which
           8.8667 before the last binary digit; greatest part before it 16.8753, after it 34.8604; greatest 3^k/mu 977.74 (at 33980539439).
           Least x0/c by octave: 2^5 1.4018 at 47; 2^8 10.8479 at 495; 2^12 22.4989 at 4591; 2^16 345.1608 at 71451; 2^20 3033.6606 at 1303879;
           2^24 22753.8556 at 17288687; 2^28 285834.8432 at 283141439; 2^32 3069629.1031 at 6250517663; 2^35 21946852.2561 at 40797820231.
           Starts with K >= t in the octave from 2^35: t = 10: 66872567; 20: 249987; 30: 909; the count falls by 0.571 for each unit of K.
  words    recorded, L = 40: 1228671536 first crossings, 1228671534 with k >= 2; on these 1 <= Delta < mu always; (I1), (I2), (I3) never violated;
           (I3) with equality at u = 3 only; (I3) agrees everywhere with W Delta/mu > 2 floor(Z/M); least mu u / C = 2.0199 at u = 39 (m = 8).
  tails    recorded, H = 36 (34; 35 34; 36 35).  With U(m) the share of vectors of length m not yet crossed (exact, in the audit) and
           Tail(h, m) the starts below 2^h whose first crossing is longer than m: Tail(h, m) = 2^h U(m) exactly for m <= h; for 28 <= h <= 36
           Tail/(2^h U) is 1.000 to 1.001 at m = 3h, 0.981 to 1.011 at m = 5h, 0.993 to 1.091 at m = 8h; greatest anywhere 26.04 at h = 35,
           m = 536 (6 starts where 0.23 are expected); Tail(h, m) <= m 2^h U(m) for all 8 <= h <= 36 and m > h.
  family   recorded, q = 5, H = 32: 13 starts: 3, 7, 11, 19, 23, 71, 99, 103, 123, 171, 187, 259, 347 (171: m/k = 485/306, lands on 347).
           q = 7, 11, 13, H = 28: 9, 17, 33 starts, the least on 1100: 5, 1, 7.
  records  recorded, H = 32: 22 starts above 2: 3, 7, 27, 703, 10087, 35655, 270271, 362343, 381727, 626331, 1027431, 1126015, 8088063,
           13421671, 20638335, 26716671, 56924955, 63728127, 217740015, 1200991791, 1827397567, 2788008987 (m = 447, k = 282, lands on 2710690535).
  weighted recorded, H = 29, octaves 2^20, 2^24, 2^28: 25.7631 at 1220095, 28.7902 at 23245403, 31.7253 at 289755227.
  relations  The first-crossing sample gives 5 relations among 22 outputs, 10 among 20 scaled, 18 among 41 bits and 2 quadratic relations.
             Try 11001 from 19. Two odd steps, W < 2M and 0 <= Delta < mu all hold, yet 1100 already crossed.
Standing: (S) for every x0 > 2 is equivalent to the conjecture at its minimal counterexample (Corollary); everything above is proved or computed as stated.
"""
import re, sys, html
from fractions import Fraction as F
from itertools import combinations, product
from decimal import Decimal as D, getcontext
from pathlib import Path
import os, subprocess, tempfile

if not __debug__:
    sys.exit("Run without -O: this audit requires assertions.")

SWEEP_C = r"""/* Sweep of |x| <= 2^(D+1) for the accelerated 3x+1 map T, in exact integers (unsigned/signed 128-bit).
   Classes of starts are grown one step at a time and kept while no prefix has positive mass (2^a > 3^b).
   A class that reaches positive mass at length a <= D is a first crossing: its least start u must arrive at v < u
   (then every start u + 2^a q does), except the class of 1 (the cycle {1, 2}).
   At length D each kept class is followed on both lifts below 2^(D+1) to its first positive mass: assert x < x0.
   Negative side: starts u - q 2^D, q = 1, 2, are followed until they pass their start; returns to the start are printed.
   Build: cc -O2 sweep.c -o sweep (add -fopenmp when supported).
   Run ./sweep D [S s]. Collect all stripe indices 0 through S-1 exactly once.
   Only later crossings and lifts add. Keep one copy of the shared count. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include "need_table.h"
typedef unsigned __int128 u128; typedef __int128 i128;
typedef struct { uint64_t u, v, M; int b; } node;
static int D;
static uint64_t fc_count, lifts; static int longest; static int fail;
#pragma omp threadprivate(fc_count, lifts, longest, fail)
static void leaf(uint64_t u, uint64_t v, uint64_t M, int b) {
    for (int q = 0; q < 2; q++) {                       /* positive lifts */
        u128 x0 = (u128)u + ((u128)q << D), x = (u128)v + (u128)q * M; int a = D, bb = b;
        while (a < NEED[bb]) {
            if (x & 1) { x = x + (x >> 1) + 1; bb++; } else x >>= 1;
            a++;
            if (bb >= 6000 || (x >> 124)) { fprintf(stderr, "range guard\n"); exit(2); }
        }
        if (!(x < x0)) { fail = 1; printf("FAIL positive %llu q=%d\n", (unsigned long long)u, q); }
        if (a > longest) longest = a; lifts++;
    }
    for (int q = 1; q <= 2; q++) {                      /* negative lifts */
        i128 x0 = (i128)u - ((i128)q << D), x = (i128)v - (i128)q * (i128)M; long it = 0;
        while (x < x0) {
            if (x & 1) x = (3 * x + 1) / 2; else x = x / 2;
            if (++it > 100000 || x < -((i128)1 << 124)) { fprintf(stderr, "range guard (neg)\n"); exit(2); }
        }
        if (x == x0) printf("RETURN %lld\n", (long long)x0);
    }
}
static void grow(uint64_t u, uint64_t v, uint64_t M, int b, int a) {   /* kept class of length a: 3^b = M > 2^a */
    if (a == D) { leaf(u, v, M, b); return; }
    uint64_t W = (uint64_t)1 << a; int d = (int)(v & 1);
    uint64_t ue = u + (d ? W : 0), ve = (v + (d ? M : 0)) >> 1;
    if (NEED[b] > a + 1) grow(ue, ve, M, b, a + 1);                     /* still 2^(a+1) < 3^b */
    else { fc_count++; if (!(ve < ue) && !(a + 1 == 2 && ue == 1 && ve == 1)) { fail = 1; printf("FAIL class %llu\n", (unsigned long long)ue); } }
    uint64_t y = v + (d ? 0 : M);
    grow(u + (d ? 0 : W), y + (y >> 1) + 1, 3 * M, b + 1, a + 1);
}
static node *roots; static long nroots;
static void collect(uint64_t u, uint64_t v, uint64_t M, int b, int a, int P) {
    if (a == P) { roots[nroots++] = (node){u, v, M, b}; return; }
    uint64_t W = (uint64_t)1 << a; int d = (int)(v & 1);
    uint64_t ue = u + (d ? W : 0), ve = (v + (d ? M : 0)) >> 1;
    if (NEED[b] > a + 1) collect(ue, ve, M, b, a + 1, P);
    else { fc_count++; if (!(ve < ue) && !(a + 1 == 2 && ue == 1 && ve == 1)) { fail = 1; printf("FAIL class %llu\n", (unsigned long long)ue); } }
    uint64_t y = v + (d ? 0 : M);
    collect(u + (d ? 0 : W), y + (y >> 1) + 1, 3 * M, b + 1, a + 1, P);
}
static int number(const char *s, int limit) {
    if (!*s) return -1;
    int value = 0;
    for (; *s; ++s) {
        if (*s < '0' || *s > '9') return -1;
        value = 10*value + (*s-'0');
        if (value > limit) return -1;
    }
    return value;
}
int main(int argc, char **argv) {
    int P = 16;
    if (argc != 1 && argc != 2 && argc != 4) {
        fprintf(stderr, "usage: sweep D [S s]\n"); return 2;
    }
    D = argc > 1 ? number(argv[1],39) : 28;
    int S = argc == 4 ? number(argv[2],1<<P) : 1;
    int sidx = argc == 4 ? number(argv[3],1<<P) : 0;
    if (D < P + 1 || D > 39) { fprintf(stderr, "D out of range\n"); return 2; }
    roots = malloc(sizeof(node) * ((size_t)1 << P));
    if (!roots) return 2;
    collect(1, 2, 3, 1, 1, P);
    /* Every stripe visits the same short prefixes. Only the surviving
       roots split. An empty stripe once reported success with no lifts. */
    if (S < 1 || S > nroots || sidx < 0 || sidx >= S) {
        fprintf(stderr, "require 1 <= S <= %ld and 0 <= s < S\n", nroots); return 2;
    }
    uint64_t shared = fc_count, fc = 0, lf = 0;
    int lg = 0, failed = fail;
    #pragma omp parallel for schedule(dynamic, 8) reduction(+:fc, lf) reduction(max:lg) reduction(|:failed)
    for (long i = 0; i < nroots; i++) {
        if (i % S != sidx) continue;
        fc_count = 0; lifts = 0; longest = 0; fail = 0;
        grow(roots[i].u, roots[i].v, roots[i].M, roots[i].b, P);
        fc += fc_count; lf += lifts; failed |= fail;
        if (longest > lg) lg = longest;
    }
    printf("D=%d  shared first crossings through %d: %llu\n", D, P, (unsigned long long)shared);
    if (S > 1) printf("partial stripe %d of %d: ", sidx, S);
    else printf("range |x| <= 2^%d: ", D+1);
    printf("later first crossings through %d: %llu  positive lifts followed: %llu  longest lift crossing: %d  %s\n",
           D, (unsigned long long)fc, (unsigned long long)lf, lg,
           failed ? "FAILURES" : "checked lifts descend");
    free(roots);
    return failed;
}
"""
LONGEST_C = r"""/* Longest first crossing (coefficient stopping time) among the positive integers of each binary length, by direct iteration.
   Build: gcc -O2 -fopenmp longest.c -o longest ; run: ./longest J   (integers below 2^J) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include "need_table.h"
int main(int argc, char **argv) {
    int J = argc > 1 ? atoi(argv[1]) : 28; int best[64] = {0};
    #pragma omp parallel
    { int loc[64] = {0};
      #pragma omp for schedule(dynamic, 1 << 16)
      for (uint64_t x0 = 3; x0 < ((uint64_t)1 << J); x0 += 2) {
          unsigned __int128 x = x0; int a = 0, b = 0;
          do { if (x & 1) { x = x + (x >> 1) + 1; b++; } else x >>= 1; a++; } while (a < NEED[b]);
          int len = 64 - __builtin_clzll(x0);
          if (a > loc[len]) loc[len] = a;
      }
      #pragma omp critical
      for (int i = 0; i < 64; i++) if (loc[i] > best[i]) best[i] = loc[i];
    }
    int run = 2;
    for (int j = 2; j <= J; j++) { if (best[j] > run) run = best[j]; printf("%d %d\n", j, run); }
    return 0;
}
"""
BEND_C = r"""// bend.c: for every start 48 <= x0 < 2^N, the multiplicative deviation of its first crossing against what a failure needs.
// Crossing detection is exact in integers via NEED[k] = bit_length(3^k); s and need are computed only for display ratios.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include "need_table.h"
int main(int argc, char **argv) {
    int N = argc > 1 ? atoi(argv[1]) : 30;
    const long double L2 = logl(2.0L), L3 = logl(3.0L);
    unsigned long long lo = argc > 2 ? 1ULL << atoi(argv[2]) : 48, hi = 1ULL << N;
    long double gr = 0, gc = 0; unsigned long long ar = 0, ac = 0; int mr = 0, mc = 0;
    #pragma omp parallel
    {
        long double br = 0, bc = 0; unsigned long long xr = 0, xc = 0; int m_r = 0, m_c = 0;
        #pragma omp for schedule(dynamic, 1 << 16)
        for (unsigned long long x0 = lo; x0 < hi; x0++) {
            unsigned __int128 x = x0; int m = 0, k = 0; long double s = 0;
            do {
                if (x & 1) { s += log1pl(1.0L / (3.0L * (long double)x)); x = (3 * x + 1) >> 1; k++; if (k >= 6000) { fprintf(stderr, "range guard\n"); exit(2); } }
                else x >>= 1;
                m++;
            } while (m < NEED[k]);
            if (!k) continue;
            long double need = m * L2 - k * L3;
            long double r = s / need, c = expm1l(s) / expm1l(need);
            if (r > br) { br = r; xr = x0; m_r = m; }
            if (c > bc) { bc = c; xc = x0; m_c = m; }
        }
        #pragma omp critical
        { if (br > gr) { gr = br; ar = xr; mr = m_r; } if (bc > gc) { gc = bc; ac = xc; mc = m_c; } }
    }
    printf("N=%d  greatest s/need = %.6Lf at x0=%llu (m=%d);  greatest c/x0 = %.4Le at x0=%llu (m=%d)\n", N, gr, ar, mr, gc, ac, mc);
    return 0;
}
"""
RETURNS_C = r"""// census2.c: by starts. For each 3 <= x < X follow T to 1; at every time L with 2^L > 3^k and 2^L > x, is T^L(x) >= x?
// Tally by (L, k). Also the first-crossing time is flagged. Exact integer comparison via NEED[k] = bit_length(3^k).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include "need_table.h"
int main(int argc, char **argv) {
    uint64_t X = argc > 1 ? strtoull(argv[1], 0, 10) : 1000000;
    static uint64_t tally[2000][3]; static uint64_t maxx[2000], minx[2000]; static int kk[2000];
    uint64_t first_fail = 0;
    #pragma omp parallel for schedule(dynamic, 65536) reduction(+:first_fail)
    for (uint64_t x0 = 3; x0 < X; x0++) {
        unsigned __int128 x = x0; int L = 0, k = 0, crossed = 0; int xb = 64 - __builtin_clzll(x0);   // 2^xb > x0
        while (x != 1) {
            if (x & 1) { x = (3 * x + 1) >> 1; k++; if (k >= 6000) { fprintf(stderr, "range guard\n"); exit(2); } } else x >>= 1;
            L++;
            int pos = (L >= NEED[k]);
            if (pos && !crossed) { crossed = 1; if (x >= x0) first_fail++; }
            if (pos && L >= xb && x >= x0) {
                if (L < 2000) {
                    #pragma omp critical
                    { if (!tally[L][0] || x0 < minx[L]) minx[L] = x0; tally[L][0]++; if (x0 > maxx[L]) maxx[L] = x0; kk[L] = k; }
                }
            }
        }
    }
    printf("starts 3..%llu; first-crossing failures: %llu\n", (unsigned long long)X - 1, (unsigned long long)first_fail);
    for (int L = 0; L < 2000; L++) if (tally[L][0]) printf("L=%d k=%d  failing starts: %llu  least %llu greatest %llu\n", L, kk[L], (unsigned long long)tally[L][0], (unsigned long long)minx[L], (unsigned long long)maxx[L]);
    return 0;
}
"""
LIMITS_PY = r'''#!/usr/bin/env python3
"""Lengths settled by a sweep of |x| <= X = 2^40, rigorously, with log_2 3 in fixed point (200 fractional bits, bracketed below and above).
Positive side, length L, k = greatest with 3^k < 2^L, delta = L - k*beta in (0, 1):  mu/3^k = 2^delta - 1 >= delta*ln2, mu/2^L = 1 - 2^-delta >= delta*ln2*(1 - delta*ln2/2).
  descent  (Proposition 8(ii)):  x_0 >= X > k 3^k / 3 mu      <=  3*X*delta*ln2 > k
  no cycle (Proposition 6)    :  3 X (2^L - 3^k) >= k 2^L      <=  3*X*delta*ln2*(1 - delta*ln2/2) >= k
Negative side, k' = k + 1, delta' = k'*beta - L in (0, 1), n = L - k' even steps:  (3^k' - 2^L)/3^k' = 1 - 2^-delta'
  no cycle (Proposition 6)    :  X (3^k' - 2^L) > n 3^k'       <=  X*delta'*ln2*(1 - delta'*ln2/2) > n"""
import sys
from decimal import Decimal as Dc, getcontext
getcontext().prec = 120
F = 200
beta = Dc(3).ln() / Dc(2).ln()
B_lo = int(beta * (1 << F)); B_hi = B_lo + 1                  # B_lo/2^F <= beta < B_hi/2^F
getcontext().prec = 140
assert int((Dc(3).ln() / Dc(2).ln()) * (1 << F)) == B_lo       # the same at a higher precision
LN2 = int(Dc(2).ln() * (1 << F)) - 1                           # a lower bound of ln 2 in fixed point
getcontext().prec = 28
X = 1 << 40
ONE = 1 << F
def run(LMAX):
    first_des = first_pos = first_neg = None
    kB_lo = kB_hi = 0; k = 0
    for L in range(1, LMAX + 1):
        LF = L << F
        while kB_hi + B_hi < LF:                               # (k+1)*beta < L certainly
            k += 1; kB_lo += B_lo; kB_hi += B_hi
        # k is now the greatest with 3^k < 2^L unless (k+1)*beta lies within 2^-F*k of L, which the assert below excludes
        assert kB_lo + B_lo > LF
        d = LF - kB_hi                                         # lower bound of delta * 2^F
        dl = (d * LN2) >> F                                    # lower bound of delta*ln2 * 2^F
        if first_des is None and not (3 * X * dl > (k << F)): first_des = L
        if first_pos is None and not (3 * X * (dl - ((dl * dl) >> (F + 1)) - 1) >= (k << F)): first_pos = L
        d2 = (kB_lo + B_lo) - LF                               # lower bound of delta' * 2^F
        dl2 = (d2 * LN2) >> F
        if first_neg is None and not ((X * (dl2 - ((dl2 * dl2) >> (F + 1)) - 1) > ((L - k - 1) << F)) or ((2 * X + 1) * (dl2 - ((dl2 * dl2) >> (F + 1))) > ((L - k - 1) << F))): first_neg = L
        if first_des and first_pos and first_neg: break
    return first_des, first_pos, first_neg
if __name__ == "__main__":
    import time; t = time.time()
    print("first length not settled (descent, positive cycle, negative cycle):", run(int(sys.argv[1]) if len(sys.argv) > 1 else 17_200_000), round(time.time() - t, 1), "s")
'''
MARGIN_C = r"""// per octave of the start: least true margin  theta*ln2 / ln P  (a failure has margin <= 1), least count margins, least descent
#include <stdio.h>
#include <math.h>
#include <stdlib.h>
typedef unsigned __int128 u128;
int main(int argc, char **argv) {
    int lo = atoi(argv[1]), hi = atoi(argv[2]);
    long double LG = log2l(3.0L), LN2 = logl(2.0L);
    for (int b = lo; b < hi; b++) {
        long double best = 1e30L, bestc = 1e30L; unsigned long long at = 0, atc = 0, mind = ~0ULL, atd = 0; int bm = 0, bk = 0;
        for (unsigned long long x0 = (1ULL << b) | 1; x0 < (2ULL << b); x0 += 2) {
            u128 x = x0; int m = 0, k = 0; long double lp = 0, th;
            for (;;) {
                if (x & 1) { lp += log1pl(1.0L / (3.0L * (long double)x)); x = (3 * x + 1) >> 1; k++; } else x >>= 1;
                m++; th = m - k * LG;
                if (th > 0) break;
            }
            if (k < 2) continue;
            long double mg = th * LN2 / lp, mc = 3.0L * (powl(2.0L, th) - 1.0L) * x0 / k;
            if (mg < best) { best = mg; at = x0; bm = m; bk = k; }
            if (mc < bestc) { bestc = mc; atc = x0; }
            unsigned long long d = x0 - (unsigned long long)x;
            if (d < mind) { mind = d; atd = x0; }
        }
        printf("2^%d: least margin %.3Lf at %llu (%d/%d); least count margin %.2Lf at %llu; least descent %llu at %llu\n", b, best, at, bm, bk, bestc, atc, mind, atd);
        fflush(stdout);
    }
}
"""
RECORDS_C = r"""/* Starts that set a record for the coefficient stopping time tau (first j with 2^j > 3^k), and where each lands.
   usage: records H   -> every record among 3 <= x < 2^H.  Exact: 128-bit iterates, crossing test j >= bitlen(3^k). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include "need_table.h"
typedef unsigned __int128 u128;
int main(int argc, char **argv) {
    int H = argc > 1 ? atoi(argv[1]) : 30;
    uint64_t lim = 1ULL << H;
    int best = 0;
    for (uint64_t x0 = 3; x0 < lim; x0 += 4) {          /* x = 0, 1, 2 mod 4 cross within two steps */
        u128 x = x0; int j = 0, k = 0;
        do {
            if (x & 1) { x = (3 * x + 1) >> 1; k++; } else x >>= 1;
            j++;
        } while (j < NEED[k] && j <= best);
        if (j > best) {                                   /* crossed later than every start before it, or not yet: a new record */
            while (j < NEED[k]) { if (x & 1) { x = (3 * x + 1) >> 1; k++; } else x >>= 1; j++; if (k > 5990) { printf("overflow\n"); return 1; } }
            best = j;
            printf("%llu %d %d %llu\n", (unsigned long long)x0, j, k, (unsigned long long)x);
            fflush(stdout);
        }
    }
    return 0;
}
"""
WEIGHTED_C = r"""/* The odd steps counted by situation: K = sum over the odd steps before the first crossing of 2^j/3^o(j)  (= 3C/3^k).
   usage: weighted H  -> for each octave [2^j, 2^(j+1)), j < H: the greatest K, the start that has it and its k.
   Iterates exact in 128 bits; K in long double (about 18 digits). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include "need_table.h"
typedef unsigned __int128 u128;
int main(int argc, char **argv) {
    int H = argc > 1 ? atoi(argv[1]) : 24;
    for (int oct = 2; oct < H; oct++) {
        long double best = 0; uint64_t at = 0; int bk = 0;
        uint64_t lo = 1ULL << oct, hi = 2ULL << oct;
        #pragma omp parallel
        {
            long double tb = 0; uint64_t ta = 0; int tk = 0;
            #pragma omp for schedule(dynamic, 1 << 16) nowait
            for (uint64_t x0 = lo + 3; x0 < hi; x0 += 4) {
                u128 x = x0; int j = 0, k = 0; long double R = 1.0L, K = 0.0L;
                do {
                    if (x & 1) { K += R; R = R * 2.0L / 3.0L; x = (3 * x + 1) >> 1; k++; } else { R *= 2.0L; x >>= 1; }
                    j++;
                } while (j < NEED[k]);
                if (K > tb) { tb = K; ta = x0; tk = k; }
            }
            #pragma omp critical
            if (tb > best || (tb == best && ta < at)) { best = tb; at = ta; bk = tk; }
        }
        printf("%d %.4Lf %llu %d\n", oct, best, (unsigned long long)at, bk); fflush(stdout);
    }
    return 0;
}
"""
COUPLED_C = r"""/* One record, three readings.  For every start x0 = 3 mod 4 below 2^H, at its own first crossing (length m, k odd steps):
     K    = sum over the odd steps of 2^j/3^o(j)        (= 3C/3^k = 3 x0 (P - 1), each odd step counted as x0 P_j / x_j)
     c    = K 3^k / (3 mu)                                the barycenter of that record; the start lands below itself iff x0 > c
     Kpre = the part of K from the places below the binary length of x0, Kpost = K - Kpre
   Prints  (i) every start that sets a record for c, in order;
           (ii) for each octave [2^j, 2^(j+1)): least x0/c, greatest K, greatest Kpost, greatest Kpre, greatest 3^k/mu, and the count of starts by whole part of K.
   Iterates exact in 128 bits.  K in long double; mu/3^k from an exact table (murel_table.h).  usage: coupled H [Hlo] */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include "need_table.h"
#include "murel_table.h"
typedef unsigned __int128 u128;
#define BLK (1u << 20)
typedef struct { long double v; uint64_t at; int k, m; long double K; } best_t;
static long double cc[BLK], KK[BLK]; static int kk[BLK], mm[BLK];
static long double Kpre[BLK];
int main(int argc, char **argv) {
    int H = argc > 1 ? atoi(argv[1]) : 24, Hlo = argc > 2 ? atoi(argv[2]) : 2;
    long double crec = argc > 3 ? strtold(argv[3], 0) : 1.0L;        /* c of the start 1 is 1 */
    for (int oct = Hlo; oct < H; oct++) {
        uint64_t lo = 1ULL << oct, hi = 2ULL << oct; int h = oct + 1;
        best_t lm = {1e300L, 0, 0, 0, 0}, gK = {0, 0, 0, 0, 0}, gpost = {0, 0, 0, 0, 0}, gpre = {0, 0, 0, 0, 0}, gline = {0, 0, 0, 0, 0};
        uint64_t hist[64]; memset(hist, 0, sizeof hist);
        for (uint64_t base = lo; base < hi; base += 4ULL * BLK) {
            uint64_t cnt = (hi - base) / 4; if (cnt > BLK) cnt = BLK;
            #pragma omp parallel for schedule(dynamic, 4096)
            for (uint64_t i = 0; i < cnt; i++) {
                uint64_t x0 = base + 3 + 4 * i;
                u128 x = x0; int j = 0, k = 0; long double R = 1.0L, K = 0.0L, pre = -1.0L;
                do {
                    if (j == h) pre = K;
                    if (x & 1) { K += R; R = R * 2.0L / 3.0L; x = (3 * x + 1) >> 1; k++; } else { R *= 2.0L; x >>= 1; }
                    j++;
                } while (j < NEED[k]);
                if (pre < 0) pre = K;
                KK[i] = K; kk[i] = k; mm[i] = j; Kpre[i] = pre; cc[i] = K / (3.0L * MUREL[k]);
            }
            for (uint64_t i = 0; i < cnt; i++) {
                uint64_t x0 = base + 3 + 4 * i; long double c = cc[i], K = KK[i];
                if (c > crec) { crec = c; printf("R %llu %d %d %.6Lf %.6Lf %.6Lf\n", (unsigned long long)x0, mm[i], kk[i], K, c, (long double)x0 / c); }
                long double mg = (long double)x0 / c;
                if (mg < lm.v) { lm.v = mg; lm.at = x0; lm.k = kk[i]; lm.m = mm[i]; lm.K = K; }
                if (K > gK.v) { gK.v = K; gK.at = x0; gK.k = kk[i]; gK.m = mm[i]; gK.K = Kpre[i]; }
                long double po = K - Kpre[i];
                if (po > gpost.v) { gpost.v = po; gpost.at = x0; gpost.k = kk[i]; gpost.m = mm[i]; gpost.K = K; }
                if (Kpre[i] > gpre.v) { gpre.v = Kpre[i]; gpre.at = x0; gpre.k = kk[i]; gpre.m = mm[i]; gpre.K = K; }
                long double ln = 1.0L / MUREL[kk[i]];
                if (ln > gline.v) { gline.v = ln; gline.at = x0; gline.k = kk[i]; gline.m = mm[i]; gline.K = K; }
                int b = (int)K; if (b > 63) b = 63; hist[b]++;
            }
        }
        printf("O %d margin %.4Lf at %llu m %d k %d K %.4Lf | K %.4Lf at %llu k %d pre %.4Lf | post %.4Lf at %llu K %.4Lf | pre %.4Lf at %llu K %.4Lf | line %.2Lf at %llu k %d K %.4Lf\n",
               oct, lm.v, (unsigned long long)lm.at, lm.m, lm.k, lm.K, gK.v, (unsigned long long)gK.at, gK.k, gK.K,
               gpost.v, (unsigned long long)gpost.at, gpost.K, gpre.v, (unsigned long long)gpre.at, gpre.K,
               gline.v, (unsigned long long)gline.at, gline.k, gline.K);
        printf("H %d", oct); for (int b = 0; b < 64; b++) if (hist[b]) printf(" %d:%llu", b, (unsigned long long)hist[b]); printf("\n");
        fflush(stdout);
    }
    fprintf(stderr, "crec %.12Lf\n", crec);
    return 0;
}
"""
FCWORDS_C = r"""/* Every first-crossing vector of length m <= L (first prefix with 2^m > 3^k), by depth-first search on the prefixes,
   each with its least start u, arrival v, offset C, dual Z = C + mu.  On each with k >= 2 the three inequalities of Appendix C:
     (I1) u >= (C - W)/mu + n        (I2) 3 Delta + 1 >= 2 floor(C/W)        (I3) u - floor(C/mu) - 1 >= 2 floor(Z/M)
   and (I3) in the form  W Delta / mu > 2 floor(Z/M)  (the start counted from its barycenter against twice the whole part of K-bar).
   usage: fcwords L */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128; typedef __int128 i128;
static int L;
static uint64_t cnt[80], cnt2[80], bad1, bad2, bad3, bad3b, diff3, nodesc, eq2, eq3;
static uint64_t eq2at[8], eq3at[8]; static long double slack1 = 1e300L; static uint64_t slack1at;
static long double minmargin = 1e300L; static uint64_t minmarginat; static int minm, mink;
static void leaf(int m, int k, u128 u, u128 v, u128 C, u128 M) {
    u128 W = (u128)1 << m, mu = W - M, Z = C + mu; int n = m - k;
    if (W * v != M * u + C) { printf("identity broken\n"); exit(1); }
    cnt[m]++; if (k < 2) return; cnt2[m]++;
    i128 D = (i128)u - (i128)v;
    if (D < 1 || (u128)D >= mu) nodesc++;
    /* (I1): mu u >= C - W + n mu */
    i128 l1 = (i128)(mu * u) - ((i128)C - (i128)W + (i128)n * (i128)mu);
    if (l1 < 0) bad1++;
    long double s1 = (long double)l1 / (long double)mu; if (s1 < slack1) { slack1 = s1; slack1at = (uint64_t)u; }
    i128 l2 = 3 * D + 1 - 2 * (i128)(C / W);
    if (l2 < 0) bad2++; if (l2 == 0) { if (eq2 < 8) eq2at[eq2] = (uint64_t)u; eq2++; }
    i128 l3 = (i128)u - (i128)(C / mu) - 1 - 2 * (i128)(Z / M);
    if (l3 < 0) bad3++; if (l3 == 0) { if (eq3 < 8) eq3at[eq3] = (uint64_t)u; eq3++; }
    int f3 = (i128)(W) * D > (i128)(2 * mu * (Z / M));
    if (!f3) bad3b++; if (f3 != (l3 >= 0)) diff3++;
    long double mg = (long double)(mu * u) / (long double)C; if (mg < minmargin) { minmargin = mg; minmarginat = (uint64_t)u; minm = m; mink = k; }
}
static void dfs(int j, int o, u128 u, u128 v, u128 C, u128 M) {
    for (int r = 0; r < 2; r++) {
        int t = (int)((r ^ (int)(v & 1)) & 1);
        u128 u2 = u + ((u128)t << j), v2 = v + (t ? M : 0);
        u128 C2 = r ? 3 * C + ((u128)1 << j) : C, M2 = r ? 3 * M : M;
        v2 = r ? (3 * v2 + 1) >> 1 : v2 >> 1;
        int j2 = j + 1, o2 = o + r;
        if (((u128)1 << j2) > M2) leaf(j2, o2, u2, v2, C2, M2);
        else if (j2 < L) dfs(j2, o2, u2, v2, C2, M2);
    }
}
int main(int argc, char **argv) {
    L = argc > 1 ? atoi(argv[1]) : 26;
    dfs(0, 0, 0, 0, 0, 1);
    uint64_t tot = 0, tot2 = 0;
    for (int m = 1; m <= L; m++) { tot += cnt[m]; tot2 += cnt2[m]; printf("m %d first crossings %llu  with k>=2 %llu  running %llu %llu\n", m, (unsigned long long)cnt[m], (unsigned long long)cnt2[m], (unsigned long long)tot, (unsigned long long)tot2); }
    printf("total %llu  with k>=2 %llu\n", (unsigned long long)tot, (unsigned long long)tot2);
    printf("not 1 <= Delta < mu: %llu\n", (unsigned long long)nodesc);
    printf("(I1) violated %llu  least slack %.4Lf at u=%llu\n", (unsigned long long)bad1, slack1, (unsigned long long)slack1at);
    printf("(I2) violated %llu  equality %llu at", (unsigned long long)bad2, (unsigned long long)eq2); for (uint64_t i = 0; i < eq2 && i < 8; i++) printf(" %llu", (unsigned long long)eq2at[i]); printf("\n");
    printf("(I3) violated %llu  equality %llu at", (unsigned long long)bad3, (unsigned long long)eq3); for (uint64_t i = 0; i < eq3 && i < 8; i++) printf(" %llu", (unsigned long long)eq3at[i]); printf("\n");
    printf("(I3) as W Delta/mu > 2 floor(Z/M): violated %llu, disagreements with (I3) %llu\n", (unsigned long long)bad3b, (unsigned long long)diff3);
    printf("least mu u / C = %.6Lf at u=%llu (m %d k %d)\n", minmargin, (unsigned long long)minmarginat, minm, mink);
    return 0;
}
"""
FAMILYQ_C = r"""/* The family 3x + q: every odd start below 2^H, prime to q, that does not land below itself at its first crossing
   (first j with 2^j > 3^k) and has k >= 2 there.  Prints start, m, k, arrival.   usage: familyq q H */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include "need_table.h"
typedef unsigned __int128 u128;
static uint64_t gcd64(uint64_t a, uint64_t b) { while (b) { uint64_t t = a % b; a = b; b = t; } return a; }
int main(int argc, char **argv) {
    uint64_t q = argc > 1 ? strtoull(argv[1], 0, 10) : 5; int H = argc > 2 ? atoi(argv[2]) : 24;
    uint64_t lim = 1ULL << H; uint64_t n = 0;
    #pragma omp parallel for schedule(dynamic, 1 << 16) reduction(+:n)
    for (uint64_t x0 = 1; x0 < lim; x0 += 2) {
        u128 x = x0; int j = 0, k = 0;
        do { if (x & 1) { x = (3 * x + q) >> 1; k++; } else x >>= 1; j++; } while (j < NEED[k] && k < 5990);
        if (k >= 5990) { fprintf(stderr, "ERROR: NEED guard k=%d hit at x0=%llu q=%llu\n", k, (unsigned long long)x0, (unsigned long long)q); exit(2); }
        if (k >= 2 && x >= x0 && gcd64(x0, q) == 1) {
            n++;
            #pragma omp critical
            { printf("%llu %d %d %llu\n", (unsigned long long)x0, j, k, (unsigned long long)x); fflush(stdout); }
        }
    }
    fprintf(stderr, "q %llu below 2^%d: %llu\n", (unsigned long long)q, H, (unsigned long long)n);
    return 0;
}
"""
TAILS_C = r"""/* The length of the first crossing, counted: for each octave [2^j, 2^(j+1)), Hlo <= j < H, the number of starts 3 mod 4 with
   first crossing of length m, for every m.  (Starts 0, 1, 2 mod 4 cross within two steps.)   usage: tails H [Hlo]
   Iterates exact in 128 bits. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include "need_table.h"
typedef unsigned __int128 u128;
#define MAXM 4096
int main(int argc, char **argv) {
    int H = argc > 1 ? atoi(argv[1]) : 24, Hlo = argc > 2 ? atoi(argv[2]) : 2;
    for (int oct = Hlo; oct < H; oct++) {
        uint64_t lo = 1ULL << oct, hi = 2ULL << oct;
        static uint64_t hist[MAXM]; memset(hist, 0, sizeof hist);
        #pragma omp parallel
        {
            uint64_t *h = calloc(MAXM, sizeof(uint64_t));
            #pragma omp for schedule(dynamic, 1 << 16) nowait
            for (uint64_t x0 = lo + 3; x0 < hi; x0 += 4) {
                u128 x = x0; int j = 0, k = 0;
                do { if (x & 1) { x = (3 * x + 1) >> 1; k++; } else x >>= 1; j++; } while (j < NEED[k]);
                h[j < MAXM ? j : MAXM - 1]++;
            }
            #pragma omp critical
            for (int m = 0; m < MAXM; m++) hist[m] += h[m];
            free(h);
        }
        for (int m = 0; m < MAXM; m++) if (hist[m]) printf("%d %d %llu\n", oct, m, (unsigned long long)hist[m]);
        fflush(stdout);
    }
    return 0;
}
"""
RELATIONS_PY = r'''#!/usr/bin/env python3
"""Find linear and parity relations on the first-crossing sample and on the union of the three samples."""
import sys
from fractions import Fraction as Fr
from itertools import product
from math import gcd
def Tq(x, q): return (3 * x + q) // 2 if x & 1 else x // 2
def dsum(n, b):
    s = 0
    while n: s += n % b; n //= b
    return s
def dlen(n, b):
    l = 0
    while n: l += 1; n //= b
    return l
def fields(w, q=1):
    L = len(w); W = 1 << L; k = sum(w); M = 3 ** k; mu = W - M
    if mu <= 1: return None
    a = 0; es = []; fs = []; gs = []; C = 0; ns = 0
    for j, r in enumerate(w):
        if not r: continue
        a += 1; Cs = (1 << j) * 3 ** (k - a); C += Cs
        e = (-Cs * pow(M, -1, W)) % W; f = (Cs * pow(W, -1, M)) % M; g = (-Cs * pow(M, -1, mu)) % mu
        es.append(q * e); fs.append(q * f); gs.append(q * g); ns += (e - f < 0)
    E, F, G = sum(es), sum(fs), sum(gs); NW, NM, Nmu = E // W, F // M, G // mu
    u = E - NW * W; v = F - NW * M; D = G - Nmu * mu; Z = q * C + q * mu
    A2 = sum(sum(e % (1 << p) for e in es) >> p for p in range(1, L)); A3 = sum(sum(f % 3 ** p for f in fs) // 3 ** p for p in range(1, k))
    PC2 = sum(bin(e).count("1") for e in es); PC3 = sum(dsum(f, 3) for f in fs)
    # timing: turn of J, window
    ki = 0; tstar = 0; win = 0
    for i in range(L + 1):
        J = (1 << (L - i)) * (v // 3 ** (k - ki)) - 3 ** ki * (u >> i)
        if J <= 0: tstar = i
        win += J == 0
        if i < L: ki += w[i]
    p = 0; s = 0
    for j, r in enumerate(w):
        if r: p ^= 1; s ^= j
    tz = 0
    while tz < L and w[L - 1 - tz] == 0: tz += 1
    small = dict(one=1, L=L, k=k, NW=NW, NM=NM, Nmu=Nmu, short=ns, PC2=PC2, A2=A2, s2u=bin(u).count("1"), PC3=PC3, A3=A3, s3v=dsum(v, 3),
                 len2u=dlen(u, 2), len3v=dlen(v, 3), qCW=(q * C) // W, qCM=(q * C) // M, qZW=Z // W, qZM=Z // M, tstar=tstar, win=win, trail=tz)
    big = dict(u=u, v=v, Delta=u - v, D=D, sumE=E, sumF=F, sumG=G, W_NW=W * NW, M_NM=M * NM, mu_Nmu=mu * Nmu, mu_short=mu * ns * q, qC=q * C, W=W, M=M, mu=mu,
               W_qCW=W * ((q * C) // W), M_qCM=M * ((q * C) // M), Cmodmu=(q * C) % mu, CmodW=(q * C) % W, CmodM=(q * C) % M)
    bits = dict(one=1, **{f"{n}&1": val & 1 for n, val in small.items() if n != "one"}, u1=(u >> 1) & 1, u2=(u >> 2) & 1, v0=v & 1, v1=(v >> 1) & 1, D0=D & 1, D1=(D >> 1) & 1,
                Dl0=(u - v) & 1, Dl1=((u - v) >> 1) & 1, C0=(q * C) & 1, C1=((q * C) >> 1) & 1, p=p, s0=s & 1, s1=(s >> 1) & 1, s2=(s >> 2) & 1, s3=(s >> 3) & 1,
                E0=E & 1, F0=F & 1, G0=G & 1, v3=(v % 3) & 1)
    return small, big, bits
def nullspace(rows, names, mod2=False):
    n = len(names); basis = []          # row-reduced basis of the row space
    piv = []
    for r in rows:
        r = [x & 1 for x in r] if mod2 else [Fr(x) for x in r]
        for b, pc in zip(basis, piv):
            if r[pc]:
                c = r[pc]
                r = [(x ^ y) for x, y in zip(r, b)] if mod2 else [x - c * y for x, y in zip(r, b)]
        pc = next((i for i, x in enumerate(r) if x), None)
        if pc is None: continue
        if not mod2: r = [x / r[pc] for x in r]
        for bi in range(len(basis)):
            if basis[bi][pc]:
                c = basis[bi][pc]
                basis[bi] = [(x ^ y) for x, y in zip(basis[bi], r)] if mod2 else [x - c * y for x, y in zip(basis[bi], r)]
        basis.append(r); piv.append(pc)
        if len(basis) == n: break
    free = [i for i in range(n) if i not in piv]; out = []
    for fcol in free:
        vec = [0] * n if mod2 else [Fr(0)] * n
        vec[fcol] = 1 if mod2 else Fr(1)
        for b, pc in zip(basis, piv):
            if b[fcol]: vec[pc] = b[fcol] if mod2 else -b[fcol]
        if not mod2:
            den = 1
            for x in vec: den = den * x.denominator // gcd(den, x.denominator)
            vec = [int(x * den) for x in vec]
        out.append(vec)
    return out
def show(vec, names, mod2=False):
    t = [(c, nm) for c, nm in zip(vec, names) if c]
    if mod2: return " + ".join(nm for c, nm in t) + " = 0 (mod 2)"
    return " ".join((f"{'+' if c > 0 else '-'} {abs(c) if abs(c) != 1 else ''}{nm}") for c, nm in t) + " = 0"
def holds(vec, row, mod2): 
    s = sum(c * x for c, x in zip(vec, row)); return (s & 1) == 0 if mod2 else s == 0
# ---- populations
def word_of(x, q=1, cap=1000):
    w = []; y = x; W = M = 1
    while W <= M and len(w) < cap: w.append(y & 1); M *= 3 if y & 1 else 1; W *= 2; y = Tq(y, q)
    if W <= M: raise RuntimeError(f"word_of cap={cap} reached before crossing at x={x}, q={q}")
    return tuple(w)
pops = {"leaves": [], "allpos": [], "family": []}
seen = set()
for x in range(3, 1 << 15, 2):
    w = word_of(x)
    if w and x < 1 << len(w) and w not in seen: seen.add(w); pops["leaves"].append(fields(w))
for L in range(2, 14):
    for w in product((0, 1), repeat=L):
        f = fields(w)
        if f: pops["allpos"].append(f)
family_counts = []
for q in (5, 7, 11, 13):
    start = len(pops["family"])
    for x in range(1, 4000, 2):
        if gcd(x, q) != 1: continue
        w = word_of(x, q)
        if w and x < 1 << len(w):
            f = fields(w, q)
            if f:
                # The same start can occur for two different offsets.
                # Compare the computed drop with the actual trajectory.
                y = x
                for b in w:
                    assert y%2 == b
                    y = Tq(y,q)
                assert (f[1]["u"],f[1]["v"]) == (x,y)
                pops["family"].append(f)
    new = pops["family"][start:]
    family_counts.append((q,len(new),sum(row["Delta"] != row["D"] for _,row,_ in new)))
assert family_counts == [(5,221,9),(7,238,8),(11,249,17),(13,253,23)]
print("offset, eligible starts, drops outside the least residue interval:",family_counts)
pops = {k: [f for f in v if f] for k, v in pops.items()}
print({k: len(v) for k, v in pops.items()})
for idx, title, mod2 in ((0, "small integers, relations over Q", False), (1, "scene-scaled integers, relations over Q", False), (2, "parity checks over GF(2)", True)):
    names = list(pops["leaves"][0][idx].keys()); rows = {k: [[f[idx][n] for n in names] for f in v] for k, v in pops.items()}
    nl = nullspace(rows["leaves"], names, mod2); nu = nullspace(rows["leaves"] + rows["allpos"] + rows["family"], names, mod2)
    print(f"\n== {title}: {len(names)} fields; relations on the leaves: {len(nl)}; dimension on the union: {len(nu)}")
    print("   holding on all three samples:")
    for vct in nu: print("     ", show(vct, names, mod2))
    print("   leaf basis vectors that fail on some comparison rows:")
    for vct in nl:
        ha = sum(holds(vct, r, mod2) for r in rows["allpos"]); hf = sum(holds(vct, r, mod2) for r in rows["family"])
        if ha < len(rows["allpos"]) or hf < len(rows["family"]):
            print("     ", show(vct, names, mod2), f"   [lengths 2..13, mass > 1: {ha}/{len(rows['allpos'])}; 3x+q: {hf}/{len(rows['family'])}]")
'''
RELATIONS2_PY = r'''#!/usr/bin/env python3
"""Same computation with every product of two outputs added (quadratic relations), rank over a large prime field.
Fields: the small outputs that are not already tied on the leaves."""
import sys, importlib.util, itertools
src = open("explore/relations.py").read().split("for idx, title, mod2 in")[0]
ns = {}; exec(src, ns); pops = ns["pops"]
P = (1 << 61) - 1
# Use the same columns on both populations. A quotient identity on
# the first crossings can fail on the other words (see the check below).
base = ["L", "k", "NW", "PC2", "A2", "PC3", "A3", "len2u", "len3v", "qCW", "qCM", "qZM", "tstar", "win", "trail"]
def expand(f):
    v = [1] + [f[0][n] for n in base]
    return v + [a * b for a, b in itertools.combinations_with_replacement(v[1:], 2)]
names = ["1"] + base + [f"{a}*{b}" for a, b in itertools.combinations_with_replacement(base, 2)]
def rank(rows):
    n = len(names); basis = {}
    for r in rows:
        r = [x % P for x in r]
        for pc, b in basis.items():
            if r[pc]:
                c = r[pc]; r = [(x - c * y) % P for x, y in zip(r, b)]
        pc = next((i for i, x in enumerate(r) if x), None)
        if pc is None: continue
        inv = pow(r[pc], P - 2, P); basis[pc] = [(x * inv) % P for x in r]
        if len(basis) == n: break
    return len(basis)
Lv = [expand(f) for f in pops["leaves"]]; Av = [expand(f) for f in pops["allpos"]]
print("quadratic rows: first crossings", len(Lv), "positive mass > 1 at lengths 2 through 13", len(Av))
rl = rank(Lv); ra = rank(Av); rb = rank(Lv + Av)
print(f"columns (1, {len(base)} outputs, their {len(names) - 1 - len(base)} products): {len(names)}")
print(f"rank on the leaves: {rl} (relations: {len(names) - rl}); on the comparison rows: {ra} (relations: {len(names) - ra}); on both together: {rb} (relations: {len(names) - rb})")
assert (len(Lv),len(Av),rl,ra,rb)==(1608,13519,134,135,135)
print("Is the width quotient one larger for every comparison word?",
      all(f[0]["qZW"] == f[0]["qCW"] + 1 for f in pops["allpos"]))
def nullvecs(rows):
    n = len(names); basis = {}
    for r in rows:
        r = [x % P for x in r]
        for pc, b in basis.items():
            if r[pc]:
                c = r[pc]; r = [(x - c * y) % P for x, y in zip(r, b)]
        pc = next((i for i, x in enumerate(r) if x), None)
        if pc is None: continue
        inv = pow(r[pc], P - 2, P); r = [(x * inv) % P for x in r]
        for q2 in list(basis):
            if basis[q2][pc]:
                c = basis[q2][pc]; basis[q2] = [(x - c * y) % P for x, y in zip(basis[q2], r)]
        basis[pc] = r
    out = []
    for fcol in [i for i in range(n) if i not in basis]:
        vec = [0] * n; vec[fcol] = 1
        for pc, b in basis.items():
            if b[fcol]: vec[pc] = (-b[fcol]) % P
        out.append(vec)
    return out
def recon(x):
    for den in range(1, 2000):
        num = (x * den) % P
        if num > P // 2: num -= P
        if abs(num) < 10 ** 6: return num, den
    return None
from math import gcd
for title, rows in (("on the leaves", Lv), ("on leaves and comparison words", Lv + Av)):
    print(title)
    for vec in nullvecs(rows):
        terms = [(recon(x), nm) for x, nm in zip(vec, names) if x]
        if any(t[0] is None for t in terms): print("   (coefficients not small)", [nm for _, nm in terms][:12]); continue
        den = 1
        for (a, b), _ in terms: den = den * b // gcd(den, b)
        # A modular dependency alone does not prove a rational identity.
        coefficients = [recon(x) if x else (0,1) for x in vec]
        lifted = [a*den//b for a,b in coefficients]
        assert all(sum(a*x for a,x in zip(lifted,row))==0 for row in rows)
        print("   " + " ".join(f"{'+' if a * den // b > 0 else '-'} {abs(a * den // b)}·{nm}" for (a, b), nm in terms) + " = 0")
'''
def _need_h(): return "static const int NEED[6001] = {" + ",".join(str((3 ** b).bit_length()) for b in range(6001)) + "};\n"
def _murel_h():                                      # mu/3^k at the crossing length of k odd steps, to 30 digits
    from decimal import Decimal, getcontext
    getcontext().prec = 60
    return "static const long double MUREL[6001] = {" + ",".join(format(Decimal((1 << (3 ** b).bit_length()) - 3 ** b) / Decimal(3 ** b), ".30e") + "L" for b in range(6001)) + "};\n"
def _write_sources(d):
    d = Path(d); d.mkdir(parents=True, exist_ok=True)
    (d / "sweep.c").write_text(SWEEP_C); (d / "longest.c").write_text(LONGEST_C); (d / "bend.c").write_text(BEND_C); (d / "returns.c").write_text(RETURNS_C)
    (d / "limits.py").write_text(LIMITS_PY); (d / "need_table.h").write_text(_need_h()); (d / "margin.c").write_text(MARGIN_C); (d / "records.c").write_text(RECORDS_C); (d / "weighted.c").write_text(WEIGHTED_C)
    (d / "murel_table.h").write_text(_murel_h()); (d / "coupled.c").write_text(COUPLED_C); (d / "fcwords.c").write_text(FCWORDS_C); (d / "familyq.c").write_text(FAMILYQ_C); (d / "tails.c").write_text(TAILS_C)
    (d / "explore").mkdir(exist_ok=True); (d / "explore" / "relations.py").write_text(RELATIONS_PY); (d / "relations2.py").write_text(RELATIONS2_PY); return d
def _run_c(name, args):
    d = _write_sources(tempfile.mkdtemp(prefix="collatz_"))
    src, out = str(d / (name + ".c")), str(d / name)
    r = subprocess.run(["gcc", "-O3", "-fopenmp", src, "-o", out, "-lm"], capture_output=True)
    if r.returncode != 0:
        subprocess.run(["cc", "-O3", src, "-o", out, "-lm"], check=True)
    sys.exit(subprocess.run([out] + args).returncode)
if len(sys.argv) > 1 and sys.argv[1].startswith("--"):
    _cmd, _args = sys.argv[1], sys.argv[2:]
    if _cmd == "--sweep": _run_c("sweep", _args)
    if _cmd == "--longest": _run_c("longest", _args)
    if _cmd == "--bend": _run_c("bend", _args)
    if _cmd == "--returns": _run_c("returns", _args)
    if _cmd == "--margin": _run_c("margin", _args)
    if _cmd == "--records": _run_c("records", _args)
    if _cmd == "--weighted": _run_c("weighted", _args)
    if _cmd == "--coupled": _run_c("coupled", _args)
    if _cmd == "--words": _run_c("fcwords", _args)
    if _cmd == "--family": _run_c("familyq", _args)
    if _cmd == "--tails": _run_c("tails", _args)
    if _cmd == "--relations":
        d = _write_sources(tempfile.mkdtemp(prefix="collatz_"))
        subprocess.run([sys.executable, "-I", str(d / "explore" / "relations.py")], cwd=str(d), check=True); sys.exit(subprocess.run([sys.executable, "-I", "relations2.py"], cwd=str(d)).returncode)
    if _cmd == "--limits":
        d = _write_sources(tempfile.mkdtemp(prefix="collatz_")); sys.exit(subprocess.run([sys.executable, str(d / "limits.py")] + _args).returncode)
    if _cmd == "--sources": print("written to", _write_sources(_args[0] if _args else "collatz_sources")); sys.exit(0)
    sys.exit("unknown option " + _cmd)
_PAPER = [a for a in sys.argv[1:] if a.endswith(".html")]
_PDF = [a for a in sys.argv[1:] if a.endswith(".pdf")]
HERE = Path(__file__).resolve().parent
def T(x):
    q, r = divmod(x, 2)
    return q + r * (x + 1)
n = lambda z: -1 - z

# (1) the step: move half of the even one from x to its complement; the numerals 3 and +1
for x in range(-3000, 3001):
    q, r = divmod(x, 2)
    h = F(x, 2) if r == 0 else F(n(x), 2)
    assert (x % 2 == 0) != (n(x) % 2 == 0) and T(x) == x - h and n(T(x)) == n(x) + h
    assert T(x) == q + r * (x + 1) and n(T(x)) == n(q) + r * n(x)
    if r:
        assert 2 * T(x) == 3 * x + 1 and 2 * n(T(x)) == 3 * n(x) and n(T(x)) % 3 == 0
    assert ((2 * x - 1) % 3 == 0) == (n(x) % 3 == 0)          # odd-step preimage iff 3 | complement
    z, j = x, 0
    while z % 2 and z != -1 and j < 60:
        z, j = T(z), j + 1
    if x != -1 and j:
        assert n(x) % 2 ** j == 0 and n(z) == n(x) // 2 ** j * 3 ** j and (n(x) // 2 ** j) % 2
assert 3 == 2 - (-1) and 1 == -(-1) and [x for x in range(-50, 51) if T(x) == x] == [-1, 0]

# Theorem 1: one form, both faces, every scale; glue
def pair(vec, q=1):
    """Canonical start and actual arrival for this parity word and any odd q."""
    if q % 2 == 0:
        raise ValueError("q must be odd")
    u = v = 0; W = M = 1
    for r in vec:
        b = (r + v) % 2
        u += b * W; v = T(v + b * M); W *= 2; M *= 3 ** r
    lift, uq = divmod(q * u, W)
    return uq, q * v - lift * M, W, M


def parameter_cell(x, vec):
    """Odd shifts q giving exactly vec from x: (residue, modulus), or None."""
    u, _, W, _ = pair(vec)
    if u == 0:
        return (1, 2) if x % W == 0 else None
    g = u & -u
    if x % g:
        return None
    m = W // g
    r = (x // g) * pow(u // g, -1, m) % m
    return (r, m) if r % 2 else None


def common_parameter_cell(observations):
    """Simultaneous attainable odd q for all supplied (start, word) records."""
    r, m = 1, 2
    for x, vec in observations:
        cell = parameter_cell(x, vec)
        if cell is None:
            return None
        s, n = cell
        if n % m == 0:
            if s % m != r:
                return None
            r, m = s, n
        elif r % n != s:
            return None
    return r, m
P = {}
for L in range(1, 11):
    us = set()
    for vec in product((0, 1), repeat=L):
        u, v, W, M = P[vec] = pair(vec)
        assert 0 <= u < W and 0 <= v < M
        us.add(u)
        for q in (-3, -1, 0, 1, 4):
            x = u + W * q; y = x; rs = []
            for _ in range(L):
                rs.append(y % 2); y = T(y)
            assert tuple(rs) == vec and y == v + M * q and n(x) == (W - 1 - u) + W * n(q) and n(y) == (M - 1 - v) + M * n(q)
            assert (x >= 0) == (y >= 0)
    assert len(us) == 2 ** L
for a in range(1, 6):
    for b in range(1, 6):
        for r in product((0, 1), repeat=a):
            for s in product((0, 1), repeat=b):
                ur, vr, Wr, Mr = P[r]; us_, vs, Ws, Ms = P[s]
                sol = [(e, (vr + Mr * e - us_) // Ws) for e in range(Ws) if (vr + Mr * e - us_) % Ws == 0]
                assert len(sol) == 1 and 0 <= sol[0][1] < Mr
                e, xi = sol[0]
                assert P[r + s][:2] == (ur + Wr * e, vs + Ms * xi)
assert [P[v][:2] for v in ((1,), (1, 0), (1, 0, 1))] == [(1, 2), (1, 1), (1, 2)] and P[(1, 1, 0)][:2] == (3, 4)

# offsets (4), (5); D(a) and its composition; record (6); two bases; flip; branch identities (7)
def offs(vec):
    u, v, W, M = P[vec] if vec in P else pair(vec)
    return W * v - M * u, W * v - M * u + W - M, W, M
for L in range(1, 11):
    for vec in product((0, 1), repeat=L):
        C, Z, W, M = offs(vec); k = sum(vec)
        od = [j for j, r in enumerate(vec) if r]
        assert C == sum(2 ** d * 3 ** (k - 1 - i) for i, d in enumerate(od))
        o = 0; s = 0; se = F(0); so = F(0)
        for j, r in enumerate(vec):
            if r:
                o += 1; so += F(2 ** j, 3 ** o)
            else:
                s += 2 ** j * 3 ** (k - o); se += F(2 ** j, 3 ** o)
        assert Z == s
        u, v = P[vec][:2]
        for q in (-2, 0, 3):
            x0, xL = u + W * q, v + M * q
            assert W * xL == M * x0 + C and W * n(xL) == M * n(x0) - Z
            assert x0 == F(W * xL, M) - so and n(x0) == F(W * n(xL), M) + se
            assert (x0 + C * pow(M, -1, W)) % W == 0 and (xL - C * pow(W, -1, M)) % M == 0
            for a in (-4, -1, 0, 2, x0):
                assert W * (xL - a) == M * (x0 - a) + C - a * (W - M)
        for j in range(L):
            vec2 = pair(vec)[0] ^ (1 << j)
            y = vec2; rs = []
            for _ in range(j + 1):
                rs.append(y % 2); y = T(y)
            assert tuple(rs[:j]) == vec[:j] and rs[j] == 1 - vec[j]
for a in range(1, 5):
    for b in range(1, 5):
        for r in product((0, 1), repeat=a):
            for s in product((0, 1), repeat=b):
                Cr, Zr, Wr, Mr = offs(r); Cs, Zs, Ws, Ms = offs(s); Crs, Zrs, Wrs, Mrs = offs(r + s)
                for ref in (-3, -1, 0, 5):
                    Dr, Ds, Drs = Cr - ref * (Wr - Mr), Cs - ref * (Ws - Ms), Crs - ref * (Wrs - Mrs)
                    assert Drs == Ms * Dr + Wr * Ds
for L in range(1, 9):
    for x0 in range(-40, 41):
        y = x0; vec = []
        for _ in range(L):
            vec.append(y % 2); y = T(y)
        vec = tuple(vec); C, Z, W, M = offs(vec)
        Dr = C - x0 * (W - M)
        D0 = offs(vec + (0,)); D1 = offs(vec + (1,))
        d0 = D0[0] - x0 * (D0[2] - D0[3]); d1 = D1[0] - x0 * (D1[2] - D1[3])
        assert d0 == Dr - x0 * W and d1 == 3 * Dr + (x0 + 1) * W and d0 + d1 == 4 * Dr + W and d1 - d0 == W * (2 * y + 1)
        z = x0 + W
        for j in range(L):
            assert z % 2 == vec[j]; z = T(z)
        assert z == y + M and (z - y) % 2 == 1

# Theorem 2: gaps
from math import gcd
for W in range(2, 14):
    for M in range(2, 14):
        if gcd(W, M) != 1:
            continue
        lam = {i * W + j * M for i in range(M + 1) for j in range(W + 1)}
        gaps = {g for g in range(1, W * M) if g not in lam}
        vals = [W * v - M * u for u in range(1, W) for v in range(1, M) if W * v > M * u]
        assert len(vals) == len(set(vals)) == len(gaps) == (W - 1) * (M - 1) // 2 and set(vals) == gaps and max(gaps | {-1}) in (W * M - W - M, -1)
        for u in range(1, W):
            for v in range(1, M):
                if W * v > M * u:
                    assert W * M - W - M - (W * v - M * u) == W * (M - 1 - v) + M * (u - 1) and (W * M - W - M - (W * v - M * u)) in lam
for L in range(1, 11):
    for vec in product((0, 1), repeat=L):
        C, Z, W, M = offs(vec); u, v = P[vec][:2]
        if M >= 2:
            lam = lambda g: any((g - i * W) % M == 0 for i in range(g // W + 1))
            assert (C == 0) == (sum(vec) == 0) and (C == 0 or not lam(C))
            assert Z == W * (v + 1) - M * (u + 1) and ((Z > 0 and not lam(Z)) == (u < W - 1 and v < M - 1))

# (8) and Theorem 3
for L in range(1, 13):
    for vec in product((0, 1), repeat=L):
        C, Z, W, M = offs(vec) if L <= 10 else (None,) * 4
        if C is None:
            u, v, W, M = pair(vec); C = W * v - M * u; Z = C + W - M
        k = sum(vec); d = L - k
        assert 3 ** k - 2 ** k <= C <= 2 ** d * (3 ** k - 2 ** k) and 2 ** k * (2 ** d - 1) <= Z <= 3 ** k * (2 ** d - 1)
for x0 in range(-300, 301):
    y = x0; W = M = 1
    for _ in range(14):
        r = y % 2; y = T(y); W *= 2; M *= 3 ** r
        if M > W and x0 > 0:
            assert y > x0
        if W > M and x0 < 0:
            assert x0 < y < 0

# Section 4: the labels are just sufficient; same label on both faces; distance 4
for _L in (4, 8, 16):
    def _lab(x):
        s = 0
        for j in range(_L):
            if (x >> j) & 1: s ^= j
        return (bin(x).count("1") & 1, s)
    _cos = {}
    for x in range(1 << _L):
        l = _lab(x); _cos[l] = _cos.get(l, 0) + 1
        assert _lab(x ^ ((1 << _L) - 1)) == l
    assert len(_cos) == 2 * _L and set(_cos.values()) == {(1 << _L) // (2 * _L)}
    _one = {_lab(1 << j) for j in range(_L)}
    _two = {_lab(1 | (1 << s)) for s in range(1, _L)}
    assert len(_one) == _L and len(_two) == _L - 1 and _one | _two | {(0, 0)} == set(_cos)
    assert min(bin(x).count("1") for x in range(1, 1 << _L) if _lab(x) == (0, 0)) == 4

# Proposition 5: coset sums
for L in (1, 2, 4, 8, 16):
    Wd = 2 ** L; K = (-8) ** (L // 2) if L > 1 else None
    sums = {}; allodd = None
    for vnum in range(Wd):
        k = bin(vnum).count("1"); s = 0
        for j in range(L):
            if vnum >> j & 1:
                s ^= j
        key = (k % 2, s)
        sums[key] = sums.get(key, 0) + 3 ** k
        if vnum == Wd - 1:
            allodd = key
    if L > 1:
        assert len(sums) == 2 * L
        for (p, s), val in sums.items():
            want = Wd * (Wd + 1) + (2 * L - 2) * K if (p, s) == (0, 0) else (Wd * (Wd + 1) - 2 * K if p == 0 else Wd * (Wd - 1))
            assert 2 * L * val == want
    for key, val in sums.items():
        size = Wd // (2 * L) if L > 1 else 1
        # Removing a run removes its W as well as its M. At length two
        # the affected class is empty, so its remaining mass must be zero.
        removed = int(key == allodd)
        kept = size-removed
        total = val-removed*3**L
        assert (kept*Wd-total > 0) if kept else total == 0
        if L == 8 and removed:
            assert (val, total, kept*Wd, kept*Wd-total) == (7696,1135,3840,2705)
    if L >= 4:
        assert allodd == (0, 0)

# Count deletions independently of the character sum. After position i
# a subset either omits i or adds it to a smaller subset with XOR s ^ i.
# Decreasing size prevents reusing this position as its own partner.
def successful_deletions(L):
    counts = [[0]*L for _ in range(L+1)]
    counts[0][0] = 1
    for i in range(L):
        for z in range(i+1, 0, -1):
            for s, n in enumerate(counts[z-1]):
                counts[z][s ^ i] += n
    width = 1 << L
    words = {z: counts[z][0] for z in range(0, L+1, 2) if counts[z][0]}
    assert sum(words.values())*2*L == width
    mass = sum(n*(width-3**(L-z)) for z,n in words.items())
    assert -2*L*mass == width+(2*L-2)*8**(L//2)
    return {z:n for z,n in words.items() if mass+3**(L-z)-width > 0}


for L in (4,8,16,32,64):
    assert successful_deletions(L) == {0:1}
assert successful_deletions(128) == {0:1, 4:85344, 6:42330624}
assert 3**124 > 8**64 and 3**120 <= (2**128+254*8**64)//256+2**128
assert 3**252 > 8**128

# cycles: product identity (9), hurdles (Theorem 5), few steps (Theorem 6)
CYC = ([1, 2], [-5, -7, -10], [-17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34])
for cyc in CYC:
    L = len(cyc); k = sum(x & 1 for x in cyc); W, M = 2 ** L, 3 ** k; d = L - k
    po = F(1); pe = F(1)
    for x in cyc:
        if x & 1:
            po *= 1 + F(1, 3 * x)
        else:
            pe *= 1 - F(1, n(x))
    assert po == F(W, M) == pe and (W > M) == (cyc[0] > 0)
    if cyc[0] > 0:
        z = min(cyc); assert (3 * z + 1) * (W - M) <= k * W and ((3 * z + 1) * (W - M) == k * W) == (cyc == [1, 2])
    else:
        w = min(n(x) for x in cyc); assert (2 * w + 1) * (M - W) <= d * M and ((2 * w + 1) * (M - W) == d * M) == (cyc == [-5, -7, -10])
assert (2 ** 11 - 3 ** 7, min(n(x) for x in CYC[2])) == (-139, 16)
found = set()
for L in range(1, 41):
    for k in range(0, L + 1):
        d = L - k
        if not (k <= 4 or d <= 3) or 2 ** L == 3 ** k:
            continue
        W, M = 2 ** L, 3 ** k
        places = combinations(range(L), k) if k <= 4 else (tuple(j for j in range(L) if j not in ev) for ev in combinations(range(L), d))
        for odd in places:
            C = sum(2 ** j * 3 ** (k - 1 - i) for i, j in enumerate(odd))
            if C % (W - M) == 0:
                x = C // (W - M); y = x; ok = True; os_ = set(odd)
                for j in range(L):
                    if (y & 1) != (j in os_):
                        ok = False; break
                    y = T(y)
                if ok and y == x:
                    found.add(x)
assert sorted(found) == [-10, -7, -5, -1, 0, 1, 2]

for k in range(1, 14):
    for d in range(1, 14):
        W, M = 2 ** (k + d), 3 ** k
        x0 = F(3 ** k - 2 ** k, W - M)
        assert (W - M) * (x0 + 1) == 2 ** k * (2 ** d - 1)
assert (8 - 1) * (9 - 1) // 2 == 28 and 8 * 2 - 9 * 1 == 7 and 8 * 9 - 8 - 9 - 7 == 6 * 8 and 7696 - 3 ** 8 == 1135 and 16 * 256 == 4096
# Theorems 7 and 8: convergents of log_2 3 (Legendre), exact for every length up to 1600
getcontext().prec = 120
beta = D(3).ln() / D(2).ln()
xx, cf = beta, []
for _ in range(16):
    a = int(xx); cf.append(a); xx = 1 / (xx - a)
p0, q0, p1, q1 = 1, 0, cf[0], 1
conv = [(p1, q1)]
for a in cf[1:]:
    p0, q0, p1, q1 = p1, q1, a * p1 + p0, a * q1 + q0
    conv.append((p1, q1))
assert [c for c in conv if D(c[0]) / D(c[1]) > beta][:5] == [(2, 1), (8, 5), (65, 41), (485, 306), (24727, 15601)]
assert [c for c in conv if D(c[0]) / D(c[1]) < beta][1:6] == [(3, 2), (19, 12), (84, 53), (1054, 665), (50508, 31867)]
assert (17087915, 10781274) in conv
cs = {F(p, q) for p, q in conv}
for L in range(2, 1601):
    W = 1 << L
    for k in range(1, L):
        M = 3 ** k; d = L - k
        if W > M:
            # Theorem 6: (3z+1)(W-M) <= kW with 2z >= 2k^2+k  =>  convergent
            assert not ((3 * k * k + 3 * k // 2 + 1 + (3 if k % 2 else 0) * 0) * (W - M) <= k * W) or F(L, k) in cs
            assert not ((6 * k * k + 3 * k + 2) * (W - M) <= 2 * k * W) or F(L, k) in cs
            # Theorem 7: 3(2^m-3^k)x_0 <= k3^k with 2x_0 >= 2k^2+k  =>  convergent (m = L the first crossing of k)
            if 2 ** (L - 1) < M:
                assert not (3 * (W - M) * (2 * k * k + k) <= 2 * k * M) or F(L, k) in cs
        else:
            assert not ((4 * k * k + 2 * k + 2) * (M - W) <= 2 * d * M) or F(L, k) in cs
            assert 5 * d < 3 * k

# descent: sigma >= tau; density bound; envelope; the start 7
for L in range(1, 21):
    cnt = 0
    stack = [(1, 1, 0)]
    while stack:
        W, M, j = stack.pop()
        if j == L:
            cnt += 1; continue
        for r in (0, 1):
            W2, M2 = 2 * W, M * 3 ** r
            if M2 > W2:
                stack.append((W2, M2, j + 1))
    assert cnt * cnt * 16 ** L < 15 ** L * 4 ** L          # (cnt/2^L)^2 < (15/16)^L, squared to stay in integers
    assert F(cnt, 2 ** L) ** 2 < F(15, 16) ** L
for x0 in range(3, 4000):
    y = x0; W = M = 1; C = 0; k = 0; j = 0
    while True:
        r = y % 2; C = 3 * C + W if r else C; y = T(y); W *= 2; M *= 3 ** r; k += r; j += 1
        if W > M:
            break
        assert y > x0
    assert 3 * C <= k * 3 ** k
    if 3 * (W - M) * x0 > k * M:
        assert y < x0
orb = [7]
for _ in range(8):
    orb.append(T(orb[-1]))
assert orb[7] == 5 and orb[8] == 8 and 2 ** 8 > 3 ** 5 and 2 ** 7 > 3 ** 4 and 2 ** 6 < 3 ** 4

assert (1, 1) in conv and 2 ** 8 - 3 ** 5 == 13 and 3 ** 16 < 2 ** 26 < 3 ** 17 and min(n(x) for x in CYC[1]) == 4
# whole classes at once: first crossings 3 <= m <= 26, greatest offset S(m,k), threshold X*(m,k)
def _Sst(m, k):
    # The last admissible bit is the highest set bit of 3**i.
    return sum(2 ** min((3 ** i).bit_length() - 1, m - 1 - k + i) * 3 ** (k - 1 - i) for i in range(k))
cnt = {}; worst = {}; minu = {}; classes = []
stack = [(1, 2, 3, 2, 1, 1, 1)]
while stack:
    u, v, M, W, k, C, L = stack.pop()
    for b in (0, 1):
        u2 = u + b * W; y = v + b * M; r = y & 1; v2 = T(y); M2 = M * 3 if r else M; W2 = 2 * W; k2 = k + r; C2 = 3 * C + W if r else C; L2 = L + 1
        if W2 > M2:
            cnt[L2] = cnt.get(L2, 0) + 1; worst[(L2, k2)] = max(worst.get((L2, k2), 0), C2); classes.append((L2, k2, u2, v2))
        elif L2 < 26:
            stack.append((u2, v2, M2, W2, k2, C2, L2))
assert sum(c for m, c in cnt.items() if 3 <= m <= 26) == 190067
XS = {}
for (m, k), Cmax in worst.items():
    S = _Sst(m,k)
    assert Cmax == S <= k * 3 ** (k - 1)
    XS[(m, k)] = S // (2 ** m - 3 ** k)
for m, k, u, v in classes:
    if m >= 3:
        assert u > XS[(m, k)] and v < u
assert max(x for (m, k), x in XS.items() if 8 <= m <= 26) == XS[(8, 5)] == 24 and [XS[(4, 2)], XS[(5, 3)], XS[(7, 4)]] == [0, 4, 1]
assert min(u for m, k, u, v in classes if m >= 8) >= 27 and sorted(u for m, k, u, v in classes if m == 7 and u < 27) == [7, 15]
assert _Sst(27,17) // (2 ** 27 - 3 ** 17) == 108
assert [(m, u) for m, k, u, v in classes if m in (4, 5)] and sorted(u for m, k, u, v in classes if m == 4) == [3] and sorted(u for m, k, u, v in classes if m == 5) == [11, 23]

# the other face has the same staircase: from its extreme member a negative cycle has negative mass at every length,
# the greatest offset of such a vector is S(L + 1, k), and w <= S(L + 1, k)/(3^k - 2^L) - 1; it must also clear the
# crude Theorem 6 hurdle (2w + 1)(3^k - 2^L) <= n 3^k. Neither governs alone: excluded once either forbids w >= 2^40,
# so the staircase binds to 6,820,118 and Theorem 6 past it, the joint limit being 9,538,064 (first admits at 9,538,065).
for _L in range(1, 17):
    _best = {}
    for _v in __import__('itertools').product((0, 1), repeat=_L):
        _o = 0; _C = 0; _ok = True
        for _j, _b in enumerate(_v):
            if _b: _C = 3 * _C + 2 ** _j; _o += 1
            if 3 ** _o <= 2 ** (_j + 1): _ok = False; break
        if _ok: _best[_o] = max(_best.get(_o, 0), _C)
    assert all(_c == _Sst(_L + 1, _k) for _k, _c in _best.items())
assert _Sst(2, 1) // (3 - 2) - 1 == 0
assert _Sst(4, 2) == 5 * (9 - 8) and min(-1 - _x for _x in (-5, -7, -10)) == 4 == _Sst(4, 2) // 1 - 1
_o17 = [-17]
while len(_o17) < 18: _o17.append(T(_o17[-1]))
assert _o17[11] == -17 and min(-1 - _x for _x in _o17) == 16 <= _Sst(12, 7) // (3 ** 7 - 2 ** 11) - 1 == 26
_rec = []; _top = -1; _k = 1
for _L in range(1, 600):
    while 3 ** _k <= 2 ** _L: _k += 1
    _w = _Sst(_L + 1, _k) // (3 ** _k - 2 ** _L) - 1
    if _w > _top: _top = _w; _rec.append((_L, _w))
assert _rec == [(1, 0), (3, 4), (11, 26), (19, 218), (84, 6142), (569, 81062)]
# the comparison at 2^40: it allows 856,158 odd steps; a first crossing no longer than 550 has at most 347
from math import isqrt as _isq
assert _isq(2 ** 41 // 3) == 856158 and 3 * 856158 ** 2 <= 2 ** 41 < 3 * 856159 ** 2
assert 3 ** 347 < 2 ** 550 < 3 ** 348
_cfq = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55]; _q0, _q1 = 0, 1; _dens = [(1, _cfq[1])]
for _i in range(1, 14):
    _q0, _q1 = _q1, _cfq[_i] * _q1 + _q0; _dens.append((_q1, _cfq[_i + 1]))
assert _dens[-1] == (190537, 55) and all((_an + 2) * _q * _q <= 2 ** 41 for _q, _an in _dens if _q <= 856158)

# the retained remainder is the carry: step update of (W, M, C, Z); next remainder = parity of q;
# join at the shifted phase; adding 2^j is carried through j steps and flips r_j
import itertools as _it
from fractions import Fraction as _Fr
def _wmcz(vec):
    W, M, C, Z = 1, 1, 0, 0
    for b in vec:
        W, M, C, Z = 2 * W, (3 * M if b else M), (3 * C + W if b else C), (3 * Z if b else Z + W)
    return W, M, C, Z
def _rec(x, n):
    out = []
    for _ in range(n): out.append(x % 2); x = T(x)
    return out, x
for L in range(1, 9):
    for vec in _it.product((0, 1), repeat=L):
        W, M, C, Z = _wmcz(vec); assert Z - C == W - M
        for x0 in range(-40, 41):
            r, x = _rec(x0, L)
            if tuple(r) == vec: assert W * x == M * x0 + C and W * (-1 - x) == M * (-1 - x0) - Z
for x in range(-200, 200): assert T(x) % 2 == (x // 2) % 2
for r in _it.product((0, 1), repeat=4):
    for s in _it.product((0, 1), repeat=3):
        Wr, Mr, Cr, _ = _wmcz(r); Ws, Ms, Cs, _ = _wmcz(s); W, M, C, _ = _wmcz(r + s)
        for a in (-3, 0, 2, 7):
            Dr, Ds = Cr - a * (Wr - Mr), Cs - a * (Ws - Ms); ar = _Fr(Mr * a + Cr, Wr)
            assert C - a * (W - M) == Ws * Dr + Wr * (Cs - ar * (Ws - Ms)) == Ms * Dr + Wr * Ds
for x0 in range(-60, 61):
    for j in range(1, 9):
        r1, a1 = _rec(x0, j); r2, a2 = _rec(x0 + 2 ** j, j)
        assert r1 == r2 and a2 - a1 == 3 ** sum(r1) and _rec(x0, j + 1)[0][j] != _rec(x0 + 2 ** j, j + 1)[0][j]

# the lever: masses 2^e 3^(k-o(e)) on 0 and -2^(d_i) 3^(k-1-i) on -1; total W-M, moment C, barycenter c;
# joined barycenter = weighted mean with weights M_s(W_r-M_r), W_r(W_s-M_s); sum of masses over all vectors = 0
for L in range(1, 11):
    tot = 0
    for vec in _it.product((0, 1), repeat=L):
        W, M, C, Z = _wmcz(vec); k = sum(vec)
        mass0 = sum(2 ** e * 3 ** (k - sum(vec[:e])) for e in range(L) if vec[e] == 0)
        mass1 = -sum(2 ** j * 3 ** (k - 1 - sum(vec[:j])) for j in range(L) if vec[j] == 1)
        assert mass0 == Z and mass1 == -C and mass0 + mass1 == W - M and (-1) * mass1 == C
        tot += W - M
    assert tot == 0
for r in _it.product((0, 1), repeat=4):
    for s in _it.product((0, 1), repeat=3):
        Wr, Mr, Cr, _ = _wmcz(r); Ws, Ms, Cs, _ = _wmcz(s); W, M, C, _ = _wmcz(r + s)
        wr, ws = Ms * (Wr - Mr), Wr * (Ws - Ms)
        assert wr + ws == W - M and wr * _Fr(Cr, Wr - Mr) + ws * _Fr(Cs, Ws - Ms) == C
# Theorem 2 (ii)-(iii): class = barycenter mod 2^L, arrival = barycenter mod 3^k, prefix barycenters = start mod 2^j,
# descent of the least start Delta = u - v with Delta = -C/3^k mod |W-M|; the start u + Wq descends by Delta + (W-M) q
for L in range(1, 11):
    byrec = {}
    for x0 in range(2 ** L):
        byrec[tuple(_rec(x0, L)[0])] = x0
    for vec in _it.product((0, 1), repeat=L):
        W, M, C, Z = _wmcz(vec); k = sum(vec); mu = W - M; u = byrec[vec]; v = _rec(u, L)[1]
        assert mu % 2 == 1 and (M == 1 or mu % 3 != 0) and W * v == M * u + C
        assert (C * pow(mu, -1, W) - u) % W == 0 and (M == 1 or (C * pow(mu, -1, M) - v) % M == 0)
        for j in range(1, L + 1):
            Wj, Mj, Cj, _ = _wmcz(vec[:j]); assert (Cj * pow(Wj - Mj, -1, Wj) - u) % Wj == 0
        D = u - v
        assert (C + M * D) % abs(mu) == 0 and W * D == mu * u - C
        for q in (-2, -1, 1, 2):
            x0 = u + W * q; assert x0 - _rec(x0, L)[1] == D + mu * q
# Theorem 4 (three rulers): C = Wv - Mu = mu u - W Delta = mu v - M Delta; least members and depths; gap of <M,mu> and of <W,mu> iff Delta >= 1;
#   cycle iff C = mu u; member M|Delta| + mu v otherwise; every start of the class; Delta = floor(mu v/M) - floor(C/M); omitted residues; joins
def _member(n, a, b):
    return n >= 0 and any((n - i * a) % b == 0 for i in range(n // a + 1))
def _class(vec):
    u = v = C = 0; W = M = 1
    for s_ in vec:
        if (v & 1) != s_: u += W; v += M
        if s_ == 0: v >>= 1
        else: v = (3 * v + 1) >> 1; C = 3 * C + W; M *= 3
        W <<= 1
    return W, M, u, v, C
_rose = {}
for L in range(1, 12):
    totC = totmu = 0
    for vec in _it.product((0, 1), repeat=L):
        W, M, u, v, C = _class(vec); mu = W - M; D = u - v; totC += C; totmu += mu
        assert C == W * v - M * u == mu * u - W * D == mu * v - M * D
        for q in (-3, -1, 1, 2):
            x0, xL = u + W * q, v + M * q; assert C == W * xL - M * x0 == mu * x0 - W * (x0 - xL) == mu * xL - M * (x0 - xL)
        if mu > 0 and C > 0:
            assert 0 < u < W and 0 < v < M and D < mu and gcd(mu, W) == gcd(mu, M) == 1
            assert (W * v - C) % M == 0 and (mu * u - C) % W == 0 and (mu * v - C) % M == 0          # least members of the three classes
            if L <= 9:
                assert not _member(C, W, M) and (not _member(C, M, mu)) == (D >= 1) == (not _member(C, W, mu))
                assert all(not _member(W * v - i * M, W, M) for i in range(1, (W * v) // M + 1)) and _member(W * v, W, M)
                assert all(not _member(mu * v - i * M, M, mu) for i in range(1, (mu * v) // M + 1)) and _member(mu * v, M, mu)
            assert (D == 0) == (C == mu * u) and (D >= 0 or C == M * (-D) + mu * v)
            assert D == (mu * v) // M - C // M == (mu * u) // W - C // W
            if D == 0: assert _rec(u, L)[1] == u
            if D < 0: _rose[L] = _rose.get(L, 0) + 1
            if L <= 8:
                att = {(W * x) // M for x in range(M)}
                assert len(att) == M and W - len(att) == mu and all((mu * x) // M == len([o for o in range((W * x) // M) if o not in att]) for x in range(M))
    assert totmu == 0 and totC == L * 4 ** (L - 1)                    # Section 4: the 2^L levers together are a couple
assert _rose[5] == 1 and _rose[8] == 5                                # among all runs of positive mass a least start can rise; not at a first crossing (below)
assert _class((1, 1, 1, 0, 1, 0, 0)) == (128, 81, 7, 5, 73) and 73 == 128 * 5 - 81 * 7 == 47 * 7 - 128 * 2 == 47 * 5 - 81 * 2
import random as _rnd
_rnd.seed(7)
for _ in range(3000):                                                 # depths add through the carry; gaps join to gaps
    a = tuple(_rnd.randint(0, 1) for _ in range(_rnd.randint(1, 11))); b = tuple(_rnd.randint(0, 1) for _ in range(_rnd.randint(1, 11)))
    Wa, Ma, ua, va, Ca = _class(a); Wb, Mb, ub, vb, Cb = _class(b); Wab, Mab, uab, vab, Cab = _class(a + b)
    eta = ((ub - va) * pow(Ma, -1, Wb)) % Wb; xi = (va + Ma * eta - ub) // Wb
    assert 0 <= xi < Ma and va + Ma * eta == ub + Wb * xi and uab == ua + Wa * eta and vab == vb + Mb * xi
    assert uab - vab == (ua - va) + (ub - vb) + (Wa - Ma) * eta + (Wb - Mb) * xi
    if Wa > Ma and Wb > Mb and ua - va >= 1 and ub - vb >= 1: assert uab - vab >= 1 and Wab > Mab
# the worked lever: 1110
W, M, C, Z = _wmcz((1, 1, 1, 0)); assert (W, M, C, Z) == (16, 27, 19, 8) and _Fr(C, W - M) == _Fr(-19, 11)
assert 16 * 13 == 27 * 7 + 19 and 16 * (-14) == 27 * (-9) + 19 and _Fr(8, 1) * _Fr(19, 11) == _Fr(19, 1) * _Fr(8, 11)
assert [T(x) for x in (7, 11, 17, 26)] == [11, 17, 26, 13] and [T(x) for x in (-9, -13, -19, -28)] == [-13, -19, -28, -14]

# a run is a dilation: ratio M/W about the center c = C/(W-M); c >= 0 if W > M, c <= -1 if M > W; joins combine centers
from fractions import Fraction as _Fr
def _wmc(vec):
    return _wmcz(vec)[:3]
import itertools as _it
for L in range(1, 11):
    for vec in _it.product((0, 1), repeat=L):
        W, M, C = _wmc(vec); c = _Fr(C, W - M); Z = C + W - M
        assert (c >= 0) if W > M else (c <= -1)
        assert -1 - c == _Fr(-Z, W - M)
        for x0 in (-9, -2, 0, 3, 7, 27):
            assert _Fr(M * x0 + C, W) - c == _Fr(M, W) * (x0 - c)
for r in _it.product((0, 1), repeat=4):
    for s in _it.product((0, 1), repeat=3):
        Wr, Mr, Cr = _wmc(r); Ws, Ms, Cs = _wmc(s); W, M, C = _wmc(r + s)
        assert (W - M) * _Fr(C, W - M) == Ms * (Wr - Mr) * _Fr(Cr, Wr - Mr) + Wr * (Ws - Ms) * _Fr(Cs, Ws - Ms)
assert _wmc((0,))[2] == 0 and _Fr(_wmc((1,))[2], 2 - 3) == -1 and _Fr(_wmc((1, 0))[2], 4 - 3) == 1
for cyc in CYC:
    vec = tuple(x % 2 for x in cyc); W, M, C = _wmc(vec); assert _Fr(C, W - M) == cyc[0]

# Theorem 8 (across the first crossing): for every first crossing r = p0 of length m <= 22:
#   c_r = rho |c_p| / (1 - rho), u_r = u_p + 2^(m-1) [v_p odd], lift x_{m-1} = x_0 + rho (x_0 + |c_p|), descent iff x_0 > c_r,
#   u_r < 2^(m-1) only when v_p is even, and v_r < u_r for every first crossing (all descend); X* < 2^(m-1)
_cur = [(0, 0, 0, 0, 0, 0)]; _Wl = 1; _counts = {}
for m in range(1, 30):
    nxt, fc = [], []
    for (u, vv, k, C, _a, _b) in _cur:
        M = 3 ** k
        ue, ve = (u, vv // 2) if vv % 2 == 0 else (u + _Wl, (vv + M) // 2)
        uo, vo = (u, (3 * vv + 1) // 2) if vv % 2 == 1 else (u + _Wl, (3 * (vv + M) + 1) // 2)
        (fc if 2 * _Wl > M else nxt).append((ue, ve, k, C, u, vv))
        nxt.append((uo, vo, k + 1, 3 * C + _Wl, u, vv))
    _Wl *= 2
    if fc:
        _counts[m] = len(fc)
    if fc and m >= 3:
        k = fc[0][2]; Wm, Mm = 2 ** m, 3 ** k; assert Wm // 2 < Mm < Wm
        rho = _Fr(Mm - Wm // 2, Wm // 2); Xs = _Fr(0)
        for (u, vv, kk, C, up, vp) in fc:
            cr = _Fr(C, Wm - Mm); cp = _Fr(C, Wm // 2 - Mm); Xs = max(Xs, cr)
            assert cp <= -1 and cr == rho * (-cp) / (1 - rho) and u == up + (Wm // 2) * (vp % 2)
            assert vv < u                                   # every first crossing descends at its least start
            assert (u < Wm // 2) == (vp % 2 == 0)
            mu = Wm - Mm; D = u - vv; e = (-C * pow(Mm, -1, mu)) % mu
            assert 3 * C <= k * Mm and -k < 3 * D < 3 * mu and D in (e, e - mu) and 3 * mu >= k
            assert not any((C - Mm * j) % mu == 0 for j in range(0, k) if 3 * j < k)   # (B) holds: no forbidden residue
            assert C < mu * vv and (C - mu * vv) % Mm == 0                               # ... that is, C is a gap of <3^k, mu> (Theorem 4)
            assert D >= 1                                                                # uniform (B): the offset never passes its equipoise mu*u
            if m == 4: assert k * Mm // 3 < mu                                           # no member of <3^k, mu> up to k 3^k/3 at m = 4
            if m <= 22:
                for q in (0, 1, 2):
                    x0 = u + Wm * q; x = x0
                    for _ in range(m - 1): x = T(x)
                    assert _Fr(x) == x0 + rho * (x0 - cp) and (T(x) < x0) == (x0 > cr)
        assert Xs < Wm // 2
    _cur = nxt
assert sum(c for m, c in _counts.items() if 3 <= m <= 26) == 190067 and sum(c for m, c in _counts.items() if 3 <= m <= 28) == 502522
# X* < 2^(m-1) for the convergents with m <= 10^5: 2^m - 3^k >= 2k/3 there (exact), and Legendre otherwise
for (pm, qk) in conv:
    if 1 < pm <= 100000:
        assert 3 * (2 ** pm - 3 ** qk) >= 2 * qk or 2 ** pm < 3 ** qk

# nearest fractions of log2(3): convergents and the mediants between them; cycles, thresholds, limits
from decimal import Decimal, getcontext
import math as _m
getcontext().prec = 140
_al = Decimal(3).ln() / Decimal(2).ln()
_a, _x = [], _al
for _ in range(30):
    _f = int(_x); _a.append(_f); _x = 1 / (_x - _f)
_conv, NEAR = [(1, 0), (_a[0], 1)], {(1, 1), (2, 1)}
for _i in range(1, len(_a)):
    (p0, q0), (p1, q1) = _conv[-2], _conv[-1]
    for _j in range(1, _a[_i] + 1):
        NEAR.add((p0 + _j * p1, q0 + _j * q1))
    _conv.append((p0 + _a[_i] * p1, q0 + _a[_i] * q1))
def _nearest(L, k):          # exact: no p/q with q < k strictly between L/k and log2 3
    above = 2 ** L > 3 ** k
    for q in range(1, k):
        if above:
            p = (L * q - 1) // k if (L * q) % k == 0 else (L * q) // k
            if 2 ** p > 3 ** q: return False
        else:
            p = (L * q) // k + 1
            if 2 ** p < 3 ** q: return False
    return True
for k in range(1, 200):
    Lb = (3 ** k).bit_length() - 1
    for L in (Lb, Lb + 1):
        if _m.gcd(L, k) == 1: assert _nearest(L, k) == ((L, k) in NEAR), (L, k)
for t in ((1, 1), (2, 1), (3, 2), (11, 7), (8, 5), (27, 17), (75235, 47468), (50508, 31867)):
    assert t in NEAR
assert (75235, 47468) == (24727 + 50508, 15601 + 31867) and (27, 17) == (8 + 19, 5 + 12) and (11, 7) == (3 + 8, 2 + 5)
# each new greatest threshold X*(m, k) stands on a nearest fraction
_rec, _recs = 0, []
for m in range(2, 120):
    k = 0
    while 3 ** (k + 1) < 2 ** m: k += 1
    if not 2 ** (m - 1) < 3 ** k: continue
    X = _Sst(m,k) // (2 ** m - 3 ** k)
    if X > _rec:
        _rec = X; _recs.append((m, k, X)); assert (m, k) in NEAR
assert _recs[:6] == [(2, 1, 1), (5, 3, 4), (8, 5, 24), (27, 17, 108), (46, 29, 281), (65, 41, 867)]
# for each range 2^j, 3 <= j <= 37, the first length the hurdle admits is a nearest fraction on its side
_SC = 10 ** 60; _A = int(_al * _SC)
_bp = _bn = 0.0; _fp, _fn = {}, {}
for L in range(1, 2_700_000):
    k = L * _SC // _A                       # largest k with 3^k < 2^L
    dp = (L * _SC - k * _A) / _SC; dn = ((k + 1) * _A - L * _SC) / _SC
    if k:
        r = k / (3 * -_m.expm1(-dp * _m.log(2)))
        while r > 2.0 ** (len(_fp) + 3) and len(_fp) < 35: _fp[len(_fp) + 3] = (L, k)
    dd = L - (k + 1)
    if dd > 0:
        r = dd / (2 * -_m.expm1(-dn * _m.log(2)))
        while r > 2.0 ** (len(_fn) + 3) and len(_fn) < 35: _fn[len(_fn) + 3] = (L, k + 1)
assert len(_fp) == 35 and len(_fn) == 35 and all(t in NEAR for t in list(_fp.values()) + list(_fn.values()))
assert _fp[3] == (8, 5) and _fn[3] == (11, 7) and _fp[29] == (75235, 47468) and _fn[29] == (50508, 31867)

# The first step: the tail of every first crossing (m <= 20) is a word of first crossings whose ratios' product first falls below 2/3 at its end;
#   the tightest tail for m <= 20 is 1101100 (class of 59, depth 21, more than (59+1)/3 = 20 needed)
def _fc(j, k, u, v, word, out):
    W = 1 << j
    for s_ in (0, 1):
        u2, v2 = (u, v) if (v & 1) == s_ else (u + W, v + 3 ** k)
        v3, k3 = (v2 >> 1, k) if s_ == 0 else ((3 * v2 + 1) >> 1, k + 1)
        if (1 << (j + 1)) > 3 ** k3: out.append((word + (s_,), u2, v3))
        elif j + 1 < 20: _fc(j + 1, k3, u2, v3, word + (s_,), out)
_all = []; _fc(0, 0, 0, 0, (), _all); _tight = None
for (w, u, v) in _all:
    if len(w) < 2: continue
    assert w[0] == 1 and u > v or len(w) == 2
    tail = w[1:]; start = 0; kk = 0; accW = accM = 1; ends = []
    for j, s_ in enumerate(tail):
        kk += s_
        assert j + 1 == len(tail) or 3 * accM * 3 ** kk > 2 * accW * (1 << (j + 1 - start))      # the ratio of x_1 stays above 2/3 before the end
        if 3 ** kk < (1 << (j + 1 - start)):
            accW <<= j + 1 - start; accM *= 3 ** kk; ends.append(j + 1); start = j + 1; kk = 0
    assert start == len(tail) and 3 * accM < 2 * accW
    Ws, Ms, us, vs, Cs = _class(tail)
    if T(u) == us:                                                                              # carry 0: gap iff 3 Delta_s > u_s + 1
        assert (u > v) == (3 * (us - vs) > us + 1)
        if _tight is None or _Fr(3 * (us - vs), us + 1) < _tight[0]: _tight = (_Fr(3 * (us - vs), us + 1), tail, us, vs)
assert _tight[1] == (1, 1, 0, 1, 1, 0, 0) and _tight[2:] == (59, 38)
_m = min((_Fr(u - v, u + 1), u, v) for (w, u, v) in _all if len(w) >= 3)
assert _m == (_Fr(1, 40), 39, 38) and T(39) == 59 and (2 * 59 - 1) // 3 == 39 and 59 - 38 == 21 and (59 + 1) // 3 == 20   # the tightest case, m <= 20 here

# the equipoise at m = 2: the one first crossing is the class of 1, whose offset IS the least member (the cycle {1, 2})
assert _class((1, 0)) == (4, 3, 1, 1, 1) and (4 - 3) * 1 == 1 and T(1) == 2 and T(2) == 1

# ---------------------------------------------------------------------------------------------------------------
# The computed ranges of the paper, reproduced here (about one minute).
# (a) Sweep of |x| <= 2^29. Classes are grown one step at a time; a class is kept while no prefix has positive mass.
#     A class that reaches positive mass at length L <= 28 is a first crossing: its least start must descend there
#     (then every start u + 2^L q does, since v + 3^k q < u + 2^L q), except the class of 1, the cycle {1, 2}.
_act, _fc, _tight28 = [(1, 2, 3)], 0, None
_odd_count = {3**k:k for k in range(29)}
for _L in range(2, 29):
    _Wp, _Wc, _nxt = 1 << (_L - 1), 1 << _L, []
    for _u, _v, _M in _act:
        _d = _v & 1
        if _M > _Wc:
            _nxt.append((_u + _d * _Wp, (_v + _d * _M) >> 1, _M))
        else:
            _fc += 1; _uu, _vv = _u + _d * _Wp, (_v + _d * _M) >> 1
            assert _vv < _uu or (_L, _uu, _vv) == (2, 1, 1)
            _mu = _Wc - _M; _Cc = _Wc * _vv - _M * _uu; _kk = _odd_count[_M]
            assert 3 ** _kk == _M
            _Dd = (-_Cc * pow(_Wc, -1, _mu)) % _mu if _mu > 1 else 0          # the descent modulo the mass
            assert (_uu - _vv - _Dd) % _mu == 0 and -_kk < 3 * (_uu - _vv) and _uu - _vv < _mu
            if _L >= 3: assert 1 <= _Dd and 3 * _Dd <= 3 * _mu - _kk and _uu - _vv == _Dd   # outside the sliver: the descent is the residue
            _dec = -(-_Cc // _Wc)                                                          # the decrement: rungs of 2^m under the offset
            assert _uu - _vv == -(-(_mu * _uu) // _Wc) - _dec and (_mu * _uu - _Cc) % _Wc == 0 and 1 <= _dec and 3 * _dec <= _kk + 3
            assert _uu - _vv == (_mu * _uu) // _Wc - _Cc // _Wc and _Cc // _Wc == _dec - 1 and 3 * (_dec - 1) < _kk
            _decmax = max(globals().get("_decmax", 0), _dec)
            if _mu > 1:                                                                    # the two aliases have opposite parity; the arrival's parity separates them
                _dl = _vv & 1
                assert _dl == ((_Cc + _M * _uu) >> _L) & 1 and (_M * (_uu - _vv) - (_mu * _dl - _Cc)) % (2 * _mu) == 0
                assert [_x for _x in (_Dd, _Dd - _mu) if -_kk < 3 * _x and (_x + _dl) % 2 == 1] == [_uu - _vv]
            _y = (3 * _uu + 1) // 2; _us, _xi = _y % _Wp, _y // _Wp; _vs = _vv - _xi * (_M // 3)   # whole/sub return: tail s, carry xi
            assert 0 <= _xi < 3 and 3 * (_uu - _vv) == 3 * (_us - _vs) - (_us + 1) + _xi * (_Wc - _M)
            if (_L, _uu) == (5, 11): assert (_us, _vs, _xi, _Wc - _M) == (1, 1, 1, 5)
            if _L >= 3 and (_tight28 is None or (_uu - _vv) * (_tight28[1] + 1) < (_tight28[1] - _tight28[2]) * (_uu + 1)):
                _tight28 = (_L, _uu, _vv)
        _y = _v + (1 - _d) * _M
        _nxt.append((_u + (1 - _d) * _Wp, (_y >> 1) + _y + 1, 3 * _M))
    _act = _nxt
assert _decmax == 5
assert _fc == 502522 + 1 and _tight28 == (8, 39, 38)       # first crossings with 2 <= m <= 28; tightest: start 39, down 1 of 40
#     Every start below 2^29 not settled above lies in a kept class: follow both lifts to the first positive mass.
_W0, _longest = 1 << 28, 0
for _u, _v, _M in _act:
    for _q in (0, 1):
        _x0, _x, _W, _Mc, _m = _u + _q * _W0, _v + _q * _M, _W0, _M, 28
        while _Mc > _W:
            _r = _x & 1; _x = (_x >> 1) + _r * (_x + 1); _W += _W; _m += 1
            if _r: _Mc += _Mc + _Mc
        assert _x < _x0                                     # sigma = tau for every 2 < x_0 < 2^29
        _longest = max(_longest, _m)
assert _longest == 395
#     Negative side: a start with a prefix of positive mass ends nearer zero (Theorem 2); the kept classes are followed
#     until they pass their start. Those that return to it are the members nearest zero of the cycles.
_rets = set()
for _u, _v, _M in _act:
    for _q in (1, 2):
        _x0, _x = _u - _q * _W0, _v - _q * _M
        while _x < _x0:
            _r = _x & 1; _x = (_x >> 1) + _r * (_x + 1)
        if _x == _x0: _rets.add(_x0)
assert _rets == {-1, -5, -17}
# (b) Beyond 2^29: the lengths the hurdle (Theorem 6) and Theorem 8(ii) settle for members and starts >= 2^29.
_W29, _Wd, _Md, _kd = 1 << 29, 1, 1, 0
for _L in range(1, 75236):
    _Wd += _Wd
    while 3 * _Md < _Wd:
        _Md *= 3; _kd += 1
    _pos = 3 * (_Wd - _Md) * _W29 >= _kd * _Wd              # no positive cycle of length L with z >= 2^29
    _des = 3 * (_Wd - _Md) * _W29 > _kd * _Md               # x_0 >= 2^29 > k 3^k / 3 mu: sigma = tau at a first crossing of length L
    _neg = ((3 * _Md - _Wd) * _W29 > (_L - _kd - 1) * 3 * _Md) or ((2 * _W29 + 1) * (3 * _Md - _Wd) > (_L - _kd - 1) * 3 * _Md)  # no negative cycle of length L with w >= 2^29: staircase bound OR crude Theorem 6 (neither governs alone)
    if _L <= 75234: assert _pos and _des
    else: assert not _pos and (_L, _kd) == (75235, 47468)
    if _L <= 50507: assert _neg
    elif _L == 50508: assert not _neg and (_L, _kd + 1) == (50508, 31867)
# (b') The same limits from log_2 3 in fixed point (200 fractional bits, bracketed), so that they can be carried to the range 2^40
#      of sweep.c without 17-million-bit integers. With delta = L - k*beta: (2^L - 3^k)/3^k = 2^delta - 1 >= delta ln 2 and
#      (2^L - 3^k)/2^L = 1 - 2^-delta >= delta ln 2 (1 - delta ln 2 / 2); the same on the other side with delta' = (k+1)*beta - L.
def _reach(X, LMAX):
    from decimal import Decimal as _Dec, getcontext as _gc
    Fb = 200
    _gc().prec = 120; B_lo = int((_Dec(3).ln() / _Dec(2).ln()) * (1 << Fb))
    _gc().prec = 140; assert int((_Dec(3).ln() / _Dec(2).ln()) * (1 << Fb)) == B_lo
    LN2 = int(_Dec(2).ln() * (1 << Fb)) - 1; _gc().prec = 120
    B_hi = B_lo + 1; des = pos = neg = None; kB_lo = kB_hi = k = 0
    for L in range(1, LMAX + 1):
        LF = L << Fb
        while kB_hi + B_hi < LF: k += 1; kB_lo += B_lo; kB_hi += B_hi
        assert kB_lo + B_lo > LF                                   # k is the greatest with 3^k < 2^L
        dl = ((LF - kB_hi) * LN2) >> Fb
        if des is None and not (3 * X * dl > (k << Fb)): des = L
        if pos is None and not (3 * X * (dl - ((dl * dl) >> (Fb + 1)) - 1) >= (k << Fb)): pos = L
        dl2 = ((kB_lo + B_lo - LF) * LN2) >> Fb
        if neg is None and not ((X * (dl2 - ((dl2 * dl2) >> (Fb + 1)) - 1) > ((L - k - 1) << Fb)) or ((2 * X + 1) * (dl2 - ((dl2 * dl2) >> (Fb + 1))) > ((L - k - 1) << Fb))): neg = L
        if des and pos and neg: break
    return des, pos, neg
assert _reach(1 << 29, 80000) == (75235, 75235, 50508)             # agrees with the exact integers of (b)
assert _reach(1 << 40, 17100000) == (17087915, 17087915, 9538065)  # the limits for the range of sweep.c (negative, elementary joint: staircase OR crude Theorem 6; Thm 6 binds, excluding through 9,538,064)
# (b'') The sharp negative limit by Denjoy-Koksma. Appendix C: 3 S(L+1,k)/3^k = sum_{i<k} 2^{-{i beta}}, beta = log_2 3.
#       Over convergent-denominator blocks this Birkhoff sum of f(x)=2^{-x} obeys |sum - k/(2 ln 2)| <= (blocks) Var(f),
#       Var(f) = f(0) - f(1^-) = 1/2. On the negative mediants L = 176251 + 301994 t, k = 111202 + 190537 t, the two
#       denominators are consecutive convergents of log_2 3, so k = q_{n-1} + t q_n splits into t+1 blocks and
#       g(k) = sum_{i<k} 2^{-{i beta}} <= k/(2 ln 2) + (t+1)/2. Then w <= S/(3^k - 2^L) - 1 = g(k)/(3(1 - 2^{-d'})) - 1
#       with d' = k beta - L. The certified upper bound on w first reaches 2^40 at t = 34, L = 10,444,047: no negative
#       cycle of length <= 10,444,046 has w >= 2^40 (the block error 17 is nine orders below the 5.4e10 crossing margin).
def _neg_sharp(X):
    from decimal import Decimal as _D, getcontext as _g
    _g().prec = 80
    beta = _D(3).ln() / _D(2).ln(); ln2 = _D(2).ln(); mean = 1 / (2 * ln2)
    x = beta; pq = []                                             # partial quotients of log_2 3
    for _ in range(16):
        ai = int(x); pq.append(ai); fr = x - ai
        if fr == 0: break
        x = 1 / fr
    q0, q1 = 0, 1; conv = [1]                                     # convergent denominators
    for ai in pq[1:]:
        q0, q1 = q1, ai * q1 + q0; conv.append(q1)
    assert 111202 in conv and conv[conv.index(111202) + 1] == 190537   # consecutive convergents (q_12, q_13)
    for t in range(0, 60):
        L = 176251 + 301994 * t; k = 111202 + 190537 * t
        d = _D(k) * beta - _D(L)
        if (_D(k) * mean + _D(t + 1) / 2) / (3 * (1 - (_D(-d) * ln2).exp())) - 1 >= _D(X): return L
assert _neg_sharp(1 << 40) == 10444047  # excluded through 10,444,046 (Denjoy-Koksma certificate; supersedes the elementary 9,538,064)
# (c) Partial quotients of log_2 3 to denominators above 10^150, computed at two precisions that must agree.
def _cf(prec):
    from decimal import Decimal as _Dec, getcontext as _gc
    _gc().prec = prec
    x = _Dec(3).ln() / _Dec(2).ln(); out = []; h0, k0, h1, k1 = 0, 1, 1, 0
    while k1 <= 10 ** 150:
        a = int(x); out.append(a); x = 1 / (x - a)
        h0, k0, h1, k1 = h1, k1, a * h1 + h0, a * k1 + k0
    _gc().prec = 120
    return out
_cfa, _cfb = _cf(520), _cf(640)
assert _cfa == _cfb and _cfa[:8] == [1, 1, 1, 2, 2, 3, 1, 5] and _cfa[:15] == _cfq
_h0, _k0, _h1, _k1 = 1, 0, _cfa[0], 1                      # the convergent m/k = _h1/_k1; _a is the partial quotient after it
for _i, _a in enumerate(_cfa[1:], 1):
    if _i % 2 == 0:                                         # contracting side, 2^m > 3^k: require mu >= 2k/3
        if _k1 <= 2000: assert 2 ** _h1 > 3 ** _k1 and 3 * (2 ** _h1 - 3 ** _k1) >= 2 * _k1
        else: assert _a < 10 ** 6                           # far below 3^(k+1) ln 2 / 2k^2 - 2 for k > 2000
    _h0, _k0, _h1, _k1 = _h1, _k1, _a * _h1 + _h0, _a * _k1 + _k0
assert _k1 > 10 ** 150 and max(_cfa) < 10 ** 6

# (d) The conjecture as one comparison (Theorem 8 by contraposition): a start that fails at its first crossing has (a + 2) k^2 > 2 x_0,
#     a = the partial quotient after m/k if m/k is a convergent of log_2 3, else 1. Chain k 3^k / 3 mu < (a + 2) k^2 / 2 for every
#     first-crossing pair (m, k) with m <= 3000, in exact integers; then the starts where the comparison fails.
_conv_a = {}; _h0, _k0, _h1, _k1 = 1, 0, _cfa[0], 1
for _a in _cfa[1:40]:
    _conv_a[(_h1, _k1)] = _a
    _h0, _k0, _h1, _k1 = _h1, _k1, _a * _h1 + _h0, _a * _k1 + _k0
from math import gcd as _gcd
def _a_of(m, k):
    g = _gcd(m, k); return _conv_a.get((m // g, k // g), 1)
_Wd, _Md, _kd = 1, 1, 0
for _L in range(1, 3001):
    _Wd *= 2
    while 3 * _Md < _Wd: _Md *= 3; _kd += 1
    if 2 * _Md > _Wd and _kd: assert 2 * _kd * _Md < 3 * (_Wd - _Md) * (_a_of(_L, _kd) + 2) * _kd * _kd
_viol = []
for _x0 in range(3, 250001, 2):
    _x, _W, _M, _m, _k = _x0, 1, 1, 0, 0
    while _W <= _M or _m == 0:
        if _x & 1: _x = (3 * _x + 1) // 2; _M *= 3; _k += 1
        else: _x //= 2
        _W *= 2; _m += 1
    assert _x < _x0 and _k <= 347
    if (_a_of(_m, _k) + 2) * _k * _k > 2 * _x0: _viol.append(_x0)
assert len(_viol) == 27 and _viol[-1] == 2111 and 4 * 347 * 347 <= 2 * 250001   # above 250,000 and below 2^40: k <= 347 and a <= 2

# (e) The mass shared by the two faces, on every vector of length <= 14: Delta + Delta-bar = mu, W Delta = mu u - C,
#     W Delta-bar = mu u-bar + Z, Z = M u-bar - W v-bar (the run read backward on the complement); Delta-bar > 0 when mu > 0.
for _L in range(1, 15):
    for _w in product((0, 1), repeat=_L):
        _W, _M, _u, _v, _C = _class(_w); _mu = _W - _M; _Z = _C + _mu; _ub, _vb = _W - 1 - _u, _M - 1 - _v
        assert _C == _W * _v - _M * _u and _Z == _M * _ub - _W * _vb
        assert (_u - _v) + (_ub - _vb) == _mu and _W * (_u - _v) == _mu * _u - _C and _W * (_ub - _vb) == _mu * _ub + _Z
        assert _mu < 0 or _ub - _vb > 0
        for _q in (-2, -1, 0, 1, 3):                                   # (7) in whole numbers, on both scales, every start, either sign of the mass
            _x0, _xL = _u + _W * _q, _v + _M * _q; _D = _x0 - _xL
            assert _D == (_mu * _x0) // _W - _C // _W == (_mu * _xL) // _M - _C // _M
            if abs(_mu) > 1: assert (_W * _D + _C) % _mu == 0

# (f) The residue is the numeral of (6) read modulo mu: Delta = -(sum over odd places 2^{d_i} 3^{-(i+1)}) (mod mu), every vector of
#     positive mass with an odd step, length <= 14; and W = M (mod mu).
for _L in range(2, 15):
    for _w in product((0, 1), repeat=_L):
        _W, _M, _u, _v, _C = _class(_w); _mu = _W - _M
        if _mu <= 1 or _M == 1: continue
        _i3 = pow(3, -1, _mu); _N = 0; _p = _i3
        for _j, _s in enumerate(_w):
            if _s: _N += (1 << _j) * _p; _p = _p * _i3 % _mu
        assert (_W - _M) % _mu == 0 and (_u - _v + _N) % _mu == 0

# (g) The label of Section 4 is linear, and b_j ^ r_j ^ delta_j = 0 at every place: label(start digits) = label(record) ^ label(arrival
#     parities), on every vector of length 8 and 16 (delta_j = parity of the least start's arrival after j steps).
def _lab2(word):
    p_ = s_ = 0
    for j_, b_ in enumerate(word):
        if b_: s_ ^= j_; p_ ^= 1
    return p_, s_
for _L in (8, 16):
    for _u in range(1 << _L):
        _x = _u; _rw = []
        for _j in range(_L):
            _r = _x & 1; _rw.append(_r); _x = (_x >> 1) + _r * (_x + 1)
        # delta_j from the balance itself: parity of the arrival of the least start of the length-j prefix
        _vj = 0; _Mj = 1; _dw = []
        for _j in range(_L):
            _d = _vj & 1; _dw.append(_d)
            if _d != _rw[_j]: _vj += _Mj
            if _rw[_j]: _vj = (3 * _vj + 1) >> 1; _Mj *= 3
            else: _vj >>= 1
        _ub = [(_u >> _j) & 1 for _j in range(_L)]
        assert all(_ub[_j] ^ _rw[_j] ^ _dw[_j] == 0 for _j in range(_L))
        _a, _b, _c = _lab2(_ub), _lab2(_rw), _lab2(_dw)
        assert _a == (_b[0] ^ _c[0], _b[1] ^ _c[1])

# the same run in ratio: each face exact on one kind of step, bent on the other; the offsets are the bends
from fractions import Fraction as _Fq
for _x0 in list(range(1, 300)) + list(range(-300, -1)):
    for _Lq in (1, 2, 5, 9, 14):
        _x, _Wq, _Mq, _Cq, _P, _Pb = _x0, 1, 1, 0, _Fq(1), _Fq(1)
        for _ in range(_Lq):
            if _x & 1: _P *= _Fq(3 * _x + 1, 3 * _x); _Cq = 3 * _Cq + _Wq; _Mq *= 3
            else: _Pb *= _Fq(-1 - _x - 1, -1 - _x)
            _Wq *= 2; _x = T(_x)
        assert _Wq * _x == _Mq * _x0 * _P and _Wq * (-1 - _x) == _Mq * (-1 - _x0) * _Pb
        assert _Cq == _Mq * _x0 * (_P - 1) and _Cq + _Wq - _Mq == -_Mq * (-1 - _x0) * (_Pb - 1)
assert _Fq(5, 7) == _Fq(81, 128) * _Fq(22, 21) * _Fq(34, 33) * _Fq(52, 51) * _Fq(40, 39)
# the ninth-root bound on the bend: the odd values after x0 are distinct, above x0 and prime to 6
import math as _mt
for _x0 in range(3, 1 << 16, 2):
    _x, _Wq, _Mq, _mq, _kq, _odd, _lp = _x0, 1, 1, 0, 0, [], 0.0
    while _Wq <= _Mq or _mq == 0:
        if _x & 1: _odd.append(_x); _lp += _mt.log1p(1 / (3 * _x)); _x = (3 * _x + 1) // 2; _Mq *= 3; _kq += 1
        else: _x //= 2
        _Wq *= 2; _mq += 1
    _rest = sorted(_odd[1:])
    assert len(set(_odd)) == _kq and all(_y % 3 and _y >= _x0 + 3 * (_i + 1) - 2 for _i, _y in enumerate(_rest))
    assert _lp <= 1 / (3 * _x0) + _mt.log((_x0 + 3 * _kq - 5) / (_x0 - 2)) / 9 + 1e-12
_oct = {}
for _x0 in range(64, 1 << 17):
    _x, _Wq, _Mq, _mq = _x0, 1, 1, 0
    while _Wq <= _Mq or _mq == 0:
        if _x & 1: _x = (3 * _x + 1) // 2; _Mq *= 3
        else: _x //= 2
        _Wq *= 2; _mq += 1
    _r = _Fq(_Wq * _x - _Mq * _x0, (_Wq - _Mq) * _x0); _j = _x0.bit_length() - 1
    assert _r < 1
    if _r > _oct.get(_j, (0,))[0]: _oct[_j] = (_r, _x0, _mq)
assert [(_oct[_j][1], _oct[_j][2]) for _j in (6, 8, 10, 12, 16)] == [(79, 8), (495, 27), (1147, 8), (4591, 65), (71451, 65)]
assert [round(float(_oct[_j][0]), 4) for _j in (6, 8, 10, 12, 16)] == [0.2522, 0.0922, 0.0214, 0.0444, 0.0029]
assert all(_oct[_j][2] in (46, 65) for _j in range(11, 17))
# the Appendix: threshold records, the worked run of 7, the convergent at the limit
_recX = []; _topX = -1; _Wd, _Md, _kd = 1, 1, 0
for _L in range(1, 486):
    _Wd *= 2
    while 3 * _Md < _Wd: _Md *= 3; _kd += 1
    if _kd and 2 * _Md > _Wd:
        _xs = _Sst(_L, _kd) // (_Wd - _Md)
        if _xs > _topX: _topX = _xs; _recX.append((_L, _xs))
assert _recX == [(2, 1), (5, 4), (8, 24), (27, 108), (46, 281), (65, 867), (149, 2419), (233, 4862), (317, 9266), (401, 19584), (485, 72058)], _recX
_o7 = [7]
while len(_o7) < 8: _o7.append(T(_o7[-1]))
assert _o7 == [7, 11, 17, 26, 13, 20, 10, 5] and (47 * 7) // 128 - 73 // 128 == 2 == (47 * 5) // 81 - 73 // 81 and (128 - 1 - 7) - (81 - 1 - 5) == 45
_hq, _kq, _h1, _k1 = 1, 0, 1, 1
for _aq in _cfa[1:16]: _hq, _kq, _h1, _k1 = _h1, _k1, _aq * _h1 + _hq, _aq * _k1 + _kq
assert (_h1, _k1) == (17087915, 10781274) and len(_cfa) == 294, len(_cfa)

# at every time of positive mass: where a trajectory stands at or above its start (starts below 2^15 hold every case found below 2^30)
_ret = {}; _topret = 0
for _x0 in range(3, 1 << 15):
    _x, _Wq, _Mq, _Lq, _kq, _ymin = _x0, 1, 1, 0, 0, _x0
    while _x != 1:
        _ymin = min(_ymin, _x)
        if _x & 1: _x = (3 * _x + 1) // 2; _Mq *= 3; _kq += 1
        else: _x //= 2
        _Wq *= 2; _Lq += 1
        if _Wq < _Mq: assert _x > _x0
        elif _x >= _x0:
            _ret[(_Lq, _kq)] = _ret.get((_Lq, _kq), 0) + 1; _topret = max(_topret, _x0)
            assert (_a_of(_Lq, _kq) + 2) * _kq * _kq > 2 * _ymin
_bad2 = []
for _x0 in range(3, 220001, 2):
    _x, _Wq, _Mq, _mq, _kq = _x0, 1, 1, 0, 0
    while _Wq <= _Mq or _mq == 0:
        if _x & 1: _x = (3 * _x + 1) // 2; _Mq *= 3; _kq += 1
        else: _x //= 2
        _Wq *= 2; _mq += 1
    if 3 * (_a_of(_mq, _kq) + 2) * _kq * (_mq - _kq) > 4 * _x0: _bad2.append(_x0)
assert len(_bad2) == 27 and _bad2[-1] == 2111 and 12 * 347 * 203 < 4 * 211324           # the two-count comparison: the same 27 starts
assert _ret == {(8, 5): 5, (27, 17): 50, (46, 29): 231, (54, 34): 2, (65, 41): 244, (73, 46): 56, (92, 58): 5} and _topret == 4614 and sum(_ret.values()) == 593

# ---------- every length (Rhin's measure m ln 2 - k ln 3 >= m^(-13.3)), the uniform constant, and the six laws of Appendix B
import math as _m2
# direct, every first-crossing length below 400: mu >= k + 1 (k >= 2), X* < 2^m/6 (k >= 2); from the measure beyond
_Mk = 1
for _k in range(1, 252):
    _Mk *= 3; _mm = _Mk.bit_length(); _mu = (1 << _mm) - _Mk; _S = _Sst(_mm, _k)
    if _k >= 2: assert _mu >= _k + 1 and 6 * _S < (1 << _mm) * _mu and 3 * _S <= _k * _Mk
    if _k >= 2: assert 6 * _mu * _mu > (1 << _mm) and _mu >= 1 << (_mm - _k)
    assert _mm * _m2.log(2) - _k * _m2.log(3) >= _mm ** -13.3 or _mm > 60          # the measure itself, where floats resolve it
assert all(2 ** (_m - 1) > (_m + 1) * _m ** 13.3 for _m in range(100, 400))         # mu >= 3^k m^(-13.3) > k + 1 once m >= 100
assert all(6 * 2 ** (2 * _m - 2) > 2 ** _m * _m ** 26.6 for _m in range(220, 400))               # 6 mu^2 > 2^m once m >= 220
assert all(2 ** _m > 2 * _m * _m ** 13.3 for _m in range(120, 400))                 # k m^13.3/3 < 2^m/6 once m >= 120
assert _m2.log(2) > 14.3 / 100                                                      # and both left sides double while the right grow by less
assert (964 + 2) // 2 == 483
# cycles: residues of the extreme members
for _cyc in ([1, 2], [-5, -7, -10], _o17[:11]):
    assert all(_x % 3 for _x in _cyc)
    if _cyc[0] < 0: assert min(-1 - _x for _x in _cyc) % 4 == 0
# Lemmas 1, 2, the anatomy: all first crossings with 4 <= m <= 26 (190,067), by classes
_act = [(0, 0, 1)]; _tot = _e0 = _rg = _both = 0; _minD = None; _fcw = {}
for _L in range(1, 27):
    _Wp, _Wc, _nxt = 1 << (_L - 1), 1 << _L, []
    for _u, _v, _M in _act:
        for _b in (0, 1):
            _uu, _pre = _u + _b * _Wp, _v + _b * _M
            if _pre & 1: _v2, _M2 = (3 * _pre + 1) >> 1, 3 * _M
            else: _v2, _M2 = _pre >> 1, _M
            if _Wc <= _M2: _nxt.append((_uu, _v2, _M2)); continue
            if _L < 4: continue
            _mu = _Wc - _M2; _C = _Wc * _v2 - _M2 * _uu; _D = _uu - _v2
            _xi = T(_uu) >> (_L - 1); _us = T(_uu) - (_xi << (_L - 1))
            assert _xi == (3 * _uu + 1) >> _L and (_v & 1) == _b == (2 * _uu) >> _L and _xi in (0, 1, 2)      # Law 1
            assert _uu - _C // _mu == -((-_Wc * _D) // _mu) and _v2 - _C // _mu == -((-_M2 * _D) // _mu)     # the third scale
            assert (_C + _mu < _mu * (_uu + 1)) == (_D > 0)                                                 # the other face: Z < mu (u + 1)
            _kc = _odd_count[_M2]; assert 3 ** _kc == _M2 and 2 * _C + _mu < (_L - _kc) * _M2 and 3 * _C <= _kc * _M2   # both count bounds on the offset
            _tot += 1; _f0 = _xi == 0; _r1 = _C // _Wc >= 1
            if _f0: assert _b == 0
            _e0 += _f0; _rg += _r1; _both += _f0 and _r1
            if _f0 and _r1: _minD = _D if _minD is None else min(_minD, _D)
            if _L <= 16: _fcw[(_L, _uu)] = (_v2, _M2, _C)
    _act = _nxt
assert (_tot, _e0, _rg, _both, _minD) == (190067, 63230, 160350, 53322, 3)
# Law 1 at every cut, Law 2 for every admissible move, lengths to 13
def _isfc(_w):
    _k = 0
    for _j, _r in enumerate(_w):
        _k += _r
        if 2 ** (_j + 1) > 3 ** _k: return _j == len(_w) - 1
    return False
for _Lw in range(4, 14):
    _F = [_w for _w in __import__("itertools").product((0, 1), repeat=_Lw) if _isfc(_w)]; _Fs = set(_F)
    for _w in _F:
        _u, _v, _W, _M = pair(_w); _mu = _W - _M; _kk = sum(_w)
        for _cut in range(1, _Lw):
            _ua, _va, _Wa, _Ma = pair(_w[:_cut]); _ub, _vb, _Wb, _Mb = pair(_w[_cut:])
            assert _u == _ua + _Wa * (_u // _Wa) and _v == _vb + _Mb * (_v // _Mb) and _va + _Ma * (_u // _Wa) == _ub + _Wb * (_v // _Mb)
        _us, _vs, _Ws, _Ms = pair(_w[1:]); _xi = (3 * _u + 1) >> _Lw
        if _w == (1,) * _kk + (0,) * (_Lw - _kk): assert _u - _v >= 1
        assert 3 * (_u - _v) == 3 * (_us - _vs) - (_us + 1) + _xi * _mu
        _odd = [_j for _j, _r in enumerate(_w) if _r]
        for _i, _j in enumerate(_odd):
            if _j + 1 < _Lw and _w[_j + 1] == 0:
                _w2 = _w[:_j] + (0, 1) + _w[_j + 2:]
                if _w2 in _Fs:
                    _u2, _v2, _, _ = pair(_w2); _md = 1 << (_Lw - _j); _t3 = 3 ** (_i + 1)
                    _g = (-pow(_t3, -1, _md)) % _md; _bb = (1 + _t3 * _g) // _md
                    assert 1 <= _g < _md and 1 <= _bb < _t3 and _md * _bb - _t3 * _g == 1
                    _nu = (_u + (1 << _j) * _g) // _W
                    assert _nu in (0, 1) and _u2 == _u + (1 << _j) * _g - _nu * _W and _v2 == _v + 3 ** (_kk - 1 - _i) * _bb - _nu * _M
                    assert _t3 * ((1 << _j) * _g - 3 ** (_kk - 1 - _i) * _bb) == _mu * _bb - (1 << _j)
                    assert (1 << _j) * _g - 3 ** (_kk - 1 - _i) * _bb >= 1
# Law 3: thresholds split (every split of k <= 120 into two parts of positive mass at their first-crossing lengths or longer)
_Ss = [0]; _p3 = 1
for _i in range(0, 121):
    _Ss.append(3 * _Ss[-1] + (1 << (0 if _i == 0 else _p3.bit_length() - 1))); _p3 *= 3
for _k in range(2, 121):
    _mm = (3 ** _k).bit_length(); _mu = (1 << _mm) - 3 ** _k
    for _k1 in range(1, _k):
        _k2 = _k - _k1
        for _m1 in range((3 ** _k1).bit_length(), _mm):
            _m2x = _mm - _m1; _mu1 = (1 << _m1) - 3 ** _k1; _mu2 = (1 << _m2x) - 3 ** _k2
            if _mu1 <= 0 or _mu2 <= 0: continue
            assert _Ss[_k] <= 3 ** _k2 * _Ss[_k1] + (1 << _m1) * _Ss[_k2] and _mu == 3 ** _k2 * _mu1 + (1 << _m1) * _mu2
            assert _Fq(_Ss[_k], _mu) <= max(_Fq(_Ss[_k1], _mu1), _Fq(_Ss[_k2], _mu2))
    for _n in (2, 3):
        assert _Ss[_n * _k] // ((1 << (_n * _mm)) - 3 ** (_n * _k)) <= _Ss[_k] // _mu if _n * _k <= 120 and (1 << (_n * _mm - 1)) < 3 ** (_n * _k) else True
# Law 4: the weight that has not crossed, depth to 40
_dp = {0: 1}; _leaf = _Fq(0)
for _n in range(1, 41):
    _nd = {}
    for _kp, _c in _dp.items():
        for _b in (0, 1):
            _kc = _kp + _b
            if (1 << _n) > 3 ** _kc: _leaf += _Fq(_c * ((1 << _n) - 3 ** _kc), 4 ** _n)
            else: _nd[_kc] = _nd.get(_kc, 0) + _c
    _dp = _nd
    _un = _Fq(sum(_c * (3 ** _kc - (1 << _n)) for _kc, _c in _dp.items()), 4 ** _n)
    assert _leaf == _un and (_n < 2 or _un >= _Fq(5, 16)) and sum(_dp.values()) ** 2 * 16 ** _n < 4 ** _n * 15 ** _n
# Law 4, the offsets: sum over crossed of C/4^m + over uncrossed of C/4^n = (1/4) sum_{j<n} |I_j|/2^j, and the same for Z; depth to 16
_actc = [(1, 1, 0)]; _lc = _lz = _Fq(0); _dens = _Fq(0)
for _n in range(1, 17):
    _dens += _Fq(len(_actc), 1 << (_n - 1)); _nx = []
    for _Wq, _Mq, _Cq in _actc:
        for _b in (0, 1):
            _M2, _C2 = (3 * _Mq, 3 * _Cq + _Wq) if _b else (_Mq, _Cq)
            if 2 * _Wq > _M2: _lc += _Fq(_C2, 4 ** _n); _lz += _Fq(_C2 + 2 * _Wq - _M2, 4 ** _n)
            else: _nx.append((2 * _Wq, _M2, _C2))
    _actc = _nx
    _uc = _Fq(sum(_c for _, _, _c in _actc), 4 ** _n); _uz = _Fq(sum(_c + _w - _mm2 for _w, _mm2, _c in _actc), 4 ** _n)
    assert _lc + _uc == _dens / 4 and _lz + _uz == _dens / 4
_dpm = {0: 1}; _mean = _Fq(1)
for _n in range(1, 400):
    _nd = {}
    for _kp, _c in _dpm.items():
        for _b in (0, 1):
            if (1 << _n) <= 3 ** (_kp + _b): _nd[_kp + _b] = _nd.get(_kp + _b, 0) + _c
    _dpm = _nd; _mean += _Fq(sum(_dpm.values()), 1 << _n)
assert abs(float(_mean) - 3.4927) < 1e-4
# the even reading of the comparison: its two ingredients at every odd start below 2^15
for _x0 in range(3, 1 << 15, 2):
    _x, _Wq, _Mq, _kq, _nq, _le = _x0, 1, 1, 0, 0, 0.0
    while _Wq <= _Mq or _Wq == 1:
        if _x & 1: _x = (3 * _x + 1) // 2; _Mq *= 3; _kq += 1
        else: _le += _m2.log1p(1 / (_x + 1)); _x //= 2; _nq += 1
        _Wq *= 2
    _mq = _kq + _nq; _Lam = _mq * _m2.log(2) - _kq * _m2.log(3)
    assert _le <= _nq / (_x0 + 1) and abs(_m2.log((_x + 1) / (_x0 + 1)) + _Lam - _le) < 1e-9 and _Lam * (_a_of(_mq, _kq) + 2) * _kq > _m2.log(2)
assert all((2 * _wq + 1) * (3 ** _kq - 2 ** _Lq) <= _nq * 3 ** _kq and (_wq < _nq * (3 * _kq + 1) / 2 or (_Lq, _kq) in ((1, 1), (3, 2))) for _wq, _Lq, _kq, _nq in ((4, 3, 2, 1), (16, 11, 7, 4)))
# the matrix of a run: E = I + g_E f, O = 3I + g_O f, R = 3^k I + g f; every vector of length <= 11
def _mm(_A, _B): return tuple(tuple(sum(_A[_i][_t] * _B[_t][_j] for _t in range(3)) for _j in range(3)) for _i in range(3))
def _ad(_A, _B, _c=1): return tuple(tuple(_A[_i][_j] + _c * _B[_i][_j] for _j in range(3)) for _i in range(3))
def _scm(_c, _A): return tuple(tuple(_c * _A[_i][_j] for _j in range(3)) for _i in range(3))
def _out(_g): return tuple((0, 0, _g[_i]) for _i in range(3))
def _mv(_A, _x): return tuple(sum(_A[_i][_j] * _x[_j] for _j in range(3)) for _i in range(3))
_I3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1)); _gE, _gO, _e3 = (0, 1, 1), (1, 0, -1), (1, 1, 0)
_Em = _ad(_I3, _out(_gE)); _Om = _ad(_scm(3, _I3), _out(_gO)); _Nm = _out(_e3)
assert _ad(_mm(_Om, _Em), _mm(_Em, _Om), -1) == _Nm and _ad(_Em, _Om) == _ad(_scm(4, _I3), _Nm)
def _runm(_w):
    _R = _I3
    for _r in _w: _R = _mm(_Om if _r else _Em, _R)
    return _R
for _Lw in range(1, 12):
    _totm = _scm(0, _I3)
    for _w in __import__("itertools").product((0, 1), repeat=_Lw):
        _R = _runm(_w); _u, _v, _W, _M = pair(_w); _C = _W * _v - _M * _u; _g = (_C, _C + _W - _M, _W - _M)
        assert _R == _ad(_scm(_M, _I3), _out(_g)) and _mv(_R, _g) == tuple(_W * _t for _t in _g)
        assert _g == tuple(_C * _gO[_i] + _g[1] * _gE[_i] for _i in range(3))
        for _q in (-2, 0, 3):
            _x0, _xL = _u + _W * _q, _v + _M * _q
            assert _mv(_R, (_x0, _x0 + 1, 1)) == (_W * _xL, _W * (_xL + 1), _W)
            assert _mv(_ad(_R, _scm(_W, _I3), -1), (_x0, _x0 + 1, 1)) == tuple(-_W * (_x0 - _xL) * _t for _t in _e3)
        assert _mm(((_W, 0, -_C), (0, _W, -_g[1]), (0, 0, _M)), _R) == _scm(_W * _M, _I3)
        _totm = _ad(_totm, _R)
    assert _totm == _ad(_scm(4 ** _Lw, _I3), _scm(_Lw * 4 ** (_Lw - 1), _Nm))
for _wa in __import__("itertools").product((0, 1), repeat=3):
    for _wb in __import__("itertools").product((0, 1), repeat=4):
        assert _runm(_wa + _wb) == _mm(_runm(_wb), _runm(_wa))
# Law 7: fall and rise of rho; the pairings; every vector of length <= 11, starts of both signs
for _Lw in range(1, 12):
    for _w in __import__("itertools").product((0, 1), repeat=_Lw):
        _u, _v, _W, _M = pair(_w); _C = _W * _v - _M * _u; _Z = _C + _W - _M
        _rho = _Fq(1); _fall = _rise = _Fq(0)
        for _r in _w:
            if _r: _fall += _rho / 3; _rho *= _Fq(2, 3)
            else: _rise += _rho; _rho *= 2
        assert _fall == _Fq(_C, _M) and _rise == _Fq(_Z, _M)
        for _q in (-3, -1, 0, 2):
            _x0 = _u + _W * _q; _xL = _v + _M * _q; _D = _x0 - _xL
            assert _W * _D == _x0 * _Z + (-1 - _x0) * _C and _M * _D == _xL * _Z + (-1 - _xL) * _C
            assert _W * _D == _x0 * (_W - _M) - _C == (_x0 + 1) * (_W - _M) - _Z and _M * _D == _xL * (_W - _M) - _C == (_xL + 1) * (_W - _M) - _Z
            if _x0 > 0:
                _x = _x0; _P = _Pb = _Fq(1)
                for _r in _w:
                    if _x & 1: _P *= _Fq(3 * _x + 1, 3 * _x)
                    else: _Pb *= _Fq(_x + 2, _x + 1)
                    _x = T(_x)
                _R = _Fq(_W, _M)
                assert (_P < _Pb < _R) if _xL < _x0 else (_R < _Pb < _P) if _xL > _x0 else (_P == _Pb == _R)
# Lemmas 5 and 6: order of the iterates where no return occurs; three places
_pairs = 0
for _x0 in range(4615, 9000):
    _xs = []; _x, _Lq, _kq = _x0, 0, 0
    while _x != 1 and _x >= 4615:
        _xs.append((_x, _Lq, _kq)); _kq += _x & 1; _x = T(_x); _Lq += 1
    for _i in range(len(_xs)):
        for _j in range(_i + 1, len(_xs)):
            _pairs += 1; assert (_xs[_j][0] < _xs[_i][0]) == (2 ** (_xs[_j][1] - _xs[_i][1]) > 3 ** (_xs[_j][2] - _xs[_i][2]))
for _x0 in (27, 703):
    _x, _Wq, _Mq, _Cq = _x0, 1, 1, 0
    for _Lq in range(1, 260):
        if _x & 1: _Cq = 3 * _Cq + _Wq; _Mq *= 3
        _Wq *= 2; _x = T(_x); _c = _Fq(_Cq, _Wq - _Mq)
        assert _x0 - _c == _Fq(_Wq * (_x0 - _x), _Wq - _Mq) and _x - _c == _Fq(_Mq * (_x0 - _x), _Wq - _Mq)
    assert abs(float(_c - _x)) < 1e-6

# Theorem 1: the carry on the complement; Law 7: the two products differ by the descent
def _uvE(_w):
    _W, _M = 2 ** len(_w), 3 ** sum(_w)
    for _u in range(_W):
        _x = _u
        for _b in _w:
            if (_x & 1) != _b: break
            _x = T(_x)
        else:
            return _u, _x, _W, _M
for _n1 in range(1, 6):
    for _n2 in range(1, 6):
        for _a in product((0, 1), repeat=_n1):
            for _b in product((0, 1), repeat=_n2):
                _ua, _va, _Wa, _Ma = _uvE(_a); _ub, _vb, _Wb, _Mb = _uvE(_b); _u, _v, _W, _M = _uvE(_a + _b)
                _eta, _xi = (_u - _ua) // _Wa, (_v - _vb) // _Mb
                assert _u == _ua + _Wa * _eta and _v == _vb + _Mb * _xi and 0 <= _eta < _Wb and 0 <= _xi < _Ma and _va + _Ma * _eta == _ub + _Wb * _xi
                _etab, _xib = ((_W - 1 - _u) - (_Wa - 1 - _ua)) // _Wa, ((_M - 1 - _v) - (_Mb - 1 - _vb)) // _Mb
                assert (_etab, _xib) == (_Wb - 1 - _eta, _Ma - 1 - _xi) and (_etab + _eta) % 2 == 1 and (_xib + _xi) % 2 == 0
for _x0 in range(1, 3000):
    _x, _P, _Pb = _x0, F(1), F(1)
    for _L in range(1, 40):
        if _x & 1: _P *= 1 + F(1, 3 * _x)
        else: _Pb *= 1 - F(1, -1 - _x)
        _x = T(_x)
        _W = 2 ** _L; _M = _W * _x / (_x0 * _P)          # M = 3^k, read back from the product
        assert _M.denominator == 1 and _Pb - _P == F(_W * (_x0 - _x), _M * _x0 * (_x0 + 1))
assert 3 * (964 + 2) <= 4 * 725

# ---------- Appendix B, Lemmas 1, 2, 4, 6 and 8 to 11; Appendix C, the closing statement in exact form
from math import gcd as _gcd
from decimal import Decimal as _Dec, getcontext as _gctx
def _mT(x): return (3 * x + 1) // 2 if x & 1 else x // 2
def _mTq(x, q): return (3 * x + q) // 2 if x & 1 else x // 2
# Verify the unknown-shift cell against actual signed trajectories, not just
# the affine equation used to derive it. The separate brute _uvE above and
# offset recurrence below remain independent checks of the canonical word.
def _actual_shift_word(x, q, length):
    w = []
    for _ in range(length):
        w.append(x & 1)
        x = _mTq(x, q)
    return tuple(w), x

for _Lq in range(1, 8):
    _Wq = 1 << _Lq
    for _wq in product((0, 1), repeat=_Lq):
        for _qq in (-13, -5, -1, 1, 3, 5, 13):
            _uq, _vq, _, _Mq = pair(_wq, _qq)
            for _tq in (-2, 0, 3):
                _xq = _uq + _tq * _Wq
                assert _actual_shift_word(_xq, _qq, _Lq) == (_wq, _vq + _tq * _Mq)
        for _xq in (-7, -1, 0, 1, 2, 9):
            _cellq = parameter_cell(_xq, _wq)
            _actualq = {q for q in range(1, _Wq, 2) if _actual_shift_word(_xq, q, _Lq)[0] == _wq}
            _predq = {q for q in range(1, _Wq, 2) if _cellq and q % _cellq[1] == _cellq[0]}
            assert _actualq == _predq
_obsq = [(x, _actual_shift_word(x, 5, length)[0]) for x, length in ((8, 5), (-3, 4), (7, 6))]
assert common_parameter_cell(_obsq) == (5, 64) == common_parameter_cell(reversed(_obsq))
assert common_parameter_cell([]) == (1, 2)
assert common_parameter_cell([(0, (0, 0, 0)), (1, (1, 0)), (1, (1, 1))]) is None

def _mC(w):
    C = 0; W = M = 1
    for r in w: C = C * (3 if r else 1) + r * W; W *= 2; M *= 3 if r else 1
    return C, W, M
def _mfc(x, q=1, cap=3000):
    y, W, M, w, xs = x, 1, 1, [], [x]
    while W <= M and len(w) < cap:
        b = y & 1; w.append(b); y = _mTq(y, q); xs.append(y); W *= 2; M *= 3 if b else 1
    if W <= M: raise RuntimeError(f"_mfc cap={cap} reached before crossing at x={x}, q={q}")
    return (tuple(w), xs, W, M)
_INFO = {}
# Lemmas 1, 8 (iii) and 9 at every cut of every first crossing with least start below 2^12
_cuts = 0
for _x in range(3, 1 << 12, 4):
    _w, _xs, _W, _M = _mfc(_x)
    if _x >= _W: continue
    _m = len(_w); _k = sum(_w); _mu = _W - _M; _z = _xs[-1]; _D = _x - _z; _C = _mC(_w)[0]
    assert all(_t > _x for _t in _xs[1:-1]) and all(_z <= _t for _t in _xs[1:-1]) and 0 <= _D < _mu
    _ki = 0; _prev = None; _sg = []
    for _i in range(1, _m):
        _ki += _w[_i - 1]; _a, _b = _w[:_i], _w[_i:]
        _ua, _va, _Wa, _Ma = pair(_a); _ub, _vb, _Wb, _Mb = pair(_b); _Ca = _mC(_a)[0]; _Cb = _mC(_b)[0]
        _eta, _xi = _x >> _i, _z // _Mb; _J = _va - _ub; _D0 = _ua - _vb
        assert (_x, _z) == (_ua + _Wa * _eta, _vb + _Mb * _xi) and _xs[_i] == _va + _Ma * _eta == _ub + _Wb * _xi
        assert _D - _D0 == _Wa * _eta - _Mb * _xi and _J == _Wb * _xi - _Ma * _eta and _Wa * _Wb - _Ma * _Mb == _mu
        assert _mu * _eta == _Wb * (_D - _D0) + _Mb * _J and _mu * _xi == _Ma * (_D - _D0) + _Wa * _J and _C == _Mb * _Ca + _Wa * _Cb
        assert _Wa < _Ma and _Wb > _Mb and (_J > 0 or _D >= _D0)
        _ca, _cb = F(_Ca, _Wa - _Ma), F(_Cb, _Wb - _Mb); assert F(_C, _mu) == _cb + F(_Mb * (_Ma - _Wa), _mu) * (_cb - _ca) >= _cb
        assert 0 <= _ub - _vb < _Wb - _Mb and _Wa - _Ma <= _ua - _va < 0                    # suffix and prefix settled
        _Q = _Wb * _Ma; _mug = _Ma * _Cb + _Wb * _Ca                                       # Law 9
        assert _mu * _xs[_i] == _mug + _D * _Q and 0 <= _xs[_i] < _Q and _xs[_i] % _Wb == _ub and _xs[_i] % _Ma == _va
        _r = F(_J, _Q); assert _prev is None or _r >= _prev; _prev = _r
        if _J == 0: assert _eta == 0 == _xi and _D == (_ua - _va) + (_ub - _vb)
        _cuts += 1
assert _cuts > 3000
# the times with both carries zero: counts below 2^20, and the start 27
_tot = _have = 0; _best = (F(0), 0)
for _x in range(3, 1 << 20, 4):
    _y, _W, _M, _k, _m, _kl = _x, 1, 1, 0, 0, []
    while _W <= _M:
        _kl.append(_k)
        if _y & 1: _M *= 3; _k += 1
        _W *= 2; _m += 1; _y = _mT(_y)
    if _x >= _W: continue
    _kl.append(_k); _tot += 1; _h = _x.bit_length()
    _last = max(_i for _i in range(_m + 1) if (1 << (_m - _i)) * (_y // 3 ** (_k - _kl[_i])) - 3 ** _kl[_i] * (_x >> _i) <= 0)
    _win = sum(1 for _i in range(_m + 1) if (_x >> _i) == 0 and _y < 3 ** (_k - _kl[_i]))
    assert _win == max(0, _last - _h + 1)
    if _win: _have += 1; _best = max(_best, (F(_win, _m + 1), _x))
    if _x == 27: assert (_win, _m + 1) == (46, 60)
assert (_tot, _have, _best[1]) == (31730, 6014, 27), (_tot, _have, _best)
# Law 2: at a first crossing with k >= 2 every odd step has 0 < e - f < mu; 2 mu^2 >= 2^m at every such length
for _x in range(3, 1 << 14, 4):
    _w, _xs, _W, _M = _mfc(_x)
    if _x >= _W: continue
    _i = 0; _mu = _W - _M
    for _j, _r in enumerate(_w):
        if _r:
            _i += 1; _t = pow(2, -(len(_w) - _j), 3 ** _i); assert 0 < _t * _mu - (1 << _j) < _mu * 3 ** _i
for _m in range(4, 301):
    _k = 0
    while 3 ** (_k + 1) < 2 ** _m: _k += 1
    if 2 ** (_m - 1) < 3 ** _k: assert 2 * (2 ** _m - 3 ** _k) ** 2 >= 2 ** _m
assert 2 ** 219 >= 220 ** 27                                # 2 (3^k m^-13.3)^2 >= 2^m from m = 220, by Rhin's measure
# Law 8 (i), (ii): closure for each sign of mass, and the factorization of vectors with every suffix of positive mass
def _settled(w):
    u, v, W, M = pair(w); mu = W - M
    return (0 <= u - v < mu) if mu > 0 else (mu <= u - v < 0)
_vs = [w for L in range(1, 7) for w in product((0, 1), repeat=L)]
for _a in _vs:
    for _b in _vs:
        _sa = _mC(_a); _sb = _mC(_b)
        if _settled(_a) and _settled(_b) and (_sa[1] > _sa[2]) == (_sb[1] > _sb[2]): assert _settled(_a + _b)
def _ispos(w): return 2 ** len(w) > 3 ** sum(w)
def _isfcw(w): return _ispos(w) and not any(_ispos(w[:i]) for i in range(1, len(w)))
for _L in range(1, 14):
    for _w in product((0, 1), repeat=_L):
        if all(_ispos(_w[_i:]) for _i in range(_L)):
            _j = 0
            while _j < _L:
                _n = 1
                while not _ispos(_w[_j:_j + _n]): _n += 1
                assert _isfcw(_w[_j:_j + _n]); _j += _n
# Law 8 (iv): every vector of length <= 26 with every prefix of negative mass
_act = [(1, 2, 2, 3)]; _nodes = _eq = 0; _mem = set()
for _n in range(1, 27):
    _nx = []
    for _u, _v, _W, _M in _act:
        _nodes += 1; assert _W - _M <= _u - _v < 0
        if _u - _v == _W - _M: _eq += 1; _mem.add(_u - _W)
        if _n < 26:
            for _r in (0, 1):
                _b = _r ^ (_v & 1); _W2 = 2 * _W; _M2 = 3 * _M if _r else _M
                if _W2 < _M2: _nx.append((_u + _b * _W, _mT(_v + _b * _M), _W2, _M2))
    _act = _nx
assert (_nodes, _eq, _mem) == (2264815, 36, {-1, -5, -17})
# Lemmas 2 and 10 on every vector to length 12
def _ds(n, b):
    s = 0
    while n: s += n % b; n //= b
    return s
for _L in range(1, 13):
    for _w in product((0, 1), repeat=_L):
        _u, _v, _W, _M = pair(_w); _k = sum(_w); _mu = _W - _M; _i = 0; _es = []; _fs = []
        for _j, _r in enumerate(_w):
            if not _r: continue
            _i += 1; _d = _L - _j; _t = pow(2, -_d, 3 ** _i)
            _e, _rem = divmod(_t * _W - (1 << _j), 3 ** _i); assert _rem == 0 and (_t * _M) % 3 ** _i == 0
            _f = _t * _M // 3 ** _i; assert 0 <= _e < _W and 0 <= _f < _M and _e == (-(1 << _j) * pow(3, -_i, _W)) % _W and _f == (3 ** (_k - _i) * pow(2, -_d, _M)) % _M if _M > 1 else True
            assert (_e - _f) * 3 ** _i == _t * _mu - (1 << _j); _es.append(_e); _fs.append(_f)
        _N = sum(_es) // _W; assert sum(_fs) // _M == _N and (_u, _v) == (sum(_es) - _N * _W, sum(_fs) - _N * _M)
        assert _u - _v == sum(_es) - sum(_fs) - _N * _mu
        if _mu > 0: assert ((sum(_es) - sum(_fs)) // _mu == _N) == (0 <= _u - _v < _mu)
        _A2 = sum(sum(_e % (1 << _p) for _e in _es) >> _p for _p in range(1, _L)); _A3 = sum(sum(_f % 3 ** _p for _f in _fs) // 3 ** _p for _p in range(1, _k))
        assert _ds(_u, 2) == sum(_ds(_e, 2) for _e in _es) - _A2 - 2 * _N and _ds(_v, 3) == sum(_ds(_f, 3) for _f in _fs) - 2 * _A3 - 3 * _N
_gen = []
for _i in range(1, 5):
    _per = 2 * 3 ** (_i - 1); _val = (-pow(3, -_i, 1 << (2 * _per))) % (1 << (2 * _per)); _bits = [(_val >> _t) & 1 for _t in range(2 * _per)]
    assert _bits[:_per] == _bits[_per:] and all(_bits[_t] ^ _bits[_t + _per // 2] for _t in range(_per // 2)) and pow(2, 3 ** (_i - 1), 3 ** _i) == 3 ** _i - 1
    assert not any(_bits[:_q] * (2 * _per // _q) == _bits for _q in range(1, _per) if (2 * _per) % _q == 0)
    _gen.append("".join(map(str, _bits[:_per // 2])) + "|" + "".join(map(str, _bits[_per // 2:_per])))
assert _gen[:3] == ["1|0", "111|000", "101101111|010010000"]
_tp = []
for _d in range(1, 7):
    _per = 1
    while pow(3, _per, 2 ** _d) != 1: _per += 1
    _tp.append(_per)
assert _tp == [1, 2, 2, 4, 8, 16]
# Law 10: the parity vector by column addition, 40 places, starts of both signs
for _x in list(range(1, 1500)) + [-1, -5, -17, -7, -2, 2 ** 40 + 12345, 837799]:
    _Nc = 0; _st = []; _y = _x; _xx = _x % (1 << 40)
    for _q in range(40):
        _Tq = sum(((-pow(3, -_a, 1 << (_q - _j + 1))) >> (_q - _j)) & 1 for _a, _j in _st)
        _b = (_xx >> _q) & 1; _r = (_Tq + _Nc + _b) & 1; assert _r == _y & 1 and (_Tq + _r + _Nc - _b) % 2 == 0
        _Nc = (_Tq + _r + _Nc - _b) // 2; _y = _mT(_y)
        if _r: _st.append((len(_st) + 1, _q))
# Law 4: B(m) by transfer, exactly; the count identity
def _leafk(L):
    k = 0
    while 3 ** (k + 1) < 2 ** L: k += 1
    return k if 2 ** (L - 1) < 3 ** k else None
def _Bm(L):
    k = _leafk(L)
    if k is None: return None
    cnt = {0: 1}; S = {0: 0}
    for j in range(L):
        c2 = {}; S2 = {}
        for kk, n in cnt.items():
            for r in (0, 1):
                k2 = kk + r; i = j + 1
                if k2 > k or not ((2 ** i < 3 ** k2) if i < L else (k2 == k)): continue
                c2[k2] = c2.get(k2, 0) + n; S2[k2] = S2.get(k2, 0) + S[kk] + (n * (1 << j) * 3 ** (k - k2) if r else 0)
        cnt, S = c2, S2
    return F(S.get(k, 0), 3 ** k * (2 ** L - 3 ** k)), cnt.get(k, 0)
_Bs = {L: _Bm(L) for L in range(2, 301)}; _Bs = {L: b for L, b in _Bs.items() if b}
_fmt = lambda z: f"{float(z):.4f}"
assert [_fmt(_Bs[L][0]) for L in (8, 16, 24, 40, 59, 81)] == ["0.5815", "0.1197", "0.0426", "0.0082", "0.0028", "0.0019"]
assert f"{float(_Bs[100][0]):.1e}" == "8.6e-04" and f"{float(_Bs[200][0]):.1e}" == "5.3e-06" and f"{float(_Bs[300][0]):.1e}" == "4.5e-08"
assert f"{float(sum(b[0] for b in _Bs.values())):.4f}" == "2.1588" and f"{float(sum(b[0] for L, b in _Bs.items() if L >= 100)):.4f}" == "0.0079"
for _L in (8, 13, 18):
    _k = _leafk(_L); _W = 1 << _L; _M = 3 ** _k; _mu = _W - _M; _n = 0; _B = F(0); _sb = _sp = F(0); _bad = 0
    for _x in range(3, _W, 4):
        _f = _mfc(_x)
        if len(_f[0]) != _L or _f[3] != _M: continue
        _y = _f[1][-1]; _be = F(_y, _M); _ga = F(_W * _y - _M * _x, _M * _mu); _ph = _be - _ga; _n += 1; _B += _ga; _bad += _be < _ga
        _sb += _be - F(1, 2); _sp += (_ph - (_ph.numerator // _ph.denominator)) - F(1, 2)
    assert _n == _Bs[_L][1] and _B == _Bs[_L][0] and _bad == _B + _sp - _sb == 0
# Law 11: the family 3x + q
def _moeb(n):
    r = 1; p = 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            if n % p == 0: return 0
            r = -r
        p += 1
    return -r if n > 1 else r
_FP = {}
for _q in [q for q in range(1, 80, 2) if q % 3]:
    _Fq = _Pq = 0
    for _x in range(1, 600 * _q, 2):
        _f = _mfc(_x, _q, 3000)
        if _f and _f[1][-1] >= _x: _Fq += 1; _Pq += _gcd(_x, _q) == 1
    _FP[_q] = (_Fq, _Pq)
assert all(_FP[q][1] == sum(_moeb(q // d) * _FP[d][0] for d in _FP if q % d == 0) for q in _FP) and _FP[1] == (1, 1) and len(_FP) == 27
assert f"{sum(v[0] for v in _FP.values()) / sum(_FP):.3f}" == "1.870"
for _q in (5, 7, 11):                                  # the law, word by word, against a direct count
    for _x0 in range(3, 1 << 11, 4):
        _f = _mfc(_x0)
        if _x0 >= _f[2]: continue
        _w = _f[0]; _W = _f[2]; _C = _mC(_w)[0]; _mu = _W - _f[3]; _law = max(0, (F(_q * _C, _mu * _W) - F((_q * _x0) % _W, _W)).__floor__() + 1)
        _cnt = 0; _x = (_q * _x0) % _W
        while _x * _mu <= _q * _C:
            _y = _x
            for _ in _w: _y = _mTq(_y, _q)
            assert _y >= _x or _x == 0; _cnt += 1; _x += _W
        assert _cnt == _law
_f5 = _p5 = 0
for _x in range(3, 40001, 2):
    if _x % 5 == 0: continue
    _f = _mfc(_x, 5)
    if sum(_f[0]) < 2 or _f[1][-1] < _x: continue
    _f5 += 1; _y = _f[1][1]; _t = 1; _ok = True
    while _t < len(_f[0]):
        _g = _mfc(_y, 5)
        if _g is None or _t + len(_g[0]) > len(_f[0]) or _g[1][-1] >= _y: _ok = False; break
        _y = _g[1][-1]; _t += len(_g[0])
    _p5 += _ok and _t == len(_f[0])
assert (_f5, _p5) == (13, 7), (_f5, _p5)
# Appendix C: the count with nothing lost
_zb = (0, 0, 0); _ze = 0
for _m in range(2, 551):
    _k = _leafk(_m)
    if _k is None: continue
    _zb = max(_zb, (_k * 3 ** _k // (3 * (2 ** _m - 3 ** _k)), _m, _k)); _ze = max(_ze, (_m - _k) * 3 ** _k // (2 * (2 ** _m - 3 ** _k)))
assert _zb == (99729, 485, 306) and _ze <= 99729
_zone = []; _zev = []
for _x in range(3, 99731, 2):
    _w, _xs, _W, _M = _mfc(_x); _k = sum(_w); _mu = _W - _M
    if 3 * _mu * _x <= _k * _M: _zone.append((_x, len(_w), _k, _xs[-1]))
    if (2 * _x + 1) * _mu <= (len(_w) - _k) * _M: _zev.append(_x)
assert _zone == [(27, 59, 37, 23), (47, 54, 34, 46), (63, 54, 34, 61)] and _zev == [27, 47, 63]
INFO_D = {"zone": _zone}
# the three starts of the zone against the ninth-power bound of Appendix A with a rise of one
from math import log as _log, exp as _exp
_nine = []
for _x, _m, _k, _y in _zone:
    _R = 2 ** _m / 3 ** _k
    if 9 * _log(_R * (1 + 1 / _x)) <= 3 / _x + _log((_x + 3 * _k - 5) / (_x - 2)): _nine.append(_x)
assert _nine == [47, 63]
assert all((3 * _x + 1) // 2 ** _m == 0 == (2 * _x) // 2 ** _m for _x, _m, _k, _y in _zone)        # both ends read 0
assert 966 * (_Dec(2).ln() / _Dec(3).ln()) ** 2 <= 2 * 193 and _Dec('4.7') * (_Dec(2).ln() / _Dec(3).ln()) / 3 <= 1 and _Dec(483).ln() / _Dec(2).ln() + 1 < 10
# the rational start that rises by one, on the vector of greatest offset, at five nearest fractions
_LG = _Dec(3).ln() / _Dec(2).ln() if _gctx().prec >= 50 else None
_gctx().prec = max(_gctx().prec, 150); _LG = _Dec(3).ln() / _Dec(2).ln()
_rs = {}
for _m, _k in ((8, 5), (27, 17), (46, 29), (65, 41), (485, 306)):
    _W = 2 ** _m; _M = 3 ** _k; _mu = _W - _M
    _dd = [min(int(_Dec(_i) * _LG), _m - 1 - _k + _i) for _i in range(_k)]; _wv = [0] * _m
    for _j in _dd: _wv[_j] = 1
    _S = sum(2 ** _dd[_i] * 3 ** (_k - 1 - _i) for _i in range(_k)); assert _S == _mC(_wv)[0]
    _x0 = F(_S - _W, _mu); assert _x0 > 0 and _x0.denominator % 2 and _x0.denominator % 3
    _xx = _x0
    for _j, _r in enumerate(_wv):
        assert (_xx.numerator & 1) == _r; _xx = (3 * _xx + 1) / 2 if _r else _xx / 2; assert _j == _m - 1 or _xx > _x0
    assert _xx == _x0 + 1 and 3 * _mu * _x0 <= _k * _M and 6 * _x0 < _W
    assert 9 * _log(float(F(_W, _M) * (1 + 1 / _x0))) <= 3 / float(_x0) + _log((float(_x0) + 3 * _k - 5) / (float(_x0) - 2))
    _rs[_m] = _x0
assert _rs[8] == F(63, 13) and [f"{float(_rs[_m]):.2f}" for _m in (27, 46, 65, 485)] == ["81.58", "241.46", "779.40", "71079.32"]
# every vector of length n: the descent between zero and the mass, and the vectors where it is not
_ev = {}; _kinds = {}
for _n in (8, 12, 16, 18):
    _c = 0
    for _wi in range(1 << _n):
        _w = [(_wi >> _t) & 1 for _t in range(_n)]; _u, _v, _W, _M = pair(_w); _mu = _W - _M; _d = _u - _v
        if not ((0 <= _d <= _mu) or (_mu <= _d <= 0)):
            _c += 1; _kinds.setdefault((_n, sum(_w)), 0); _kinds[(_n, sum(_w))] += 1
            assert any(2 ** _t > 3 ** sum(_w[:_t]) for _t in range(1, _n))          # none has every proper prefix of negative mass
            if _n == 8 and _mu < 0:
                _zz = _u - _W
                for _ in range(8): _zz = _mT(_zz)
                assert _zz == -1
    _ev[_n] = _c
assert _ev == {8: 8, 12: 8, 16: 12, 18: 18} and _kinds[(8, 5)] == 5, (_ev, _kinds)
# cosets of the extended Hamming code: mass of the odd cosets; the offsets by the highest digit of s
for _L in (4, 8, 16):
    _cm = {}; _cc = {}
    for _wi in range(1 << _L):
        _p = _s = 0; _C = 0; _Wp = 1; _M = 1
        for _t in range(_L):
            if (_wi >> _t) & 1: _p ^= 1; _s ^= _t; _C = 3 * _C + _Wp; _M *= 3
            _Wp *= 2
        _cm[(_p, _s)] = _cm.get((_p, _s), 0) + (1 << _L) - _M; _cc[(_p, _s)] = _cc.get((_p, _s), 0) + _C
    _Nn = (1 << _L) // (2 * _L); assert all(_cm[(1, _s)] == _Nn for _s in range(_L))
    assert all(_cc[(_p, _s)] == _cc[(_p, 1 << (_s.bit_length() - 1))] for _p in (0, 1) for _s in range(1, _L))
    if _L == 16: _lev = [F(_cc[(0, _s)], 1 << _L) for _s in (0, 1, 2, 4, 8)]; assert [f"{float(_z):.3f}" for _z in _lev] == ["8376.016", "8216.016", "8200.016", "8184.016", "8168.016"] and _lev[1] - _lev[2] == _lev[2] - _lev[3] == _lev[3] - _lev[4] == 16
# three inequalities stronger than descent, on every first crossing with least start below 2^20
_sl = [None, None, None]; _cntI = 0
for _x in range(3, 1 << 20, 4):
    _y, _W, _M, _k, _m, _C = _x, 1, 1, 0, 0, 0
    while _W <= _M:
        if _y & 1: _C = 3 * _C + _W; _M *= 3; _k += 1
        _W *= 2; _m += 1; _y = _mT(_y)
    if _x >= _W: continue
    _mu = _W - _M; _D = _x - _y; _Z = _C + _mu; _cntI += 1
    _v3 = (F(_x) - F(_C - _W, _mu) - (_m - _k), 3 * _D + 1 - 2 * (_C // _W), _x - _C // _mu - 1 - 2 * (_Z // _M))
    for _t in range(3):
        assert _v3[_t] >= 0
        if _sl[_t] is None or _v3[_t] < _sl[_t][0]: _sl[_t] = (_v3[_t], _x)
assert _cntI == 31730 and _sl[0][1] == 27 and f"{float(_sl[0][0]):.3f}" == "0.843" and _sl[1][0] == 0 and _sl[2][0] == 0, _sl
assert (_sl[1][1], _sl[2][1]) == (47, 3)

# ---- Law 2 as one start of the class; Lemmas 7, 8, 10 and 11 as stated; the two ends of a failure (Appendix C)
from math import log2 as _lg2, ceil as _ceil
def _vd(_w):
    _m = len(_w); _k = sum(_w); _C, _W, _M = _mC(_w); _u, _v, _W2, _M2 = pair(_w)
    assert (_W, _M) == (_W2, _M2) and _W * _v - _M * _u == _C
    return _m, _k, _W, _M, _W - _M, _C, _C + _W - _M, _u, _v
_n44 = 0
for _m in range(1, 13):
    for _w in product((0, 1), repeat=_m):
        _m, _k, _W, _M, _mu, _C, _Z, _u, _v = _vd(_w); _D = _u - _v; _Db = (_W - 1 - _u) - (_M - 1 - _v)
        # Law 8: settled is one inequality on the two faces
        assert _D + _Db == _mu
        _old = (0 <= _D < _mu) if _mu > 0 else (_mu <= _D < 0)
        assert (_D * _Db >= 0) == _old and (_Db > 0 if _mu > 0 else _D < 0)
        # Law 7: the sum of the faces, and where the barycenter stands on it
        assert _W * (2 * _v + 1) == _M * (2 * _u + 1) + _C + _Z
        _s = F(_Z + _C, _Z - _C); assert _s == 2 * F(_C, _mu) + 1 and not (-1 < _s < 1)
        # Law 2: each odd step is a pair of the form (2) for its own term; the sums are one start of the class
        _i = 0; _se = _sf = 0
        for _j, _b in enumerate(_w):
            if not _b: continue
            _i += 1; _t = pow(pow(2, _m - _j, 3 ** _i), -1, 3 ** _i)
            _e, _re = divmod(_t * _W - (1 << _j), 3 ** _i); _f, _rf = divmod(_t * _M, 3 ** _i)
            assert _re == 0 == _rf and _W * _f - _M * _e == (1 << _j) * 3 ** (_k - _i) and 0 <= _e < _W and 0 <= _f < _M
            _se += _e; _sf += _f
        _N, _r0 = divmod(_se - _u, _W)
        assert _r0 == 0 and _N >= 0 and _W * _sf - _M * _se == _C and _sf == _v + _N * _M and _se - _sf == _D + _N * _mu
        _n44 += 1
assert _n44 == 2 ** 13 - 2
for _x in range(-400, 401):                              # the sum of the faces takes the same deposit at every step
    assert 2 * (2 * _mT(_x) + 1) == 3 ** (_x & 1) * (2 * _x + 1) + 1
for _x0 in range(3, 300):                                # the even-step product divides the span from P to W/M as 1 : x_0
    for _L in (1, 4, 9, 20):
        _x = _x0; _P = _Pb = F(1); _k = 0
        for _ in range(_L):
            if _x & 1: _P *= 1 + F(1, 3 * _x); _k += 1
            else: _Pb *= 1 + F(1, _x + 1)
            _x = _mT(_x)
        _R = F(1 << _L, 3 ** _k)
        assert _Pb - _P == _R * (_x0 - _x) / (_x0 * (_x0 + 1)) and _R - _Pb == _x0 * (_Pb - _P)
# Law 10 past the last binary digit of the start: parity and half, rounded up
def _b3(_i, _p): return ((-pow(3 ** _i, -1, 1 << (_p + 1))) % (1 << (_p + 1))) >> _p & 1
_n10 = 0
for _x0 in list(range(3, 200, 2)) + [871, 6171]:
    _x = _x0; _r = []
    for _ in range(70): _r.append(_x & 1); _x = _mT(_x)
    _h = _x0.bit_length(); _Nq = 0; _odd = []
    for _q in range(70):
        _Tq = sum(_b3(_i, _q - _j) for _i, _j in _odd); _bq = (_x0 >> _q) & 1
        assert _r[_q] == (_Tq + _Nq + _bq) % 2
        _Nn = (_Tq + _r[_q] + _Nq - _bq) // 2
        if _q >= _h: assert _bq == 0 and _r[_q] == (_Tq + _Nq) % 2 and _Nn == (_Tq + _Nq + 1) // 2; _n10 += 1
        if _r[_q]: _odd.append((len(_odd) + 1, _q))
        _Nq = _Nn
assert _n10 > 6000
# Law 11: the failing starts with their rises are the representations of qC; their number by Popoviciu's formula
def _reps(_n, _a, _b): return [((_n - _j * _b) // _a, _j) for _j in range(_n // _b + 1) if (_n - _j * _b) % _a == 0]
_n11 = _c11 = 0
for _x0 in range(3, 1 << 11, 4):
    _f = _mfc(_x0)
    if _x0 >= _f[2] or sum(_f[0]) < 2: continue
    _w = _f[0]; _W, _M = _f[2], _f[3]; _C = _mC(_w)[0]; _mu = _W - _M; _D = _x0 - _f[1][-1]; _c = F(_C, _mu); _c11 += 1
    for _q in (1, 5, 7, 11, 13, 35, 49, 79):
        _rp = _reps(_q * _C, _mu, _W)
        _pop = _q * _c / _W + 1 - F((_q * _x0) % _W, _W) - F((-_q * _D) % _mu, _mu)
        assert len(_rp) == _pop == max(0, (_q * _c / _W - F((_q * _x0) % _W, _W)).__floor__() + 1)
        for _a, _b in _rp:
            _y = _a
            for _bit in _w:
                assert (_y & 1) == _bit; _y = _mTq(_y, _q)
            assert _y - _a == _b and _a % _W == (_q * _x0) % _W
        _n11 += 1
    # Law 4: the number with v < c counts the ways C = a 3^k + b mu with a >= 1
    assert sum(1 for _a, _b in _reps(_C, _M, _mu) if _a >= 1) == (_f[1][-1] < _c) == 0
assert _n11 == 8 * _c11 and _c11 > 100
for _q in (1, 5, 7, 11, 13, 79):                        # the arrival below 3^k, for every vector, only at q = 1
    _esc = 0
    for _m in range(2, 11):
        for _w in product((0, 1), repeat=_m):
            _u = pair(_w)[0]; _x = (_q * _u) % (1 << _m); _Q = 1 << _m; _out = False
            for _b in _w:
                assert (_x & 1) == _b; _x = _mTq(_x, _q); _Q = _Q // 2 * (3 if _b else 1); _out = _out or not (0 <= _x < _Q)
            assert _out == (not 0 <= _x < 3 ** sum(_w)); _esc += _out
    assert (_esc == 0) == (_q == 1)
    if _q >= 5:
        for _m in range(1, 40):
            _x = (1 << _m) - 1; _k = 0
            for _ in range(_m): _k += _x & 1; _x = _mTq(_x, _q)
            assert _x >= 3 ** _k
# Appendix C: the two ends of a failure
for _m in list(range(2, 2000)) + [17087915, 630138897, 10 ** 12, 10 ** 30]:
    assert (14.3 * _lg2(_m) - _lg2(3) + 1) + (14.3 * _lg2(_m) / _lg2(3) + _lg2(2 / 3) / _lg2(3) + 1) < 24 * _lg2(_m)
assert 24 * _lg2(17087915) < 10781274
for _x0 in range(3, 1 << 14, 4):                         # where both carries are zero: from h until fewer than g odd steps remain
    _f = _mfc(_x0)
    if _x0 >= _f[2] or sum(_f[0]) < 2: continue
    _w = _f[0]; _m = len(_w); _k = sum(_w); _v = _f[1][-1]; _h = _x0.bit_length(); _g = 0; _t = _v
    while _t: _t //= 3; _g += 1
    _ki = 0
    for _i in range(1, _m):
        _ki += _w[_i - 1]
        _zero = (_x0 >> _i) == 0 and _v // 3 ** (_k - _ki) == 0
        assert _zero == (_i >= _h and _k - _ki >= _g)
        if _h <= _i <= _k - _g: assert _zero and _f[1][_i] == pair(_w[_i:])[0] == pair(_w[:_i])[1]

# ---- Appendix C: the line as a rotation; the starts that set a record; where the first clause of (S) can fail
def _fa(_i): return (3 ** _i).bit_length() - 1              # floor(i log_2 3)
_Na = 1500; _A = set(); _i = 1
while _fa(_i) <= _Na: _A.add(_fa(_i)); _i += 1
_B = set(); _fbl = [None]; _j = 1; _e = 1                    # floor(j log_{3/2} 3): greatest e with 3^(e-j) <= 2^e
while True:
    while 3 ** (_e + 1 - _j) <= 2 ** (_e + 1): _e += 1
    if _e > _Na: break
    _B.add(_e); _fbl.append(_e); _j += 1; _e += 1
assert _A | _B == set(range(1, _Na + 1)) and not (_A & _B)                         # the two sequences share out the places
_crit = [0] * (_Na + 1); _i = 0
while _fa(_i) <= _Na: _crit[_fa(_i)] = 1; _i += 1
_k = 0; _kc = [0]
for _j in range(1, _Na + 1):
    _k += _crit[_j - 1]; _kc.append(_k); assert 3 ** (_k - 1) < 2 ** _j < 3 ** _k   # the mechanical word of slope log_3 2
_nr = 0; _E45 = {}; _eb = 0
for _m in range(2, 600):
    _k = _leafk(_m)
    if _k is not None and _k >= 1:
        _n = _m - _k; _w = [0] * _m
        for _i in range(_k): _w[min(_fa(_i), _m - 1 - _k + _i)] = 1
        assert _w == _crit[:_m - 1] + [0] and _fa(_k) == _m - 1
        _C = _mC(_w)[0]; _mu = 2 ** _m - 3 ** _k; _Z = _C + _mu
        assert _C == sum(2 ** _fa(_i) * 3 ** (_k - 1 - _i) for _i in range(_k))
        assert [_t for _t in range(_m - 1) if not _w[_t]] == _fbl[1:_n]
        assert _Z - 2 ** (_m - 1) == sum(2 ** _fbl[_t] * 3 ** (_k - (_fbl[_t] - _t + 1)) for _t in range(1, _n))
        assert _C - (_Z - 2 ** (_m - 1)) == 3 ** _k - 2 ** (_m - 1)                # the one residual, 3 rho/(1 + rho) in units of 3^k/3
        _eb = max(_eb, _C // _mu); _nr += 1
        if (_m, _k) == (485, 306): assert (_C // _mu, _k * 3 ** _k // (3 * _mu)) == (72058, 99729) and f"{float(F(3 * _C, _k * 3 ** _k)):.2f}" == "0.72"
    _E45[_m] = _eb
assert _nr > 350
assert f"{1 / (2 * _log(2)):.4f}" == "0.7213" and f"{1 / (2 * _log(1.5)):.4f}" == "1.2332"
_al = _lg2(3); _Wk = 0.0
for _i in range(15601):                                                            # floats: the mean, and Denjoy-Koksma at the denominators
    _Wk += 2.0 ** (-((_i * _al) % 1.0))
    if _i + 1 in (1, 2, 5, 12, 41, 53, 306, 665, 15601): assert abs(_Wk - (_i + 1) / (2 * _log(2))) < 1
assert abs(_Wk / 15601 - 1 / (2 * _log(2))) < 1e-4
_be = _log(3) / _log(1.5); _Vn = sum(1.5 ** ((_j * _be) % 1.0) for _j in range(1, 20001))
assert abs(_Vn / 20000 - 1 / (2 * _log(1.5))) < 1e-3
for _x0 in range(3, 1500):                                                         # every record against the critical one
    _x = _x0; _k = 0; _j = 0; _P = F(1); _tau = None
    while _j < 400 and _tau is None:
        if _x & 1: _P *= 1 + F(1, 3 * _x); _k += 1
        _x = _mT(_x); _j += 1
        assert _x * 2 ** _j == _x0 * _P * 3 ** _k and 3 ** (_kc[_j] - 1) < 2 ** _j < 3 ** _kc[_j]
        if _k - _kc[_j] == -1: _tau = _j
        else: assert _k >= _kc[_j]
    assert _tau == len(_mfc(_x0)[0])
_REC = ((3, 4, 2, 2), (7, 7, 4, 5), (27, 59, 37, 23), (703, 81, 51, 628), (10087, 105, 66, 7688), (35655, 135, 85, 29405), (270271, 164, 103, 160832),
        (362343, 165, 104, 323434), (381727, 173, 109, 323434), (626331, 176, 111, 597017), (1027431, 183, 115, 619739), (1126015, 224, 141, 785096), (8088063, 246, 155, 6430730),
        (13421671, 287, 181, 12335167), (20638335, 292, 184, 16003942), (26716671, 298, 188, 26220416), (56924955, 308, 194, 39772919),
        (63728127, 376, 237, 49521089), (217740015, 395, 249, 171507217), (1200991791, 398, 251, 1064232949), (1827397567, 433, 273, 1478929456),
        (2788008987, 447, 282, 2710690535))                                        # recorded by --records 32
assert len(_REC) == 22
for _x0, _m, _k, _v in _REC:
    _f = _mfc(_x0); assert (len(_f[0]), sum(_f[0]), _f[1][-1]) == (_m, _k, _v) and _v < _x0
_best = 0; _got = []
for _x0 in range(3, 1 << 19, 4):                                                   # the record starts below 2^19, by direct scan
    _t = len(_mfc(_x0)[0])
    if _t > _best: _best = _t; _got.append(_x0)
assert _got == [_r[0] for _r in _REC if _r[0] < 1 << 19]
for _x0 in (-1, -5, -17):                                                          # no first crossing on the negative cycles
    _x = _x0; _k = 0
    for _j in range(1, 1500):
        _k += _x & 1; _x = _mT(_x); assert 3 ** _k > 2 ** _j

# ---- Appendix C: the odd steps counted by situation (K), the even ones likewise; what each one-axis count lets through
for _x0 in range(3, 3000):
    _x = _x0; _W = _M = 1; _K = _Kb = F(0); _i = 0; _m = 0
    while _W <= _M or _m == 0:
        _R = F(_W, _M); assert _m == 0 or 3 * _Kb <= _K                         # not yet crossed: 3 Kb <= K
        if _x & 1:
            _adv = _fa(_i) - _m; assert _adv >= 0 and _R == F(2 ** _fa(_i), 3 ** _i) / 2 ** _adv <= F(1, 2 ** _adv)
            _K += _R; _x = (3 * _x + 1) // 2; _M *= 3; _i += 1
        else: _Kb += _R; _x //= 2
        _W *= 2; _m += 1
    _C = _W * _x - _M * _x0; _mu = _W - _M
    assert _K == F(3 * _C, _M) and _Kb == F(_C + _mu, _M) and 3 * _Kb - _K == F(3 * _mu, _M) and 3 * _Kb > _K and _K <= _i
    assert (_x < _x0) == (3 * _mu * _x0 > _K * _M)
for _h in range(2, 70):                                                            # the all-odd opening weighs under 3
    _x = 2 ** _h - 1
    for _ in range(_h): assert _x & 1; _x = (3 * _x + 1) // 2
    assert sum(F(2, 3) ** _t for _t in range(_h)) == 3 * (1 - F(2, 3) ** _h) < 3
_lt = {"A": [], "B": [], "C": [], "D": []}; _gK = {}
for _x0 in range(3, 1 << 22, 2):
    _x, _W, _M, _m, _k = _x0, 1, 1, 0, 0
    while _W <= _M or _m == 0:
        if _x & 1: _x = (3 * _x + 1) // 2; _M *= 3; _k += 1
        else: _x //= 2
        _W *= 2; _m += 1
    _C = _W * _x - _M * _x0; _mu = _W - _M; _a = _a_of(_m, _k)
    if (_a + 2) * _k * _k > 2 * _x0: _lt["A"].append(_x0)
    if 3 * _mu * _x0 <= _k * _M: _lt["B"].append(_x0)
    if (_a + 2) * _k * 3 * _C > 2 * _x0 * _M: _lt["C"].append(_x0)
    if _mu * _x0 <= _C: _lt["D"].append(_x0)
    if _x0 < 1 << 17:
        _o = _x0.bit_length() - 1; _t = _gK.get(_o)
        if _t is None or 3 * _C * _t[2] > _t[1] * _M: _gK[_o] = (_x0, 3 * _C, _M)
assert len(_lt["A"]) == 27 and _lt["A"][-1] == 2111 and _lt["B"] == [27, 47, 63] and _lt["D"] == []
assert _lt["C"] == [3, 7, 11, 27, 31, 47, 63, 71, 91, 103, 111, 155, 167]
_rk = []                                                                           # the record starts: k and K
for _x0, _m, _k, _v in _REC:
    _C = 2 ** _m * _v - 3 ** _k * _x0; _rk.append((F(3 * _C, 3 ** _k), _k))
assert max(_t[1] for _t in _rk) == 282 and 25.1 < max(_t[0] for _t in _rk) < 25.2

# ---- Appendix C: one record read whole.  The count K is 3 x0 (P - 1); the least failure would be a record for c = K 3^k / 3 mu;
#      (I3) from the barycenter; 1100 in every 3x + q; the long failures of 3x + 5
for _x0 in range(1, 1500):                                                         # K = 3 x0 (P - 1), K-bar = (x0+1)(P-bar - 1); the ratio is x0 P_j / x_j
    for _L in (1, 2, 5, 13, 34):
        _x = _x0; _W = _M = 1; _K = _Kb = F(0); _P = _Pb = F(1)
        for _ in range(_L):
            _R = F(_W, _M); assert _R == _x0 * _P / _x == (_x0 + 1) * _Pb / (_x + 1)
            if _x & 1: _K += _R; _P *= 1 + F(1, 3 * _x); _M *= 3
            else: _Kb += _R; _Pb *= 1 + F(1, _x + 1)
            _x = _mT(_x); _W *= 2
        _C = _W * _x - _M * _x0; _Z = _C + _W - _M
        assert _C == _M * _x0 * (_P - 1) and _Z == _M * (_x0 + 1) * (_Pb - 1) and _K == 3 * _x0 * (_P - 1) and _Kb == (_x0 + 1) * (_Pb - 1)
        assert (_x < _x0) == (_Pb > _P) and _x0 - _x == F(_M, _W) * _x0 * (_x0 + 1) * (_Pb - _P)
def _rec47(_x0):
    _f = _mfc(_x0); _w = _f[0]; _W, _M = _f[2], _f[3]; _C = _W * _f[1][-1] - _M * _x0
    return len(_w), sum(_w), F(3 * _C, _M), F(_C, _W - _M), _f[1][-1]
assert [f"{float(_x0 / _rec47(_x0)[3]):.3f}" for _x0 in (27, 47, 63)] == ["3.094", "1.402", "1.747"]
_CREC = (7, 11, 27, 39, 47, 63, 251, 3431, 4575, 4591, 20327, 27367, 32027, 40655, 42703, 141639, 328351, 2257343, 12147679, 13478651, 14753179,
         17288687, 25857383, 28193919, 28290175, 34476511, 98106619, 206143771, 247729151, 604499583, 1858373695, 5671771675, 6250517663,
         12356466735, 17793716335, 33980539439)                                    # recorded by --coupled 36
assert len(_CREC) == 36
_cm = F(1); _got = []; _lm = (F(10 ** 9), 0)                                       # c of the start 1 is 1; evens have c = 0, x = 1 mod 4 has c = 1
for _x0 in range(3, 1 << 16, 4):
    _c = _rec47(_x0)[3]
    if _c > _cm: _cm = _c; _got.append(_x0)
    _lm = min(_lm, (_x0 / _c, _x0))
assert _got == [_x for _x in _CREC if _x < 1 << 16] and (f"{float(_lm[0]):.2f}", _lm[1]) == ("1.40", 47)
for _x0 in (5, 9, 13, 4097): assert _rec47(_x0)[3] == 1
_prev = F(1); _t47 = {}
for _x0 in _CREC:                                                                  # each record, exactly: c rises, and the record stands above it
    _m, _k, _K, _c, _v = _rec47(_x0); assert _c > _prev and _x0 > _c and _v < _x0; _prev = _c; _t47[_x0] = (_m, _k, _K, _c)
assert _prev < 6671 and f"{float(_prev):.2f}" == "6670.81" and min(_x0 / _t47[_x0][3] for _x0 in _CREC) == _lm[0]
assert [(_t47[_x][0], _t47[_x][1], f"{float(_t47[_x][2]):.2f}", f"{float(_t47[_x][3]):.2f}") for _x in (47, 251, 4591, 328351, 34476511, 12356466735, 33980539439)] == \
       [(54, 34, "8.07", "33.53"), (27, 17, "7.78", "65.97"), (65, 41, "7.06", "204.05"), (65, 41, "16.28", "470.71"), (149, 94, "27.35", "967.82"), (317, 200, "32.89", "2103.20"), (485, 306, "20.47", "6670.81")]
assert [f"{float(_x / _t47[_x][3]):.2f}" for _x in (47, 251, 4591, 328351)] == ["1.40", "3.81", "22.50", "697.57"]
assert [round(_x / _t47[_x][3]) for _x in (34476511, 12356466735, 33980539439)] == [35623, 5875070, 5093912]
assert f"{float(F(3 ** 306, 2 ** 485 - 3 ** 306)):.2f}" == "977.74" and 306 * 3 ** 306 // (3 * (2 ** 485 - 3 ** 306)) == 99729
_m, _k, _K, _c, _v = _rec47(63117627879); assert (_m, _k, f"{float(_K):.2f}") == (211, 133, "43.73")     # greatest K below 2^36, recorded by --coupled 36
for _x0 in range(3, 1 << 12, 4):                                                   # the part of K from the places the digits of the start decide
    _w = _mfc(_x0)[0]; _h = _x0.bit_length(); _R = F(1); _Kh = F(0); _o = 0
    for _j, _r in enumerate(_w[:_h]):
        if _r: _Kh += _R; _R = _R * 2 / 3; _o += 1
        else: _R *= 2
        assert _Kh <= min(_o, F(3 * (_j + 1 - _o), 2) + 3) <= F(6, 10) * (_j + 1) + F(12, 10) and _Kh < F(6, 10) * (_j + 1) + F(12, 10)
    assert _Kh <= min(_o, F(3 * (_h - _o), 2) + 3) and _Kh < F(6, 10) * _h + F(12, 10)
_dp = {(0, 0): F(0)}                                                               # the same over every uncrossed prefix, to length 48
for _j in range(48):
    _nx = {}
    for (_jj, _o), _Kv in _dp.items():
        for _r in (0, 1):
            if 2 ** (_jj + 1) < 3 ** (_o + _r): _nx[(_jj + 1, _o + _r)] = max(_nx.get((_jj + 1, _o + _r), 0), _Kv + (F(2 ** _jj, 3 ** _o) if _r else 0))
    _dp = _nx; assert all(_Kv <= min(_o, F(3 * (_jj - _o), 2) + 3) and _Kv < F(6, 10) * _jj + F(12, 10) for (_jj, _o), _Kv in _dp.items())
assert 966 <= 2 * 483                                                              # c < K (a+2) k / 2 (Section 6), a <= 964
# the three inequalities on every first crossing to length 24 (to length 40: --words 40), (I3) as u - c > 2 floor(K-bar)
_n47 = [0, 0]; _eq47 = []
def _dfs47(_j, _o, _u, _v, _C, _M):
    for _r in (0, 1):
        _t = (_r ^ _v) & 1; _u2 = _u + (_t << _j); _v2 = _v + _t * _M; _C2 = 3 * _C + (1 << _j) if _r else _C; _M2 = 3 * _M if _r else _M
        _v2 = (3 * _v2 + 1) // 2 if _r else _v2 // 2
        if (2 << _j) > _M2:
            _W = 2 << _j; _mu = _W - _M2; _Z = _C2 + _mu; _D = _u2 - _v2; _n47[0] += 1
            if _o + _r < 2: continue
            _n47[1] += 1; assert _W * _v2 == _M2 * _u2 + _C2 and 1 <= _D < _mu
            _i3 = _u2 - _C2 // _mu - 1 - 2 * (_Z // _M2)
            assert _mu * _u2 >= _C2 - _W + (_j + 1 - _o - _r) * _mu and 3 * _D + 1 >= 2 * (_C2 // _W) and _i3 >= 0
            assert (_i3 >= 0) == (F(_W * _D, _mu) > 2 * (_Z // _M2)) and _u2 - F(_C2, _mu) == F(_W * _D, _mu)
            if _i3 == 0: _eq47.append(_u2)
        elif _j + 1 < 24: _dfs47(_j + 1, _o + _r, _u2, _v2, _C2, _M2)
_dfs47(0, 0, 0, 0, 0, 1)
assert _n47 == [81119, 81117] and _eq47 == [3]
# the family: 1100 has C = 5, mu = 7, W = 16; the starts that fail on it in 3x + q, with their rises, are the ways 5q = 7a + 16b
assert _mC((1, 1, 0, 0)) == (5, 16, 9)
def _p47(_q):
    _a = (3 * _q) % 16
    while 7 * _a <= 5 * _q:
        if _gcd(_a, _q) == 1: return _a
        _a += 16
def _po47(_q):
    _p = 5; _ph = _q; _om = 0; _n = _q
    while _p * _p <= _n:
        if _n % _p == 0:
            _om += 1; _ph = _ph // _p * (_p - 1)
            while _n % _p == 0: _n //= _p
        _p += 2
    if _n > 1: _om += 1; _ph = _ph // _n * (_n - 1)
    return _ph, _om
_ex47 = []
for _q in range(5, 30001, 2):
    if _q % 3 == 0: continue
    _a = _p47(_q); assert (_a is None) == (_q == 5)
    if _a is not None:
        _y = _a
        for _b in (1, 1, 0, 0): assert (_y & 1) == _b; _y = _mTq(_y, _q)
        assert _y >= _a and 7 * _a + 16 * (_y - _a) == 5 * _q
    _ph, _om = _po47(_q)
    _cnt = sum(1 for _a in range((3 * _q) % 16, 5 * _q // 7 + 1, 16) if _gcd(_a, _q) == 1); assert _cnt >= F(5 * _ph, 112) - 2 ** _om
    if 5 * _ph <= 112 * 2 ** _om: _ex47.append(_q)                                 # the count leaves these to trial
assert _ex47 == [5, 7, 11, 13, 17, 19, 23, 25, 29, 31, 35, 37, 41, 43, 49, 55, 65, 77, 85, 91, 95, 115]
# beyond 30001: phi(q)/2^omega(q) is a product of p^(e-1)(p-1)/2 >= 2 over the primes of q, and above 22.4 once one factor is, or two are at least 5
assert all((_p - 1) // 2 > 22 for _p in (47, 53, 59)) and 5 * 5 > 22.4 and sorted(_ex47)[-1] == 115
_f5 = []                                                                           # 3x + 5: the 13 of Law 11 (to 2^32: --family 5 32)
for _x in range(3, 40001, 2):
    if _x % 5 == 0: continue
    _f = _mfc(_x, 5)
    if sum(_f[0]) >= 2 and _f[1][-1] >= _x: _f5.append((_x, len(_f[0]), sum(_f[0]), _f[1][-1]))
assert [_t[0] for _t in _f5] == [3, 7, 11, 19, 23, 71, 99, 103, 123, 171, 187, 259, 347] and [_t for _t in _f5 if _t[1] == 5] == [(19, 5, 3, 19), (23, 5, 3, 23)]
_cy5 = {}
for _z in (19, 23, 187, 347):
    _y = _z; _mem = []
    while True:
        _mem.append(_y); _y = _mTq(_y, 5)
        if _y == _z: break
    _cy5[_z] = set(_mem); assert (len(_mem), sum(_t & 1 for _t in _mem)) in ((5, 3), (27, 17))
_long = [_t for _t in _f5 if _t[1] > 27]; assert [_t[0] for _t in _long] == [3, 123, 171, 259] and (171, 485, 306, 347) in _long
for _x, _m, _k, _v in _long:
    _xs = _mfc(_x, 5)[1]; _e = min(_i for _i, _y in enumerate(_xs) if any(_y in _s for _s in _cy5.values())); assert _e <= 6 and _v in _cy5

# ---- Appendix C: the odd runs of a record.  P as a product over the runs; K < 3B; a failure has at least 40
def _runs48(_w, _xs):
    _out = []; _j = 0; _n = len(_w)
    while _j < _n:
        _a = 0
        while _j + _a < _n and _w[_j + _a]: _a += 1
        _l = 0
        while _j + _a + _l < _n and not _w[_j + _a + _l]: _l += 1
        _out.append((_j, _a, _l, _xs[_j])); _j += _a + _l
    return _out
_al48 = float(_LG); _n48 = 0
for _x0 in range(3, 1 << 14, 4):
    _f = _mfc(_x0); _w, _xs = _f[0], _f[1]; _bl = _runs48(_w, _xs); _B = len(_bl); _k = sum(_w)
    assert _w[0] == 1 and _w[-1] == 0 and all(_a >= 1 and _l >= 1 for _, _a, _l, _ in _bl)
    _P = F(1); _R = F(1); _K = F(0); _Rs = []
    for _j, _b in enumerate(_w):
        _Rs.append(_R)
        if _b: _P *= 1 + F(1, 3 * _xs[_j]); _K += _R; _R = _R * 2 / 3
        else: _R *= 2
    _Pr = F(1)
    for _j, _a, _l, _y in _bl: _Pr *= 1 + (1 - F(2, 3) ** _a) / _y            # a run of a odd steps from y
    assert _P == _Pr and _K == 3 * _x0 * (_P - 1) == sum(3 * _Rs[_j] * (1 - F(2, 3) ** _a) for _j, _a, _l, _y in _bl) < 3 * _B
    for _i, (_j, _a, _l, _y) in enumerate(_bl):
        assert (_y + 1) % (1 << _a) == 0 and (_y + 1) % (2 << _a) and (1 << _a) <= _y + 1   # y = -1 modulo 2^a, exactly
        if _i + 1 < _B:
            _c = (_y + 1) >> _a; _y2 = _bl[_i + 1][3]
            assert _y2 == (_c * 3 ** _a - 1) >> _l and 2 * (_y2 + 1) <= _c * 3 ** _a + 1 and _c * 3 ** _a == F(_y + 1) * F(3, 2) ** _a
            assert _lg2(_y2 + 1) <= _al48 * _lg2(_y + 1) + 1e-9                  # y' + 1 <= c 3^a = (y+1)(3/2)^a <= (y+1)^alpha since 2^a <= y+1
        assert _a <= _al48 ** _i * _lg2(_x0 + 1) + 1e-9
    assert _k <= _lg2(_x0 + 1) * (_al48 ** _B - 1) / (_al48 - 1) + 1e-9
    _n48 += 1
assert _n48 == 4096
_x = (1 << 30) - 1                                                              # the opening of 2^h - 1 is one run
assert _runs48(_mfc(_x)[0], _mfc(_x)[1])[0][1] == 30
# a failure with B runs: 2^40 <= x0 < B 3^k/mu and k <= c log2(x0+1).  Then theta < B/(2^40 ln 2) < 1/(2k): m/k is a convergent above
# log2 3, or a multiple of one; none qualifies while B <= 39.
_cf48 = []; _z = _LG
for _ in range(110):
    _ai = int(_z); _cf48.append(_ai); _z = 1 / (_z - _ai)
assert max(_cf48[1:100]) <= 964
_cv48 = []; _p0, _q0, _p1, _q1 = 1, 0, _cf48[0], 1; _cv48.append((_p1, _q1))
for _ai in _cf48[1:]:
    _p0, _q0, _p1, _q1 = _p1, _q1, _ai * _p1 + _p0, _ai * _q1 + _q0; _cv48.append((_p1, _q1))
_up48 = [(_p, _q) for _p, _q in _cv48 if _Dec(_p) / _Dec(_q) > _LG and _q < 10 ** 60]
_ln2 = _Dec(2).ln()
def _feas48(_B, _X0):
    _cB = (_LG ** _B - 1) / (_LG - 1); _kup = _Dec(10)
    for _ in range(200): _kup = _cB * ((_Dec(_B) * 966 * _kup / _ln2 + 1).ln() / _ln2)      # 3^k/mu < 966 k / ln 2
    _eps = _Dec(_B) / (_Dec(_X0) * _ln2); assert _kup < 1 / (2 * _eps)                          # Legendre reaches every k allowed
    _out = []
    for _p, _q in _up48:
        if _q > _kup: break
        _th1 = _Dec(_p) - _Dec(_q) * _LG
        for _t in range(1, int(min(_kup / _q, _eps / _th1)) + 1):
            _L = 1 / (_Dec(2) ** (_t * _th1) - 1)
            if _B * _L > _X0 and _t * _q <= _cB * ((_B * _L + 1).ln() / _ln2): _out.append((_t * _p, _t * _q))
    return _out
assert all(_feas48(_B, 2 ** 40) == [] for _B in range(1, 40)) and _feas48(40, 2 ** 40) != []

# ---- Law 11 on three points: Delta/mu < u/W < v/M; the starts of 3x + q on a vector are the fractions p/q; the count past the digits
def _fol49(_x, _w, _q):
    for _r in _w:
        if (_x & 1) != _r: return None
        _x = _mTq(_x, _q)
    return _x
_n49 = 0
for _x0 in range(3, 1 << 11, 4):
    _f = _mfc(_x0)
    if _x0 >= _f[2] or sum(_f[0]) < 2: continue
    _w = _f[0]; _u = _x0; _v = _f[1][-1]; _W, _M = _f[2], _f[3]; _mu = _W - _M; _D = _u - _v; _C = _mC(_w)[0]
    assert F(_D, _mu) < F(_u, _W) < F(_v, _M) < 1 and F(_u, _W) - F(_D, _mu) == F(_C, _mu * _W) and F(_v, _M) - F(_u, _W) == F(_C, _W * _M)
    for _q in (1, 5, 7, 11, 13, 35, 49, 79):
        _lo = -((-_q * _D) // _mu); _hs = (_q * _u) // _W; _ha = (_q * _v) // _M; assert (_q * _u) % _W
        for _p in range(_lo, _hs + 1):                                             # p/q in [Delta/mu, u/W): positive, does not land below itself
            _x = _q * _u - _p * _W; _y = _fol49(_x, _w, _q); assert _x > 0 and _y is not None and _y >= _x and (_gcd(_p, _q) == 1) == (_gcd(_x, _q) == 1)
        for _p in range(_hs + 1, _ha + 1):                                         # p/q in (u/W, v/M]: starts below 0, arrives at or above it
            _x = _q * _u - _p * _W; _y = _fol49(_x, _w, _q); assert _x < 0 and _y is not None and _y >= 0
        _x = _q * _u - (_lo - 1) * _W; assert _fol49(_x, _w, _q) < _x              # the fraction just under Delta/mu descends
        _x = _q * _u - (_ha + 1) * _W; assert _x < 0 and _fol49(_x, _w, _q) < 0    # the fraction just over v/M stays below 0
        assert _hs - _lo + 1 == _q * F(_C, _mu * _W) + 1 - F((_q * _u) % _W, _W) - F((-_q * _D) % _mu, _mu)
        assert (_q != 1) or (_hs < _lo and _ha == _hs)                             # q = 1: no integer in either interval
        _n49 += 1
assert _n49 > 1000
assert pair((1, 0)) == (1, 1, 4, 3) and pair((1, 1, 0, 0)) == (3, 2, 16, 9)    # the vector 10: [0, 1/4); the vector 1100: [1/7, 3/16)
for _q in range(7, 30001, 2):                                                      # a fraction in lowest terms of every denominator q >= 7 prime to 6
    if _q % 3: assert any(_gcd(_p, _q) == 1 for _p in range(-(-_q // 7), (3 * _q - 1) // 16 + 1))
assert not any(7 * _p >= 5 and 16 * _p < 15 for _p in range(6))                    # and none of denominator 5
_G49 = {(0, 0): 1}; _S49 = {(0, 0): 0}; _BW = {}; _U49 = {}; _Nf = {}              # sums over a whole length, place by place
for _j in range(486):
    _G2 = {}; _S2 = {}
    for (_jj, _o), _g in _G49.items():
        _s = _S49[(_jj, _o)]
        for _r in (0, 1):
            _o2 = _o + _r; _s2 = 3 * _s + _g * (1 << _jj) if _r else _s
            if (2 << _jj) > 3 ** _o2:
                _BW[_jj + 1] = _BW.get(_jj + 1, 0) + F(_s2, ((2 << _jj) - 3 ** _o2) * (2 << _jj)); _Nf[_jj + 1] = _Nf.get(_jj + 1, 0) + _g
            else:
                _G2[(_jj + 1, _o2)] = _G2.get((_jj + 1, _o2), 0) + _g; _S2[(_jj + 1, _o2)] = _S2.get((_jj + 1, _o2), 0) + _s2
    _G49, _S49 = _G2, _S2; _U49[_j + 1] = F(sum(_G49.values()), 2 << _j)
assert _Nf[26] == 108950 and _BW[2] == F(1, 4) and f"{float(sum(_BW.values())):.4f}" == "1.8137" and sum(_v for _m, _v in _BW.items() if _m > 300) < 1e-5
assert f"{float(_BW[485]) * 1e8:.1f}" == "1.5"
_f = _mfc(171, 5); _w = _f[0]; _u, _v, _W, _M = pair(_w); _D = _u - _v; _mu = _W - _M
assert (len(_w), sum(_w), _f[1][-1]) == (485, 306, 347) and [5 * _u - _p * _W for _p in range(-((-5 * _D) // _mu), (5 * _u) // _W + 1)] == [171] and (5 * _u - 171) // _W == 2
assert all(_U49[_m] < F(15, 16) ** (_m // 2) for _m in range(2, 487))
for _h in range(6, 17):                                                            # while m <= h the starts are whole classes
    _cnt = {}
    for _x0 in range(1 << _h):
        _t = len(_mfc(_x0)[0]) if _x0 else 1; _cnt[_t] = _cnt.get(_t, 0) + 1
    for _m in range(1, _h + 1): assert sum(_c for _t, _c in _cnt.items() if _t > _m) == _U49[_m] * 2 ** _h
for _h in range(41, 3000):                                                         # the count m 2^h U(m) leaves none once m > 21.5 (h + log2 m)
    _m = int(21.5 * (_h + 12)); 
    while _m > 21.5 * (_h + _lg2(_m)) + 1: _m -= 1
    while _m <= 21.5 * (_h + _lg2(_m)): _m += 1
    assert _lg2(_m) + _h + (_m / 2) * _lg2(15 / 16) < 0 and 193 * _m * _m <= 2 ** (_h - 1)
    if _h == 169: assert (10 ** 10) * (_m ** 143) > (47 ** 10) * ((1 << (_h - 1)) ** 10)    # Prop C.1 (exact integer 10th power of 10*tau^14.3 > 47*x0): STILL fails at h = 169, so 193 tau^2 <= x0 carries 41 <= h <= 169
    if _h == 170: assert (10 ** 10) * (_m ** 143) <= (47 ** 10) * ((1 << (_h - 1)) ** 10)   # Prop C.1 (exact integer 10th power of 10*tau^14.3 <= 47*x0): FIRST holds at h = 170 (sharp crossover)
for _x0 in (12235060455, 14500812391):                                             # recorded by --tails 36: the longest first crossing below 2^34
    _f = _mfc(_x0); assert (len(_f[0]), sum(_f[0])) == (547, 345) and _x0 < 1 << 34 and _f[1][-1] < _x0

# ---- Appendix C: both faces of the count past the digits; the other face of Law 11 and the two intervals together;
# ---- the even runs; weight against height and 47 odd runs; the ternary columns; ceiling and floor
import cmath as _cm
from math import pi as _pi, sin as _sin, cos as _cos, log2 as _lg2
def _unc50(m):
    out = [(0, 0, (), 1)]
    for j in range(m):
        nx = []
        for u, v, od, M in out:
            for r in (0, 1):
                t = (r ^ v) & 1; u2 = u + (t << j); v2 = v + t * M; M2 = 3 * M if r else M
                v2 = (3 * v2 + 1) // 2 if r else v2 // 2
                if (2 << j) < M2: nx.append((u2, v2, od + ((j,) if r else ()), M2))
        out = nx
    return out
_seen50 = []
for _m in range(5, 11):
    _I = _unc50(_m); _N = 1 << _m; _Lh = 32
    _tp = sum(1 for _t in _I if _t[0] < _Lh); _tm = sum(1 for _t in _I if _t[0] >= _N - _Lh); _Cs = _Sn = 0.0
    for _t in _I: assert (-sum((1 << d) * pow(3, -(i + 1), _N) for i, d in enumerate(_t[2]))) % _N == _t[0]     # the start is the sum over the odd steps: each term of the sum is a product over them
    for _xi in range(_N):
        _S = sum(_cm.exp(1j * _pi * _xi * (2 * _t[0] + 1) / _N) for _t in _I)
        _th = _pi * _xi * _Lh / _N; _kp = _Lh if _xi == 0 else _sin(_th) / _sin(_pi * _xi / _N)
        _Cs += _kp * _cos(_th) * _S.real / _N; _Sn -= _kp * _sin(_th) * _S.imag / _N
    assert abs(_Cs - _Sn - _tp) < 1e-6 and abs(_Cs + _Sn - _tm) < 1e-6 and _tm >= 3; _seen50.append((_tp, _tm))
assert _seen50 == [(4, 4), (4, 4), (2, 4), (2, 4), (2, 4), (2, 3)], _seen50
def _tau50(x, cap):
    W = M = 1
    for j in range(cap):
        if x & 1: M *= 3; x = (3 * x + 1) // 2
        else: x //= 2
        W *= 2
        if W > M: return j + 1
assert [x for x in range(-(1 << 12), 0) if _tau50(x, 400) is None] == [-17, -5, -1] and all(_tau50(x, 400) for x in range(1 << 12))
print("  past the digits, both faces: the two counts are the two parts of one sum, subtracted and added (h = 5, m = 5..10); -1, -5, -17 never cross")
_AL50 = _lg2(3); _n50 = _nt50 = 0
for _x0 in range(3, 1 << 13, 4):
    _w = []; _xs = [_x0]; _W = _M = 1; _C = 0
    while _W <= _M:
        _b = _xs[-1] & 1; _w.append(_b)
        if _b: _C = 3 * _C + _W; _M *= 3
        _xs.append((3 * _xs[-1] + 1) // 2 if _b else _xs[-1] // 2); _W *= 2
    _m = len(_w); _k = sum(_w); _v = _xs[-1]; _mu = _W - _M; _u = _x0 % _W; _vv = _v - _M * (_x0 // _W); _D = _u - _vv
    # Law 11, the other face, and the two intervals together
    assert F(_D, _mu) < F(_u + 1, _W) < F(_vv + 1, _M) and F(_u + 1, _W) - F(_D, _mu) == F(_C + _mu, _mu * _W) and F(_vv + 1, _M) - F(_u + 1, _W) == F(_C + _mu, _W * _M)
    if _x0 < 600:
        for _q in (1, 5, 7, 11, 13):
            _lo = -(-_q * _D // _mu); _mid = _q * _u // _W; _hi = _q * _vv // _M
            assert _mid - _lo + 1 == sum(1 for b in range(_q * _C // _W + 1) if (_q * _C - b * _W) % _mu == 0)
            assert _hi - _lo + 1 == sum(1 for b in range(_q * _C // _M + 1) if (_q * _C - b * _M) % _mu == 0) and _hi - _mid == sum(1 for b in range(_q * _C // _W + 1) if (_q * _C - b * _W) % _M == 0)
        assert (_D + _C * pow(_W, -1, _mu)) % _mu == 0 if _mu > 1 else True
    # runs
    _R = F(1); _K = F(0); _Kb = F(0); _Rs = []
    for _j, _b in enumerate(_w):
        _Rs.append(_R)
        if _b: _K += _R; _R = _R * 2 / 3
        else: _Kb += _R; _R *= 2
    _P = 1 + _K / (3 * _x0); _Pb = F(1); _j = 0; _B = 0; _L0 = _lg2(_x0 + 1); _prev = None
    while _j < _m:
        _a = 0
        while _j + _a < _m and _w[_j + _a]: _a += 1
        _d = 0
        while _j + _a + _d < _m and not _w[_j + _a + _d]: _d += 1
        _y = _xs[_j]; _y2 = _xs[_j + _a + _d]; _f = 1 + (1 - F(1, 1 << _d)) / (_y2 + F(1, 1 << _d)); _Pb *= _f
        assert (_y + 1) % (1 << _a) == 0 and 3 * _Rs[_j] * (1 - F(2, 3) ** _a) < 3 * _P * F(_x0 + 1, _y + 1)
        if _prev: assert _lg2(_y + 1) <= _AL50 * _lg2(_prev + 1) + 1e-9
        _prev = _y; _j += _a + _d; _B += 1
    assert _Kb == (_x0 + 1) * (_Pb - 1) and _Kb < _B + 1 and _K < 3 * _B; _n50 += 1
    # ternary columns
    if _x0 < _W and _x0 < 1 << 11:
        _od = [j for j, b in enumerate(_w) if b]; _f3 = [3 ** (_k - 1 - i) * (pow(2, d - _m, 3 ** (i + 1)) % 3 ** (i + 1)) for i, d in enumerate(_od)]
        _e2 = [((1 << d) * (-pow(3, -(i + 1), _W))) % _W for i, d in enumerate(_od)]
        _N3 = (sum(_f3) - _v) // _M; assert sum(_f3) == _v + _N3 * _M and sum(_e2) == _x0 + _N3 * _W
        _g = 0; _t = _v
        while _t: _t //= 3; _g += 1
        _Nc = 0
        for _l in range(_k):
            _i = _k - 1 - _l; _ta = (_f3[_i] // 3 ** _l) % 3; assert _ta == (1 if (_m - _od[_i]) % 2 == 0 else 2)
            _T = sum((_f3[i2] // 3 ** _l) % 3 for i2 in range(_i + 1, _k)); _c = (_v // 3 ** _l) % 3; assert (_T + _ta + _Nc - _c) % 3 == 0
            if _l >= _g: assert (_T + _Nc) % 3 != 0
            _Nc = (_T + _ta + _Nc - _c) // 3
        assert _Nc == _N3; _nt50 += 1
print(f"  Law 11 on the other face and the two intervals counted together; even runs, K-bar < B + 1, weight under 3P(x0+1)/(y+1): {_n50} first crossings; ternary columns: {_nt50}")
def _col50(x, j, m=40):
    w = []; y = x
    for _ in range(m): w.append(y & 1); y = (3 * y + 1) // 2 if y & 1 else y // 2
    od = [d for d, b in enumerate(w) if b]; W = 1 << m; e = [((1 << d) * (-pow(3, -(i + 1), W))) % W for i, d in enumerate(od)]; N = 0
    for jj in range(j + 1):
        Tj = sum(1 for i, d in enumerate(od) if d < jj and (e[i] >> jj) & 1); b = (x % W >> jj) & 1
        if jj == j: return Tj + N, b, (Tj + w[jj] + N - b) // 2
        N = (Tj + w[jj] + N - b) // 2
assert _col50(27, 5) == (3, 0, 2) and _col50(-5, 5) == (3, 1, 1)
# 47 odd runs: n runs start below 2^8 (x0 + 1); every candidate length is a multiple of an upper convergent while k < 1/(2 eps)
from decimal import Decimal as _D50, getcontext as _gc50
_gc50().prec = 120; _A = _D50(3).ln() / _D50(2).ln(); _l2 = _D50(2).ln()
_cf = []; _z = _A
for _ in range(60): _a = int(_z); _cf.append(_a); _z = 1 / (_z - _a)
_p0, _q0, _p1, _q1 = 1, 0, _cf[0], 1; _up = []
for _a in _cf[1:]:
    _p0, _q0, _p1, _q1 = _p1, _q1, _a * _p1 + _p0, _a * _q1 + _q0
    if _D50(_p1) / _D50(_q1) > _A: _up.append((_p1, _q1))
def _feas50(B, X0=1 << 40, c=8):
    out = []
    for n in range(1, B + 1):
        Sw = _D50(n) + _D50(B - n) / _D50(2) ** c; cB = _D50(n) + _A * (_A ** (B - n) - 1) / (_A - 1); kup = _D50(10)
        for _ in range(200): kup = cB * (((Sw * (966 * kup / _l2 + 1) + 1).ln() / _l2) + c)
        eps = Sw / (_D50(X0 - 1) * _l2) * _D50("1.0001"); assert kup < 1 / (2 * eps)
        for p, q in _up:
            if q > kup: break
            th = _D50(p) - _D50(q) * _A
            for t in range(1, int(min(kup / q, eps / th)) + 1):
                Lm = 1 / (_D50(2) ** (t * th) - 1)
                if Sw * (Lm + 1) > X0 and t * q <= cB * (((Sw * (Lm + 1) + 1).ln() / _l2) + c): out.append((n, t * p, t * q))
    return out
assert all(not _feas50(B) for B in range(1, 47)) and _feas50(47)[0] == (1, 217976794617, 137528045312)
# Rhin tail lock: the measure's own ceiling on k over the entire B = 47 feasibility search stays
# below 1.54e12 (its actual maximum ~ 2.43e11), so sweep-free B = 1 closes with no unbounded tail.
_kupmax = _D50(0)
for _n in range(1, 48):
    _Sw = _D50(_n) + _D50(47 - _n) / _D50(2) ** 8; _cB = _D50(_n) + _A * (_A ** (47 - _n) - 1) / (_A - 1); _kp = _D50(10)
    for _ in range(200): _kp = _cB * (((_Sw * (966 * _kp / _l2 + 1) + 1).ln() / _l2) + 8)
    _kupmax = max(_kupmax, _kp)
assert _kupmax <= _D50("1.54e12")
print("  a failure has at least 47 odd runs (weight tied to height; first length not excluded: 47 runs at 217976794617/137528045312); 27 rounds up and -5 down at place 5")

# Exact-integer verification of the 2x2 affine algebra (E, O, V, Theta)
# and the situational complement barycenter pair c + c-bar = -1
from fractions import Fraction as _Frac2
def _mm2(A, B):
    return (
        (A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]),
        (A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]),
    )
def _mv2(A, v):
    return (A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1])
def _ma2(A, B, s=1):
    return (
        (A[0][0] + s * B[0][0], A[0][1] + s * B[0][1]),
        (A[1][0] + s * B[1][0], A[1][1] + s * B[1][1]),
    )
_I2 = ((1, 0), (0, 1))
_E2 = ((1, 0), (0, 2))
_O2 = ((3, 1), (0, 2))
_V2 = ((-1, -1), (0, 1))
_T2 = ((0, 1), (0, 0))
assert _mm2(_V2, _V2) == _I2
assert _mm2(_T2, _T2) == ((0, 0), (0, 0))
assert _ma2(_E2, _O2) == ((4, 1), (0, 4)) == _ma2(((4, 0), (0, 4)), _T2)
assert _ma2(_mm2(_O2, _E2), _mm2(_E2, _O2), -1) == _T2
assert _mm2(_mm2(_V2, _T2), _V2) == ((0, -1), (0, 0))
assert _mm2(_mm2(_V2, _E2), _V2) == ((1, -1), (0, 2))
assert _mm2(_mm2(_V2, _O2), _V2) == ((3, 0), (0, 2))
_n_runs_2x2 = 0
for _L2 in range(1, 9):
    _sumR = ((0, 0), (0, 0))
    for _bits in range(1 << _L2):
        _R = _I2
        for _j in range(_L2):
            _R = _mm2(_O2 if (_bits >> _j) & 1 else _E2, _R)
        _M2, _C2, _W2 = _R[0][0], _R[0][1], _R[1][1]
        _mu2 = _W2 - _M2
        _Z2 = _C2 + _mu2
        assert _W2 == (1 << _L2) and _R[1][0] == 0
        assert _mm2(_mm2(_V2, _R), _V2) == ((_M2, -_Z2), (0, _W2))
        assert _mv2(_R, (_C2, _mu2)) == (_W2 * _C2, _W2 * _mu2)
        assert _mv2(_V2, (_C2, _mu2)) == (-_Z2, _mu2)
        assert _mv2(_mm2(_mm2(_V2, _R), _V2), (-_Z2, _mu2)) == (-_W2 * _Z2, _W2 * _mu2)
        assert _Frac2(_C2, _mu2) + _Frac2(-_Z2, _mu2) == -1 and (_C2 - _Z2) == -_mu2
        # Adjugate MW * R^{-1} = [[W, -C], [0, M]] and complement residual (VRV - WI)(~x0, 1)^T = (W*Delta, 0)^T
        _adj = ((_W2, -_C2), (0, _M2))
        assert _mm2(_adj, _R) == ((_M2 * _W2, 0), (0, _M2 * _W2))
        _VRV = _mm2(_mm2(_V2, _R), _V2)
        _R_m_W = _ma2(_R, ((_W2, 0), (0, _W2)), -1)
        _VRV_m_W = _ma2(_VRV, ((_W2, 0), (0, _W2)), -1)
        _u2 = (-_C2 * pow(_M2, -1, _W2)) % _W2
        _v2 = (_M2 * _u2 + _C2) // _W2
        _d2 = _u2 - _v2
        assert _mv2(_R_m_W, (_u2, 1)) == (-_W2 * _d2, 0)
        assert _mv2(_VRV_m_W, (-1 - _u2, 1)) == (_W2 * _d2, 0)
        _sumR = _ma2(_sumR, _R)
        _n_runs_2x2 += 1
    assert _sumR == ((4 ** _L2, _L2 * (4 ** (_L2 - 1))), (0, 4 ** _L2))
# Zero-winding identity Delta_q = q*Delta_1 - mu*floor(q*u/W): kappa_1 == 0 identically, kappa_5 >= 1 on all 13 3x+5 failures
_zw_q5_fails = (3, 7, 11, 19, 23, 71, 99, 103, 123, 171, 187, 259, 347)
for _x5 in _zw_q5_fails:
    _y5, _W5, _M5, _C5 = _x5, 1, 1, 0
    while _W5 <= _M5:
        if _y5 & 1: _C5 = 3 * _C5 + _W5; _M5 *= 3; _y5 = (3 * _y5 + 5) // 2
        else: _y5 //= 2
        _W5 *= 2
    _mu5 = _W5 - _M5
    _u1 = (-_C5 * pow(_M5, -1, _W5)) % _W5
    _v1 = (_M5 * _u1 + _C5) // _W5
    _d1 = _u1 - _v1
    _kap1 = _u1 // _W5
    _kap5 = (5 * _u1) // _W5
    assert _kap1 == 0 and _kap5 >= 1
    assert _x5 == 5 * _u1 - _kap5 * _W5 and (_x5 - _y5) == 5 * _d1 - _mu5 * _kap5 <= 0
# Complement-product contraction M(r)M(r_bar) = 3^L < 4^L = W^2 (reversing for 5x+1)
for _Lc in range(1, 9):
    _Wc = 1 << _Lc
    for _mc in range(_Wc):
        _kc = bin(_mc).count("1")
        assert (3 ** _kc) * (3 ** (_Lc - _kc)) == 3 ** _Lc < 4 ** _Lc == _Wc * _Wc
        assert 5 ** _Lc > 4 ** _Lc
# Sweep-free B = 1 unconditional exclusion: exact check for k = 2..138; Rhin's measure alone suffices well before k = 139
for _a1 in range(2, 139):
    _m1 = (3 ** _a1).bit_length()
    _n1 = _m1 - _a1
    _mu1 = (1 << _m1) - (3 ** _a1)
    _t0 = pow(3 ** _a1, -1, 1 << _n1)
    _num1 = _mu1 * _t0 - ((1 << _n1) - 1)
    assert _num1 % (1 << _n1) == 0 and (_num1 >> _n1) >= 1
# A single odd run r = 1^k 0^n has first-crossing length m = (3^k).bit_length() = ceil(k log2 3) (so m = 221
# at k = 139, not the floor 220). Rhin's measure mu > 3^k m^-13.3 alone forces mu*u > C once 2^k - 1 >= m^13.3
# -- first at k = 97 (m = 154); Prop 8(ii)'s 2^k - 1 >= k m^13.3/3 first at k = 103 (m = 164). The loop above
# covers k <= 138 exactly, so B=1 is excluded unconditionally at every length.
# Exact-integer power form of Rhin crossovers (zero float rounding: 13.3 = 133/10, 26.6 = 133/5; sharp predecessors m(96)=153, m(102)=162):
assert (3 ** 139).bit_length() == 221 and (3 ** 97).bit_length() == 154 and (3 ** 96).bit_length() == 153 and (3 ** 103).bit_length() == 164 and (3 ** 102).bit_length() == 162
assert (2 ** 97 - 1) ** 10 >= 154 ** 133 and (2 ** 96 - 1) ** 10 < 153 ** 133                                # Rhin crossover sharp at k = 97 (predecessor m(96)=153 fails)
assert (3 * (2 ** 103 - 1)) ** 10 >= (103 ** 10) * (164 ** 133) and (3 * (2 ** 102 - 1)) ** 10 < (102 ** 10) * (162 ** 133)  # Prop 8(ii) sharp at k = 103 (predecessor k=102, m(102)=162 fails)
# Lemma 2 / Prop 8 derived analytic crossovers, and Appendix C's derived constants (exact integers & 120-digit Decimal):
assert (2 ** (206 - 1)) ** 5 >= 206 ** 133 and (2 ** (205 - 1)) ** 5 < 205 ** 133                            # 2^(m-1) >= m^26.6 from m = 206 (< 220)
assert all(2 * ((1 << (3 ** _k).bit_length()) - 3 ** _k) ** 2 >= (1 << (3 ** _k).bit_length()) for _k in range(2, 140))
_lg2_3_d = _D50(3).ln() / _l2
_lg2_16_15_d = (_D50(16) / _D50(15)).ln() / _l2
assert (_D50(1) / (3 * _lg2_3_d) < _D50(10) / _D50(47)
        and _D50(483) / (_lg2_3_d ** 2) < _D50(193)
        and _D50(2) / _lg2_16_15_d < _D50("21.5")
        and _D50("14.3") * (_D50(1) + _D50(1) / _lg2_3_d) < _D50(24)
        and (_D50(483).ln() / _l2) + _D50(1) < _D50(10))
# Ceiling-staircase dominance (Appendix C: boundary vector r*(m) narrows sub-2^40 near-miss zone {27, 47, 63} to {47} alone):
def _Fr_ceil(_x, _w):
    for _b in _w:
        _x = -((-3 * _x) // 2) if _b else -((-_x) // 2)
    return _x
def _boundary_vec(_L):
    # Greatest-offset (mechanical) boundary word r*(L) of length L: odd steps at floor(i log_2 3)
    _k = 0
    while (3 ** (_k + 1)) < (1 << _L): _k += 1
    if _k < 2 or not ((1 << (_L - 1)) < (3 ** _k) < (1 << _L)): return None
    _places = {(3 ** _i).bit_length() - 1 for _i in range(_k)}
    if len(_places) != _k: return None
    return tuple(1 if _j in _places else 0 for _j in range(_L))
for _x_nm, _expect_in_zone in ((27, False), (47, True), (63, False)):
    _w_nm = _mfc(_x_nm)[0]
    _W_nm = 1 << len(_w_nm)
    _u_nm, _v_nm = _x_nm, _mfc(_x_nm)[1][-1]
    assert 2 * (_u_nm - _v_nm) == (2 * _u_nm + 1) - _Fr_ceil(2 * _u_nm + 1, _w_nm)       # antipode identity
    _bw_nm = _boundary_vec(len(_w_nm))
    assert _bw_nm is not None
    _a_nm = (2 * _u_nm + 1) % _W_nm
    assert (_Fr_ceil(_a_nm, _bw_nm) >= _a_nm) == _expect_in_zone                         # 27, 63 clear; 47 alone remains
# Zero-turn jump q_min(r) in {1} U (W/u, inf) and congruence non-closure (Empirical Observation C.2):
_n_ztj = 0
for _x0 in range(3, 1 << 11, 4):
    _f = _mfc(_x0)
    if _x0 >= _f[2] or sum(_f[0]) < 2: continue
    _w = _f[0]; _u = _x0; _v = _f[1][-1]; _W, _M = _f[2], _f[3]; _mu = _W - _M; _D = _u - _v; _C = _mC(_w)[0]
    assert _D >= 1
    # Theorem C(i): no q <= W/u lies in Q_r when Delta >= 1 (zero-turn jump)
    _q_cap = _W // _u
    for _q in range(1, min(_q_cap, 200) + 1):
        assert -((-_q * _D) // _mu) > (_q * _u) // _W
    # Theorem I: for moduli N in {2,3,4,5,6,7,12,mu}, q = 1 + 6*N*t >= ceil(mu*W/C) gives qC == C (mod N) and fails on r
    if _x0 < 200:
        for _modN in (2, 3, 4, 5, 6, 7, 12, _mu):
            _step6N = 6 * _modN
            _qmin_thI = -((-_mu * _W) // _C)
            _tI = max(1, -((-(_qmin_thI - 1)) // _step6N))
            _qI = 1 + _step6N * _tI
            assert (_qI % _step6N == 1) and ((_qI * _C) % _modN == _C % _modN)
            assert -((-_qI * _D) // _mu) <= (_qI * _u) // _W
    _n_ztj += 1
assert _n_ztj >= 100
# Exact q_min(r) = ceil(W/u) for near-miss starts 27, 47, 63 (Theorem C(iii): u*Delta <= C)
for _x_nm in (27, 47, 63):
    _f = _mfc(_x_nm); _w = _f[0]; _u = _x_nm; _v = _f[1][-1]; _W, _M = _f[2], _f[3]; _mu = _W - _M; _D = _u - _v; _C = _mC(_w)[0]
    assert _u * _D <= _C
    _qstar = -((-_W) // _u)
    assert -((-_qstar * _D) // _mu) <= (_qstar * _u) // _W and -((-((_qstar - 1) * _D)) // _mu) > ((_qstar - 1) * _u) // _W
# No local linear carry Lyapunov potential (section 7 Farkas remark), unconditional over all x > 0, verified
# in exact Q^10 from 10 explicit positive orbits. The carry state past the digits (form C) has 10 features
# (k, lead, n, T, T1, T2, L3, c3, a, e); re-simulate each witness start, re-derive its feature vectors, and
# check (i) sum y_t dF_t = sum y_s F_s with sum y_t = 1, y >= 0 (so eps* <= 0: no strictly decreasing
# nonnegative linear potential), and (ii) the post-digit transitions of the 10 starts span Q^10 (rank 10
# rules out nonzero linear invariants). Decrease alone is possible:
# lead - 2k decreases on every step but fails nonnegativity.
_p3f = [1]
for _ in range(500): _p3f.append(_p3f[-1] * 3)
_bl3f = [p.bit_length() for p in _p3f]
def _carry_features(x, cap=400):
    h = abs(x).bit_length(); t = []; mod = []; k = 0; m = -x; y = x; j = 0; extra = -1
    rows = []; Ts = []; rs = []; ks = []
    while True:
        Tj = sum(ti & 1 for ti in t); r = (Tj + m) & 1
        if j >= h:
            Ts.append(Tj); rs.append(r); ks.append(k)
            if extra < 0:
                L3 = sum(t[i] // _p3f[i] for i in range(k))
                c3 = (3 * m * _p3f[k - 1] + y) // _p3f[k - 1] - L3 if k >= 1 else 0
                rows.append([k, _bl3f[k] - j, m, Tj, L3, c3, r])
        m = (m + Tj + r) >> 1
        for i in range(k):
            ti = t[i]; t[i] = (ti + mod[i]) >> 1 if ti & 1 else ti >> 1
        if r:
            k += 1; t.append((_p3f[k] + 1) >> 1); mod.append(_p3f[k]); y = (3 * y + 1) >> 1
        else:
            y >>= 1
        j += 1
        if extra >= 0:
            extra += 1
            if extra >= 9: break
        elif j >= _bl3f[k]:
            extra = 0
        elif j - h >= cap:
            raise RuntimeError(f"_carry_features cap={cap} reached before crossing at x={x}")
    full = []
    for s in range(len(rows)):
        kk, lead, n, Tj, L3, c3, r = rows[s]
        T1 = Ts[s + 1] - (r if (kk + 1) % 2 == 0 else 0)
        T2 = Ts[s + 2] - r - (rs[s + 1] if (ks[s + 1] + 1) % 2 == 0 else 0)
        a = 0
        while a < 8 and rs[s + a] == 1: a += 1
        e = 0
        while e < 8 and rs[s + e] == 0: e += 1
        full.append((kk, lead, n, Tj, T1, T2, L3, c3, a, e))
    return full
_Dfk = 452054509
_twit = [((3041391, 112), 103349574), ((28923, 40), 138639849), ((1191783, 53), 43973009),
         ((3864015, 99), 77810652), ((3137471, 168), 40432438), ((3167871, 32), 30331358),
         ((2013343, 69), 17517629)]
_swit = [((2661247, 79), 1062677), ((4030623, 60), 4654228), ((197103, 22), 448592)]
assert sum(_n for _, _n in _twit) == _Dfk                      # transition weights sum to 1
assert all(_n > 0 for _, _n in _twit + _swit)                  # every witness weight is strictly positive
assert all(_pl >= abs(_x).bit_length() for (_x, _pl), _ in _twit + _swit)   # every witness is a post-digit transition (place >= the start's bit-length, so f[place-hh] is in range)
_featfk = {x: _carry_features(x) for (x, _), _n in _twit + _swit}
_combfk = [F(0)] * 10
for (x, place), num in _twit:
    f = _featfk[x]; _hh = abs(x).bit_length(); v0 = f[place - _hh]; v1 = f[place + 1 - _hh]
    for i in range(10): _combfk[i] += F(num, _Dfk) * (v1[i] - v0[i])
for (x, place), num in _swit:
    f = _featfk[x]; _hh = abs(x).bit_length(); v = f[place - _hh]
    for i in range(10): _combfk[i] -= F(num, _Dfk) * v[i]
assert all(c == 0 for c in _combfk)                            # Farkas: eps* <= 0
_dfsfk = set()
for x in _featfk:
    f = _featfk[x]
    for s in range(len(f) - 1): _dfsfk.add(tuple(f[s + 1][i] - f[s][i] for i in range(10)))
_rowsfk = [[F(v) for v in r] for r in _dfsfk]; _Rfk = 0
for _c in range(10):
    _piv = next((i for i in range(_Rfk, len(_rowsfk)) if _rowsfk[i][_c] != 0), None)
    if _piv is None: continue
    _rowsfk[_Rfk], _rowsfk[_piv] = _rowsfk[_piv], _rowsfk[_Rfk]; _pv = _rowsfk[_Rfk][_c]
    for i in range(len(_rowsfk)):
        if i != _Rfk and _rowsfk[i][_c] != 0:
            _fac = _rowsfk[i][_c] / _pv; _rowsfk[i] = [_rowsfk[i][jj] - _fac * _rowsfk[_Rfk][jj] for jj in range(10)]
    _Rfk += 1
assert _Rfk == 10
assert {d[1]-2*d[0] for d in _dfsfk} == {-2,-1}
assert all(_featfk[x][j-x.bit_length()][1] < 2*_featfk[x][j-x.bit_length()][0]
           for (x,j),_ in _swit)

# Sweep-free B <= 13 unconditional odd-run exclusion (modulo Rhin's measure m^-13.3, ZERO external 2^40 sweep):
# Every first crossing with B odd runs satisfies C < B*3^k (each run starts at 2^{p_t} <= 3^{o_t}) and
# y_{t+1}+1 <= (3^{a_t} s_t + 1)/2 < (y_t+1)^alpha (alpha = log_2 3), so k <= ((alpha^B-1)/(alpha-1))*log_2(u+1).
# For B = 13: Rhin kills every k >= 165,412; exact upper semiconvergent records confine k < 165,412 to u <= 31,623;
# and direct exact-integer check clears all odd 3 <= u <= 31,623.
_a_d = _lg2_3_d
_p0d, _q0d, _p1d, _q1d = 0, 1, 1, 0
_xd = _a_d
_convs_d = []
for _ in range(52):
    _aid = int(_xd)
    _p2d, _q2d = _aid * _p1d + _p0d, _aid * _q1d + _q0d
    _convs_d.append((_aid, _p2d, _q2d))
    _p0d, _q0d, _p1d, _q1d = _p1d, _q1d, _p2d, _q2d
    _xd = _D50(1) / (_xd - _aid)
_urecs_d = []
for _jj in range(1, 22):
    _pp, _qp = _convs_d[2 * _jj - 1][1], _convs_d[2 * _jj - 1][2]
    _pe, _qe = _convs_d[2 * _jj][1], _convs_d[2 * _jj][2]
    _an = _convs_d[2 * _jj + 1][0]
    if _qp > 10**25:
        break
    for _tt in range(_an):
        _pp_t, _qp_t = _pp + _tt * _pe, _qp + _tt * _qe
        _urecs_d.append((_qp_t, _pp_t, (_D50(_pp_t) - _D50(_qp_t) * _a_d) * _l2))
_c13_d = (_a_d - _D50(1)) / (_a_d ** 13 - _D50(1))
_k_rhin13 = 165412
_m_rhin13 = int(_D50(_k_rhin13) * _a_d) + 1
assert _D50(_k_rhin13) * _c13_d * _l2 > _D50(13).ln() + _D50("13.3") * _D50(_m_rhin13).ln()
assert _c13_d * _l2 > _D50("13.3") * _a_d / (_D50(_k_rhin13) * _a_d + _D50(1))   # derivative strictly positive for all k >= 165,412
_max_u13 = 0
for _idx in range(len(_urecs_d) - 1):
    _qlo, _plo, _gap = _urecs_d[_idx]
    if _qlo > _k_rhin13:
        break
    _qeff = max(2, _qlo)
    _umx = int(_D50(13) / _gap)
    if _D50(_qeff) * _c13_d * _l2 <= _D50(_umx + 1).ln():
        if _umx > _max_u13:
            _max_u13 = _umx
assert _max_u13 == 31623
for _u13 in range(3, _max_u13 + 1, 2):
    _y13 = _u13; _W13 = 1; _M13 = 1
    while _W13 <= _M13:
        if _y13 & 1:
            _y13 = (3 * _y13 + 1) >> 1; _M13 *= 3
        else:
            _y13 >>= 1
        _W13 <<= 1
    assert _u13 - _y13 >= 1
# Barina 2^71 extension of Prop C.3: B <= 90 excluded at critical record (325919355854421968365 / 205632218873398596256), B = 91 first admissible
_k_b71, _m_b71 = 205632218873398596256, 325919355854421968365
_gap_b71 = (_D50(_m_b71) - _D50(_k_b71) * _a_d) * _l2
_invg_b71 = _D50(1) / _gap_b71 + _D50(1)
_X71 = _D50(2) ** 71
def _b71_admissible(_Bval):
    for _tau in range(0, 17):
        _ok = False
        for _B0 in range(1, _Bval + 1):
            _Sw = _D50(_B0) + _D50(_Bval - _B0) / (_D50(2) ** _tau)
            _xh = _Sw * _invg_b71
            if _xh <= _X71:
                continue
            _L0 = (_xh + _D50(1)).ln() / _l2
            if (_D50(_B0) + _a_d * (_a_d ** (_Bval - _B0) - _D50(1)) / (_a_d - _D50(1))) * (_L0 + _D50(_tau)) >= _D50(_k_b71):
                _ok = True; break
        if not _ok:
            return False
    return True
assert (not _b71_admissible(90)) and _b71_admissible(91)
# Non-symmetric inversion differential g = (C W^-1 mod mu) - floor(C/W), nearest-rounding monotonicity (q = +-1),
# unconditional pinch mu >= 2^{m-k}, front mod-3 carry, horizon-bit alias, both-face box bound Delta <= mu - ceil(Z/M),
# and cyclic carry operator A_r = 2P - D_r (det = (-1)^{m-1} mu, w^T A_r = mu e_0^T, w^T r = C):
for _kp in range(2, 200):
    _mp = (3 ** _kp).bit_length()
    assert (1 << _mp) - (3 ** _kp) >= (1 << (_mp - _kp))
for _x_g in (27, 47, 63, 7, 11, 15, 31, 127):
    _fg = _mfc(_x_g); _wg = _fg[0]; _ug = _x_g; _vg = _fg[1][-1]; _Wg, _Mg = _fg[2], _fg[3]; _mug = _Wg - _Mg
    _Cg, _Wg2, _Mg2 = _mC(_wg); assert _Wg2 == _Wg and _Mg2 == _Mg; _Zg = _Cg + _mug; _Dg = _ug - _vg
    _Eg = (_Cg * pow(_Wg, -1, _mug)) % _mug
    _gg = _Eg - (_Cg // _Wg)
    assert _Dg >= 1 and _gg >= 1 and _Dg <= _mug - (-(-_Zg // _Mg))               # g >= 1 & both-face box bound
    _hg = ((_Cg + _Mg * _ug) >> len(_wg)) & 1
    assert _hg == (_vg & 1) and ((_Dg + _hg) & 1) == 1                            # horizon-bit alias parity
# Exact 3x+5 / 3x+7 witnesses where winding drives g <= 0:
def _q_diff(_x0q, _qq):
    _yq = _x0q; _Wq = 1; _Mq = 1; _Cq = 0
    while _Wq <= _Mq:
        if _yq & 1:
            _Cq = 3 * _Cq + _qq * _Wq; _Mq *= 3; _yq = (3 * _yq + _qq) >> 1
        else:
            _yq >>= 1
        _Wq <<= 1
    _muq = _Wq - _Mq
    _Eq = (_Cq * pow(_Wq, -1, _muq)) % _muq
    return _x0q - _yq, _Eq, _Cq // _Wq, _Eq - (_Cq // _Wq)
assert _q_diff(99, 5) == (-10, 10, 13, -3) and _q_diff(19, 5) == (0, 0, 2, -2) and _q_diff(5, 7) == (0, 0, 2, -2)
# Nearest-rounding equivariant even-step monotonicity holds iff q = +-1 (breaks at x=2 vs x=3 for |q|>=3):
for _qm in (1, -1):
    assert all((((_x + _qm) >> 1) if (_x & 1) else (_x >> 1)) <= ((((_x + 1) + _qm) >> 1) if ((_x + 1) & 1) else ((_x + 1) >> 1)) for _x in range(-20, 21))
for _qm in (3, 5, 7):
    assert (2 >> 1) > ((3 - _qm) >> 1)                                            # non-monotone for |q| >= 3
# Cyclic carry operator A_r = 2P - D_r check on x0 = 7 (m=7, k=4, mu=47, C=73):
_w7 = [1, 1, 1, 0, 1, 0, 0]; _m7 = 7; _k7 = 4; _o7 = 0; _wt7 = []
for _j7, _b7 in enumerate(_w7):
    if _b7: _o7 += 1
    _wt7.append((1 << _j7) * (3 ** (_k7 - _o7)))
_A7 = [[(2 if _c7 == (_r7 + 1) % _m7 else 0) - ((3 ** _w7[_r7]) if _c7 == _r7 else 0) for _c7 in range(_m7)] for _r7 in range(_m7)]
_wA7 = [sum(_wt7[_r7] * _A7[_r7][_c7] for _r7 in range(_m7)) for _c7 in range(_m7)]
assert _wA7 == [47, 0, 0, 0, 0, 0, 0] and sum(_wt7[_j7] * _w7[_j7] for _j7 in range(_m7)) == 73
# Closed-form Walsh-Fourier transform of C(r) and full coset offset residual (-1)^p |H_L|/2 mod 2^L (L=8,16),
# plus three-word horizon lock u = R + H - 2(R & H) and carry-floor jump floor(mu*v/M) - floor(mu*u/W) = floor(C/M) - floor(C/W):
for _Lw in (4, 8):
    _Ww = 1 << _Lw
    _Ctab = []
    for _rw in range(_Ww):
        _Cw = 0; _wp = 1
        for _jw in range(_Lw):
            if (_rw >> _jw) & 1: _Cw = 3 * _Cw + _wp
            _wp <<= 1
        _Ctab.append(_Cw)
    assert sum(_Ctab) == _Lw * (1 << (2 * _Lw - 2))
    for _cw in range(1, _Ww):
        _wtc = bin(_cw).count("1"); _ac = (_cw & -_cw).bit_length() - 1
        _ws = sum((-_Ctab[_rw] if (bin(_cw & _rw).count("1") & 1) else _Ctab[_rw]) for _rw in range(_Ww))
        assert _ws == ((-1) ** _wtc) * (_ac + 2) * (1 << (2 * _Lw - 2 - _wtc))
for _Lh in (8, 16):
    _Wh = 1 << _Lh; _Nh = _Wh // (2 * _Lh); _csum = {}
    for _rh in range(_Wh):
        _ph = bin(_rh).count("1") & 1; _sh = 0; _Ch = 0; _wph = 1
        for _jh in range(_Lh):
            if (_rh >> _jh) & 1: _sh ^= _jh; _Ch = 3 * _Ch + _wph
            _wph <<= 1
        _csum[(_ph, _sh)] = _csum.get((_ph, _sh), 0) + _Ch
    for (_ph, _sh), _sv in _csum.items():
        assert (_sv % _Wh) == ((_Nh // 2) if _ph == 0 else (_Wh - _Nh // 2))
# Three-word horizon lock u = R + H - 2(R & H) and carry-floor jump on all 256 words of L=8 + witness 11101100:
_opposite = 0
for _rw in range(256):
    _uw = 0; _vw = 0; _Hw = 0; _Cw = 0; _Mw = 1; _wjw = 1
    for _jw in range(8):
        _rb = (_rw >> _jw) & 1
        _hj = _vw & 1; _bj = _rb ^ _hj
        if _hj: _Hw |= (1 << _jw)
        if _bj: _uw |= (1 << _jw)
        _vs = _vw + _bj * _Mw
        _vw = (_vs >> 1) + (_vs & 1) * (_vs + 1)
        if _rb: _Cw = 3 * _Cw + _wjw; _Mw *= 3
        _wjw <<= 1
    assert (_uw ^ _rw ^ _Hw) == 0 and _uw == _rw + _Hw - 2 * (_rw & _Hw)
    # Follow both rules. Complementing the input alone need not
    # complement the parity record of the original map.
    x, paired, other = _uw, ~_uw, ~_uw
    opposite = True
    for j in range(8):
        assert x & 1 == (_rw >> j) & 1 and paired == ~x
        opposite &= (other ^ x) & 1
        paired = (paired-1)//2 if paired & 1 else 3*paired//2
        x, other = _mT(x), _mT(other)
    assert paired == ~x and x == _vw
    _opposite += opposite
    _muw = 256 - _Mw
    if _muw > 0:
        assert (_muw * _vw) // _Mw - (_muw * _uw) // 256 == (_Cw // _Mw) - (_Cw // 256)
assert _opposite == 16
# Specific carry-floor jump witness w = 11101100 (M=243 < C=251 < W=256, Delta=1):
_c_jmp, _w_jmp, _m_jmp = _mC([1, 1, 1, 0, 1, 1, 0, 0])
assert (_w_jmp, _m_jmp, _c_jmp) == (256, 243, 251) and (_c_jmp // _m_jmp) - (_c_jmp // _w_jmp) == 1

# Oriented b_{6k+4} <= 0 reconstruction (exact +1-coefficient sum along R(x)) & 3x-1 sign-flip twin (b_7 = b_25 = -1):
def _R_p1(_x):
    return (_x >> 1) if (_x & 1) == 0 else ((3 * _x + 1) >> 2 if (_x & 3) == 1 else (_x - 1) >> 1)
for _k_b in range(200):
    assert _mT(6 * _k_b + 4) == _mT(2 * _k_b + 1) and _mT(4 * _k_b + 3) == 6 * _k_b + 5
for _x_b in range(2, 500):
    _y_b = _x_b
    while _y_b > 1:
        _ny_b = _R_p1(_y_b)
        assert 1 <= _ny_b < _y_b
        _y_b = _ny_b
def _comp_3m1(_n):
    _seen = {}
    _c, _s = _n, 0
    while _c not in _seen:
        _seen[_c] = _s
        _c = (_c >> 1) if (_c & 1) == 0 else ((3 * _c - 1) >> 1)
        _s += 1
    return min(_v for _v, _st in _seen.items() if _st >= _seen[_c])
_f5_b = lambda _n: 1 if _comp_3m1(_n) == 5 else 0
_f17_b = lambda _n: 1 if _comp_3m1(_n) == 17 else 0
assert (_f5_b(8) - _f5_b(7)) == -1 and (_f17_b(26) - _f17_b(25)) == -1

print(f"  2x2 affine algebra (E, O, V, Theta), complement-product contraction, zero-winding (all 13 3x+5 failures; g=-3 at x0=99), nearest-rounding monotonicity (q=+-1), sweep-free B<=13 exclusion (k>=165,412 Rhin + u<=31,623 exact, plus Barina 2^71 B>=91), pinch mu>=2^(m-k), cyclic carry matrix A_r=2P-D_r, Walsh-Fourier C-hat & Hamming coset offset residual (-1)^p |H_L|/2 mod 2^L (L=8,16), horizon lock u=R+H-2(R&H) & carry-floor jump, Theorem U ceiling-staircase (47 alone among 27/47/63), Zero-Turn Jump + Congruence Non-Closure ({_n_ztj} words + exact q_min on 27/47/63), and the Farkas no-linear-carry-potential certificate (10-witness exact Q^10, rank 10) verified across {_n_runs_2x2} runs")

if _PAPER:
    # the paper says what was checked

    page = Path(_PAPER[0]).read_text(encoding="utf-8")
    txt = re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"<style.*?</style>", "", page, flags=re.S))))
    for needle in ("MainStructuralTheorem(thestructureofarun).", "conservedunderV", "Proposition1(oneform,bothfaces,everyscale;cf.Terras[24],Everett[7])", "Proposition2(thelever)", "Proposition3(offsetsandgaps)", "Proposition4(equipoise)", "Proposition5(cosetsums)", "Proposition6(thecyclebound;cf.Crandall[5])", "C=WxL−Mx0=μx0−WΔ=μxL−MΔ", "73=128⋅5−81⋅7=47⋅7−128⋅2=47⋅5−81⋅2", "⟨M,μ⟩=⟨W,M,μ⟩", "Δr+Δs+μrη+μsξ", "threerulerstogetherleavetheoffsetunmade", "WΔ=μx0−C", "itsequipoise", "unitsofMunderit,itsdepth", "rulersmarkedinunitsofWandM", "3Δr=3Δs−(us+1)+ξμr", "3Δ=0−2+5", "L4L−1", "afirstcrossingisatreeoffirstcrossings", "isbelowitsequipoiseμu", "μ≥k+1fork≥2",
                   "Proposition7(everylength;cf.Crandall[5],Lagarias[12])", "Proposition8(firstcrossings,everystart)", "Proposition9(acrossthefirstcrossing)", "L≤17,087,914", "L≤10,444,046", "(3z+1)(W−M)≤kW", "(2w+1)(M−W)≤nM", "k2+k/2", "ρ|cp|/(1−ρ)", "evenresidue", "Firstcrossingsandthelatticeplane", "Arunasatwo-facelever", "Thesinglestructuralobstruction", "(Sylvester)", "Plotarunintheplane", "onthecomplementthecarryis", "MatrixAlgebraandtheDual-FaceLever", "725kn", "differbythedescentitself", "itswholeriseand", "threenumbersstandinorder",
                   "convergentorsemiconvergent", "on11/7",
                   "readsthesameon", "3kj+μv", "atmost964", "(a+2)k2>2x0", "readbackwardon¬x", "Thetwofacessharethemass", "aliasesofoneresidue", "Inwholenumbers", "oneitherscale", "longerthan550", "arrivalparitiesaddtozero", "onlyat27,47,63", "Crandall", "MonksandJ.Yazinski", "T.Tao", "17,087,915",
                   "7.2·10", "Retainingtheparityremainder", "whattheoddstepcontributionsandtheevenstepcontributionsaddupto", "Joiningrunsmultipliestheirmatrices", "barycenter",
                   "Wholelengthsatonce", "Proposition10(threepoints;thefamily3x+q)", "Δ/μ<u/W<v/M", "Thestartsof3x+qthatfailonrarethefractionsp/qin[Δ/μ,u/W),thoseprimetoqthefractionsinlowestterms", "thosethatchangesignarethefractionsin(u/W,v/M]", "(S)saysthatnoneliesinthefirst:0<Δ/μ", "thewaystowriteqCasaμ+bWwitha,b≥0(Popoviciu)", "∑c/W,1.8137", "Themeandoesnotsettleapoint", "2/5liesinoneofthem,thestart171of3x+5", "theintervals(Δ/μ,v/M]ofProposition10thathold0", "ThemembersofProposition10withawholedescentj", "PropositionC.1(uncrossed-taildensityimplies(S))", "Ifthosestartsnumberatmostm2hU(m)foreveryh>40andeverym>h,then(S)holds", "sixstartsstilluncrossedat536", "exactly6times2501dividedbyA", "26.04totwodecimalplaces", "neverfallsbelow3", "pastthelastdigitofvthecolumnsumTl+Nlisnever0modulo3", "PropositionC.2(universallength-4failurefor3x+q,q≥7)", "primitivefailureson1100correspondtofractionsp/qinlowesttermsinside[1/7,3/16)", "Theconjectureneeds(S)atonestartonly", "goroundacycletheyreachwithinsixsteps", "ArunofaoddstepsfromymultipliesPby1+(1−(2/3)a)/y", "<B+1overBoddruns", "Itsrecordhasatleast47oddruns", "y′+1≤(y+1)α", "nolengthisleftforB≤46", "andthesamewithu+1,v+1,Zforu,v,C(thecomplement¬x)", "withthesign-changers,thewaysasaμ+bM", "=1,sinceΔ≡−C/Wmoduloμ", "matchingHercher’s91forcycles[9]", "Neededandseen,ononerecord", "Theleaststartthatdidnotwouldsetarecordforc", "Below236thereare36recordsafterthestart1", "c<6,671below236ateverylength", "thetwocountsarethetwopartsofonesumofproductsovertheoddsteps(Lemma2),subtractedandadded", "K≤43.73and3k/μ≤977.74", "lessthan0.6h+1.2ofK", "andweighsunder3P(x0+1)/(y+1)inK", "K=3x0(P−1)andK¯=(x0+1)(P¯−1)(AppendixA)", "anoddstepcountsasthestartovertheiteratethattakesit", "andwithKitselfatnone", "landsbelowitselfwhenever483kK≤x0", "andall1,228,671,534oflengthatmost40,satisfy", "u−c>2⌊K¯⌋", "the13failuresofProposition10arealltherearebelow232", "12356466735", "33980539439", "5,093,912", "AppendixA.SummaryofResults,WorkedExample,andExact-IntegerVerification", "Standingofeachstatement", "impliestheconjecture", "multiplicativedeviations", "ninthrootofthecount", "593timesinall", "Lemma1(everycut:theendsaresizes,andthejoinisanintegermap)", "Lemma2(thedigits,contributedbytheoddsteps;onestepmoved)", "Lemma3(thresholdssplit)", "Lemma4(theweightthathasnotcrossed)", "Lemma5(everytime)", "Lemma6(threeplaces)", "PropositionC.3(odd-runlowerboundandzero-carryinteriorofafailure)", "afirstcrossingnoneofwhosemovesisreduceddescends", "Onthemassscaleμ", "Lemma7(thereadingsinpairs;themassscaleμ)", "Lemma8(twofamiliesclosedunderjoining)", "Lemma9(everytimeofafirstcrossing)", "Proposition11(thearrivalparitiesareacarry)", "countseveryoddstepalike", "isthefirsttime3", "Everyvector(Lemma8,continued)", "Cosetsums(Proposition5,continued)", "Thelineasarotation", "(Rayleigh)", "(DenjoyandKoksma[10]", "72,058besidethe99,729above", "canfailonlyonanunboundedtrajectory", "−1,−5and−17havenofirstcrossing", "thetwosumsdifferbythesingleresidual", "thestepcontributionsadduptoonestartoftheclass,itsarrivalanditsdescent", "theirsumsgiveoneclassmember,eachdescentcontributionpositiveatafirstcrossing", "atafailureeverycarrybetweenthetwoendsiszero", "h+g<24log2m", "donotdifferinsign", "Popoviciu", "thesumoftheoffsetsbelongstothesumofthefaces", "halfofit,roundedup", "italreadycrossedat1100", "(2x0+1)μ≤C+Z≤n3k", "AppendixC.ExactClosingFormandCarryMechanics", "2,264,815", "31,730", "99,729", "2.1588", "0.843", "71,079.32", "Jchangessignonce", "theiterateistheleastresidueof", "Props.1–11,C.1–C.3;Lemmas1–9(App.B–C)", "uncrossed-tailbound", "Theclassononeline", "EmpiricalObservationC.2(Whichrelationssurviveachangeofpopulation?)", "Thatis57of961.", "EmpiricalObservationC.1(threeinequalitiesacross1.23⋅109crossings)", "holdsthecyclequestionwithinit", "withoneN", "onanegativestartbj=1thereanditisroundeddown", "AppendixB.MatrixIdentitiesandtheStructuralLemmasofaFirstCrossing", "AppendixB,continued.Lemmas5to9", "StructuralBarriersandFalsification", "Twobarriers", "MatrixAlgebra", "selecteddirectlybythekeptremainder", "OE−EO=Θ", "E+O=4I+Θ", "VΘV=−Θ", "V2=I", "Θ2=0", "c+c¯=−1", "VRV=", "2C+μ≤n3k", "3(a+2)kn≤4x0", "WΔ=x0Z+¬x0⋅C", "everytwocolumnshavedeterminantWΔ", "Theoffsetscarrythelength", "μx0>C", "Z<μ(u+1)", "483k2", "km13.3/3", "Rhin", "(S)every", "nostartabove4,614", "17,087,915/10,781,274", "from2to28", "11B83", "standsonthecomplement¬xtoo", "Garner", "Hercher", "Lagarias[12]", "StérinandWoods", "Relationtopriorwork", "Whatisadded,andthestructuraldetermination", "Followoneorbitandyouhavelearnedoneorbit", "Onestructuraldetermination", "provedateverylength,independentof",
                   "extendingTerras’s2,593[24]andGarner’s105,000[8]by162×", "M(r)M(r¯)=3L<4L=W2", "Remark(zero-windingseparation)", "Δq=qΔ1−μωq", "Remark(nolocallinearcarryLyapunovpotential)", "Farkascertificate", "qmin(r)∈{1}∪(W/u,∞)", "closedbyRhinfork≥139andexactcheckfork≤138", "excludeeveryB≤13", "k≥165,412", "u≤31,623", "noneforB≤90", "g=10−13=−3", "monotoneifandonlyifq=±1", "Ar=2P−Dr", "Δ≤μ−⌈Z/M⌉", "μ≥2m−k", "maxFix(Tr)<u", "boundaryvectorr*(m)",
                   "mass-scaleintegerstep", "cosetsofsize|ℋL|", "λscale", "ψcosetsyndrome", "ℓBeattyfloor", "Localscope", "ℓi=⌊ilog23⌋", "ψ=0", "(zerostrict-decreasemargin)", "base2(respectively3)", "totalvariation1/2on0≤t≤1"):
        assert needle in txt, needle
    assert 'content: "November 20, 2026"' in page and page.count("<figure") == 8 and page.count("<table") == 11
    # Figure 3 names the start, first lower arrival and their displacement.
    start = 7
    arrival = start
    for step in range(7):
        arrival = (3 * arrival + 1) // 2 if arrival % 2 else arrival // 2
        assert (arrival < start) == (step == 6)
    figure = re.findall(r'<figure\b[^>]*\bid="fig3"[^>]*>(.*?)</figure>', page, re.S)
    assert len(figure) == 1, "expected one Figure 3"
    drawings = re.findall(r'<svg\b[^>]*>(.*?)</svg>', figure[0], re.S)
    assert len(drawings) == 1, "expected one drawing inside Figure 3"
    labels = [html.unescape(re.sub(r"<[^>]+>", "", label))
              for label in re.findall(r"<text\b[^>]*>(.*?)</text>", drawings[0], re.S)]
    expected = f"rulers W=128, M=81, μ=47 leave C=73 unmade at depths u={start}, v={arrival}, Δ={start-arrival}"
    assert labels.count(expected) == 1, "Figure 3 must label the start, arrival and descent together"
    # The print footer and the on-screen byline belong to the same edition.
    authors = re.findall(r'<meta name="author" content="([^"]+)">', page)
    assert authors == ["TheCosmicPattern"], "author metadata"
    byline = authors[0]
    assert page.count(f" — {byline}</title>") == 1, "title attribution"
    for selector in ("@bottom-right", ".titleblock::after"):
        assert re.findall(re.escape(selector) + r'\s*\{\s*content: "([^"]+)";', page) == [byline], selector
    print("HTML checked: paper text, figures, tables and attribution")
    vis = re.sub(r"<style.*?</style>", "", page, flags=re.S)
    for w in ("honest", " is given by", "it can be shown", "brute"):
        assert w not in vis.lower(), w
_TEX = [a for a in sys.argv[1:] if a.endswith(".tex")]
if _TEX:
    _tex_src = Path(_TEX[0]).read_text(encoding="utf-8")
    for _tn in ("\\begin{proposition}", "\\begin{lemma}", "\\begin{propapp}", "17,087,915", "10,444,046", "165,412", "31,623", "Farkas"):
        assert _tn in _tex_src, _tn
for pdf in _PDF:
    # Compressed page objects need a PDF parser. Reflow can change the
    # page count while a different article can have exactly as many pages.
    text = subprocess.check_output(["pdftotext", "-layout", str(Path(pdf).resolve()), "-"],
                                   encoding="utf-8")
    visible = re.sub(r"\s+", "", text).casefold()
    for witness in ("whenremaindersareretained", "structureanddescentinthe3x+1process",
                    "proposition8", "lemma9", "references"):
        if witness not in visible:
            sys.exit(f"PDF missing {witness}: {pdf}")
    print("PDF checked: title and selected passages in", pdf)
print("ALL CHECKS PASSED (step, Propositions 1-11, Lemmas 1-9, Appendix C, identities (1)-(8), the sweep of |x| <= 2^29, the limits for 2^29 and for 2^40, the partial quotients of log_2 3)")
