#!/usr/bin/env python3
"""Gate verifier (R28): the first-crossing words as a complete prefix code, and the interval of a word.  Exact integers.

A9  (complete code).  Every residue class modulo 2^L has exactly one L-letter word (Terras); a class either carries a
    first-crossing word of some length j <= L or is uncrossed:   sum_{j<=L} |F_j| 2^(L-j) + |U_L| = 2^L.
    Local rule: |U_(L+1)| = 2 |U_L| - |F_(L+1)|  -- each uncrossed class splits in two; at a boundary class
    (3^k < 2^(L+1)) exactly one half is emitted as a codeword; nothing is lost and nothing overlaps.
A10 (the interval of a word; operator's PRCT Thm 22.4 on disk).  For a first-crossing word w with start u, descent
    Delta, mass mu, W = 2^L:  I_w = [Delta/mu, u/W] has length C/(mu W), and 3x+q fails (S) on w exactly when a
    fraction with denominator q lies in I_w.  q = 1 is the fraction 0/1.  Mediants: the failing q are closed under +.
A11 (inversion by completeness).  For P < 2^L:  #{w in F_L : u_w <= P} = #{n <= P : tau(n) = L}: failures at length L inject into
    the integers below the ceiling whose first crossing is L -- exact, no independence assumed.
Controls: a class counted twice breaks A9; the interval shifted by one unit of 1/(mu W) breaks A10.
"""
from fractions import Fraction

def T(x, q=1): return (3 * x + q) >> 1 if x & 1 else x >> 1

def strata(L):
    """for j = 1..L: first-crossing words of length j as (k, C); and the uncrossed count at each j."""
    F = {}; U = {}
    cur = [(0, 0)]                                   # uncrossed prefixes (k, C) of length j
    for j in range(L):
        nxt = []; emitted = []
        for k, C in cur:
            for b in (1, 0):
                k2 = k + b; C2 = 3 * C + (1 << j) if b else C
                if (1 << (j + 1)) < 3 ** k2: nxt.append((k2, C2))
                else: emitted.append((k2, C2))
        # a word is uncrossed while 2^i < 3^k_i for 1 <= i; the empty prefix is uncrossed
        cur = nxt; F[j + 1] = emitted; U[j + 1] = len(cur)
    return F, U

def main():
    L = 20; F, U = strata(L)
    for l in range(1, L + 1):
        assert sum(len(F[j]) << (l - j) for j in range(1, l + 1)) + U[l] == 1 << l                 # A9
        if l > 1: assert U[l] == 2 * U[l - 1] - len(F[l])
    assert sum(len(F[j]) << (L - j) for j in range(1, L + 1)) + U[L] + len(F[5]) != 1 << L          # control
    pairs = 0; ctrl = 0
    for l in (4, 5, 7, 8, 10, 12, 13):
        k = F[l][0][0]; W = 1 << l; mu = W - 3 ** k; i3 = pow(3 ** k, -1, W)
        for _, C in F[l]:
            u = (-C * i3) % W; v = (3 ** k * u + C) >> l; D = u - v
            lo, hi = Fraction(D, mu), Fraction(u, W)
            assert hi - lo == Fraction(C, mu * W)
            fails = []
            for q in (1, 5, 7, 11, 13, 17, 19, 23, 25, 29):
                x0 = (q * u) % W
                if x0 == 0: continue
                x = x0
                for _ in range(l): x = T(x, q)
                direct = x >= x0
                p_lo = -((-lo.numerator * q) // lo.denominator)                                    # ceil(q lo)
                has = Fraction(p_lo, q) <= hi
                assert direct == has; pairs += 1
                bad = Fraction(-((-(lo.numerator * q + 1 * q)) // lo.denominator), q) <= hi + Fraction(1, mu * W)
                ctrl += (bad != has)
                if direct: fails.append(q)
            for a in fails:
                for b in fails:
                    if a + b in (5, 7, 11, 13, 17, 19, 23, 25, 29): assert (a + b) in fails        # mediant closure
    assert ctrl > 0
    # A11
    for l in (5, 8, 13, 16):
        k = F[l][0][0]; W = 1 << l; i3 = pow(3 ** k, -1, W); P = min(400, W - 1)      # P < 2^L: one start per word
        by_word = sum(1 for _, C in F[l] if 0 < (-C * i3) % W <= P)
        by_start = 0
        for n in range(1, P + 1):
            x = n; kk = 0; j = 0
            while True:
                kk += x & 1; x = T(x); j += 1
                if (1 << j) >= 3 ** kk: break
            by_start += (j == l)
        assert by_word == by_start, (l, by_word, by_start)
    print(f"PASS  verify_code_and_intervals: A9 complete code to L = {L}; A10 interval form on {pairs} (word, q) pairs "
          f"({ctrl} control trips); A11 inversion at L = 5, 8, 13, 16")

if __name__ == "__main__":
    main()
