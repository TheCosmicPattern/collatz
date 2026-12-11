#!/usr/bin/env python3
"""R26 -- room.  The undirected form of a word, and what each system's lattice can hold.  Exact integers.

A word w (length L, k odd steps, offset C, mass mu = 2^L - 3^k) has one undirected object, the rational
c_w = C/mu  (the fixed point of its affine map; start and arrival are its residues mod 2^L and mod 3^k).
In the system 3x+q the starts of w are the points of ONE lattice coset, in units z = x/q:
        z_m = c_w - 2^L m / (q mu),      m = q C 2^-L  (mod mu),      spacing 2^L / q.
 * a cycle is the coset point m = 0:  mu | q C.
 * a failure of (S) at a first crossing (mu > 0) is a coset point in the window 0 < z <= c_w:  0 <= m <= q C / 2^L.
ROOM = (window length)/(spacing), weighted by gcd(q, mu): the number of lattice points the window can hold.
   failures:  room(w, q) = (floor(B/g) + 1) g / mu,   B = floor(q C / 2^L),  g = gcd(q, mu)
   cycles:    room(w, q) = g / |mu|
Observed counts against room, summed over words, for q = 1, 5, 7, 11, 13 and both signs of mu.
"""
import sys
from math import gcd

def first_crossing_words(L):
    out = []
    def rec(j, k, C):
        if j == L:
            if (1 << L) > 3 ** k: out.append((k, C))
            return
        k2 = k + 1
        if j + 1 == L or (1 << (j + 1)) < 3 ** k2: rec(j + 1, k2, 3 * C + (1 << j))
        if j + 1 == L or (1 << (j + 1)) < 3 ** k: rec(j + 1, k, C)
    rec(0, 0, 0); return out

def failures(qs, Lmax):
    tot = {q: [0, 0.0] for q in qs}; byL = {q: {} for q in qs}
    for L in range(2, Lmax + 1):
        ws = first_crossing_words(L)
        if not ws: continue
        k = ws[0][0]; mu = (1 << L) - 3 ** k; inv = pow(1 << L, -1, mu) if mu > 1 else 0
        for q in qs:
            g = gcd(q, mu); obs = 0; exp = 0.0
            for (_, C) in ws:
                B = (q * C) >> L; res = (q * C * inv) % mu if mu > 1 else 0
                exp += (B // g + 1) * g / mu
                m = res
                while m <= B:
                    x0 = (q * C - (m << L)) // mu
                    assert (q * C - (m << L)) % mu == 0 and x0 >= 1
                    # direct check: x0 runs this word and does not descend at its first crossing
                    x = x0; kk = 0
                    for j in range(L): kk += x & 1; x = (3 * x + q) >> 1 if x & 1 else x >> 1
                    assert kk == k and x >= x0
                    if gcd(x0, q) == 1: obs += 1
                    m += mu
            tot[q][0] += obs; tot[q][1] += exp; byL[q][L] = (obs, exp)
    return tot, byL

def cycles(qs, Lmax):
    tot = {q: {1: [0, 0.0], -1: [0, 0.0]} for q in qs}
    for L in range(1, Lmax + 1):
        for w in range(1 << L):
            # primitive necklace representative: w is the least rotation and not a proper power
            rot = w; least = True; period = L
            for s in range(1, L):
                rot = ((rot >> 1) | ((rot & 1) << (L - 1)))
                if rot < w: least = False; break
                if rot == w: period = s; break
            if not least or period != L: continue
            k = bin(w).count("1"); C = 0; i = 0
            for j in range(L):
                if (w >> j) & 1: C = 3 * C + (1 << j)
            mu = (1 << L) - 3 ** k
            if mu == 0: continue
            sg = 1 if mu > 0 else -1
            for q in qs:
                g = gcd(q, abs(mu)); tot[q][sg][1] += g / abs(mu)
                if (q * C) % abs(mu) == 0:
                    x = q * C // mu
                    if x != 0 and gcd(abs(x), q) == 1: tot[q][sg][0] += 1
    return tot

if __name__ == "__main__":
    qs = (1, 5, 7, 11, 13)
    LF = int(sys.argv[1]) if len(sys.argv) > 1 else 21
    LC = int(sys.argv[2]) if len(sys.argv) > 2 else 17
    tot, byL = failures(qs, LF)
    cyc = cycles(qs, LC)
    print(f"failures of (S) at first crossings, L <= {LF} (primitive starts), and cycles of word length <= {LC}")
    print("   q    failures observed / room      positive cycles observed / room     negative cycles observed / room")
    for q in qs:
        print(f"  {q:2d}        {tot[q][0]:5d} / {tot[q][1]:8.3f}                {cyc[q][1][0]:3d} / {cyc[q][1][1]:6.3f}                        {cyc[q][-1][0]:3d} / {cyc[q][-1][1]:6.3f}")
    print("q = 1, room for a failure by length:", "  ".join(f"{L}:{byL[1][L][1]:.3f}" for L in sorted(byL[1]) if byL[1][L][1] >= 0.0005))
    print(f"q = 1, room at L = {LF}: {byL[1][LF][1] if LF in byL[1] else 0:.2e}")
