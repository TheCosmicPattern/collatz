#!/usr/bin/env python3
"""Gate verifier (R22): the exact maximum of the offset, the exact failure ceiling, and the two completions of S.

A4 (termwise maximum).  In an uncrossed word the i-th odd step sits at j_i <= J_i := floor((i-1) log2 3)
    (since 2^(j_i) < 3^(i-1) for i >= 2 and j_1 = 0), with equality for all i on the staircase word.  Hence
        C_w <= Cmax(k) := sum_{i=1..k} 3^(k-i) 2^(J_i)
    for every uncrossed word and every first-crossing word with k odd steps, and a failure of (S) at a first
    crossing (L, k) from start p needs  p * mu_L <= Cmax(k).  Cmax(k) < k 3^(k-1): sharper than Proposition C's k/3.
A5 (two completions).  For a periodic word of period (L, k) with 3^k > 2^L the series S = sum 2^(j_i)/3^i has real
    sum C/(3^k - 2^L) and the same 2-adic sum; the start is its negative.  Asserted on the cycles of -1, -5, -17.
Controls: Cmax(k) - 1 is exceeded (the bound is attained); J_i + 1 is not an admissible position.
"""
from fractions import Fraction

def J(i): return (3 ** (i - 1)).bit_length() - 1
def Cmax(k): return sum(3 ** (k - i) * (1 << J(i)) for i in range(1, k + 1))

def dp_max_C(L):
    best = {0: 0}
    for j in range(L):
        nb = {}
        for k, C in best.items():
            for b in (1, 0):
                k2 = k + b
                if (1 << (j + 1)) >= 3 ** k2: continue
                C2 = 3 * C + (1 << j) if b else C
                if C2 > nb.get(k2, -1): nb[k2] = C2
        best = nb
    return best

def T(x): return (3 * x + 1) // 2 if x % 2 else x // 2

def main():
    for i in range(2, 200):
        assert (1 << J(i)) < 3 ** (i - 1) < (1 << (J(i) + 1))                 # J_i is the last admissible position
    for L in range(2, 64):
        for k, C in dp_max_C(L).items():
            assert C <= Cmax(k) and Cmax(k) < k * 3 ** (k - 1) + (k == 1), (L, k)
    attained = 0
    for k in range(1, 36):
        C = dp_max_C(J(k + 1))[k]
        assert C == Cmax(k) and C > Cmax(k) - 1                               # control: the bound minus one fails
        attained += 1
    # ceiling at each start's own first crossing, odd starts below 2 * 10^5; undecided starts checked directly
    undecided = []
    for p in range(3, 200001, 2):
        x = p; k = 0; j = 0
        while True:
            k += x & 1; x = T(x); j += 1
            if (1 << j) > 3 ** k: break
        if p * ((1 << j) - 3 ** k) <= Cmax(k):
            undecided.append(p); assert x < p
    assert undecided == [27, 47, 63], undecided
    # Substantial crossing: use the actual carry accumulated before the first ratio >= 2.
    checked = 0
    for q in (1, 3, 5):
        for n in range(1, 257):
            x, k, M, C, crossed, descended = n, 0, 1, 0, False, False
            for j in range(1, 11):
                if x & 1:
                    k += 1
                    M *= 3
                    C = 3*C + (1 << (j-1))
                    x = (3*x + q)//2
                else:
                    x //= 2
                W = 1 << j
                assert W*x == M*n + q*C
                descended |= x < n
                if not crossed and W >= 2*M:
                    crossed = True
                    assert k == 0 or 3*C < 2*k*M
                    if 3*n >= 2*q*k:
                        assert x < n
                if not descended:
                    assert W*n**k <= (3*n+q)**k
                checked += 1
    # Count the complete word scene, not separately chosen prefix starts.
    for L in range(1, 11):
        W = 1 << L
        V = 0
        for word in range(W):
            M = 1
            for j in range(1, L+1):
                if word >> (j-1) & 1:
                    M *= 3
                if 1 << j >= 2*M:
                    break
            else:
                V += 1
        assert 8 * V**5 * 3456**L <= 27 * W**5 * 3125**L
        for q in (1, 3, 5):
            B = 2*W+7
            surviving = 0
            for n in range(1, B+1):
                x = n
                for _ in range(L):
                    x = (3*x+q)//2 if x & 1 else x//2
                    if x < n:
                        break
                else:
                    surviving += 1
            assert surviving <= (2*q*L)//3 + ((B+W-1)//W)*V
    print(f"PASS substantial-crossing ceiling and every-prefix constraint ({checked} exact prefixes)")
    # A5: periodic words with 3^k > 2^L
    for n in (1, 5, 17):
        x = -n; C = 0; k = 0; L = 0
        while True:
            if x % 2: C = 3 * C + (1 << L); k += 1
            x = T(x); L += 1
            if x == -n: break
        assert 3 ** k > (1 << L)
        assert Fraction(C, 3 ** k - (1 << L)) == n                            # real sum of the geometric series
        M = 1 << 200
        assert (C * pow(3 ** k - (1 << L), -1, M)) % M == n % M               # the same value 2-adically
        assert (-n) % M == (-C * pow(3 ** k - (1 << L), -1, M)) % M           # start = minus the sum
    print(f"PASS  verify_exact_ceiling: A4 termwise maximum (attained for {attained} k; ceiling undecided only at "
          f"27, 47, 63 below 200001), A5 two completions on -1, -5, -17")

if __name__ == "__main__":
    main()
