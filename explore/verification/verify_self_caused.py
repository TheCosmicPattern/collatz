#!/usr/bin/env python3
"""Gate verifier (A20..A51): self-caused orbit bounds, carriers, and two-face identities.
Exact integers and Fractions throughout (floats appear only in the four transcendental
information-rate / Wald-drift identities A31, A38, A41, A43).

Index of verification blocks (all executed sequentially by __main__):
  main()   A20-A22  Product form on both faces, distinctness offset bound E(n0,k), 5x+1 tail minima
  main2()  A23-A25  Finished/dissolved affine form, general-q bound E_q, minimal cycle breaches (3x+5)
  main3()  A26-A30  Fair-game height mean ((a+1)/4)^L, first-power balance, mod-48 low odds, bit-exchange
  main4()  A31-A34  KL rate D(theta|1/2)=D(theta|3/4), word matrix, law (K) typed-zero table, coalescence
  main5()  A35-A37  Unit scale gaps |2^j-3^k|=1, stopped fair game = 1, 1110<->1101 letter-exchange
  main6()  A38-A40  Wald drift identity at first crossing, cyclotomic gap factors, pre-crossing 1/5 mod 8
  main7()  A41-A42  All-base (b=2..12) KL rate identity, cycles/gaps of base-3 symmetric map vs 3x+1
  main8()  A43      Forward/backward curve F(s)=3^s/(2^(s+1)-1) and negative-face cycle product closure
  main9()  A44      Both shift/start signs, rounding direction, negative-exit gate empty uniquely at q=1
  main10() A45      2-to-1 surjection tower Z/2^m -> Z/2^(m-1), non-descent mod m, rank-free XOR chart
  main11() A46      Uncrossed-word tree, stay/move children, negative balance points, barycentric average
  main12() A47      Odd-letter offset C and complement Z (3^k-2^L=C-Z), cycle law (n+1)C=nZ
  main13() A48      Single remainder stream 2^L T^L(n) = n + sum 2^j(2x_j+q) (no powers of 3)
  main14() A49      Three carriers of one line (2^L, 3^k, |mu|), dictating tuples (k,Z)/(C,Z)/(L,k,C)
  main15() A50      Start-eliminated (S), det(2P-D_w), 2-adic Phi(n) law, T+T^neg=2x, mod-9 even runs
  main16() A51      Base-3/base-2 digit action, mod-6 even runs, d-step preimage count 4^d, 10->01 swap

Run: python3 -B -I explore/verification/verify_self_caused.py
"""
from fractions import Fraction as F

def T(x, a=3): return (a * x + 1) >> 1 if x & 1 else x >> 1

def main(NMAX=12001, HOR=3000):
    # A20
    for n0 in (27, 703, 10087, 35655, 270271):
        x = n0; j = k = C = 0; Po = F(1); Pe = F(1); bad = F(1)
        while x >= n0:
            if x & 1: Po *= F(3 * x + 1, 3 * x); C = 3 * C + (1 << j); k += 1
            else: Pe *= F(x + 2, x + 1); bad *= F(3 * x + 1, 3 * x)
            x = T(x); j += 1; rho = F(3 ** k, 1 << j)
            assert n0 + F(C, 3 ** k) == n0 * Po and x == rho * n0 * Po
            assert x + 1 == rho * (n0 + 1) * Pe and F(x + 1, x) * Po * n0 == (n0 + 1) * Pe
        assert x + 1 != rho * (n0 + 1) * bad                                              # control
    # A21
    pairs = 0; trips = 0
    for n0 in range(3, NMAX, 2):
        x = n0; j = k = 0; num = den = 1; n4 = d4 = 1; odd = []; hn, hd = 1, 1
        while True:
            if x & 1:
                k += 1
                if k == 1: num, den, n4, d4 = 3 * n0 + 1, 3 * n0, 3 * n0 + 1, 3 * n0
                else:
                    y = 3 * (n0 + 3 * (k - 1) - 2); num *= y + 1; den *= y
                    y4 = 3 * (n0 + 6 * (k - 1)); n4 *= y4 + 1; d4 *= y4
                    odd.append(x)
            x = T(x); j += 1
            assert (x << j) * den <= num * 3 ** k * n0                                    # (n0 + S_j)/n0 <= E
            assert num * 3 * n0 <= den * (3 * n0 + k)                                     # E <= 1 + k/(3 n0)
            trips += (x << j) * d4 > n4 * 3 ** k * n0                                     # control: spacing 6
            pairs += 1
            if 3 ** k * hd > hn * (1 << j): hn, hd = 3 ** k, 1 << j
            if x < n0: break
        odd.sort()
        assert all(o >= n0 + 3 * (t + 1) - 2 for t, o in enumerate(odd))
        if k >= 2: assert hn * n0 * num >= (n0 + 3 * (k - 1) - 2) * den * hd
    assert trips > 0
    # A22 (model)
    orb = [7]
    for _ in range(HOR): orb.append(T(orb[-1], 5))
    assert min(orb[1:]) > 7 and len(set(orb)) == len(orb)
    suf = orb[:]
    for i in range(HOR - 1, -1, -1): suf[i] = min(orb[i], suf[i + 1])
    mem = [orb[i] for i in range(HOR // 2) if orb[i] == suf[i]]
    assert len(mem) > 100 and all(a < b <= (5 * a + 1) // 2 and a & 1 for a, b in zip(mem, mem[1:]))
    print(f"PASS  verify_self_caused: A20 product form on both faces (5 stretches, every time); A21 offset bound by "
          f"distinctness at {pairs} (start, time) pairs to the first descent, odd starts below {NMAX}, {trips} control trips; "
          f"A22 model 5x+1 from 7, horizon {HOR}: {len(mem)} future minima, each next one in (n, (5n+1)/2]")



# ---- R44 additions (run by main2) ----
def main2():
    """A23 (finished, then dissolved).  Prefix j of a x + q from n0: W = 2^j, M = a^k, mu = W - M, c_j = qC_j/mu.
          x_j - c_j = (M/W)(n0 - c_j);  mu n0 - W Dl = qC = mu x_j - M Dl  (Dl = n0 - x_j);
          v_2(c_j - n0) = j + v_2(Dl);  c_j < 0 on an uncrossed prefix of a positive start;  rho rho_bar = (a/4)^j.
       A24 (general q).  Up to the first descent (n0 + qS_j)/n0 <= E_q = (1 + q/(3n0)) prod (1 + q/(3(n0 + 3t - 2)));
          a start that is not lower at its coefficient crossing has 2^j/3^k <= E_q.
       A25 (minimal failures).  On the cycles of 3x+5 through 19, 187, 347: every rotation fails on the full period
          and on no proper subword.   Control: the same count on 27's stretch is nonzero (starts 91, 121, 242)."""
    def v2(n):
        c = 0
        while n % 2 == 0: n //= 2; c += 1
        return c
    def Tq(x, a, q): return (a * x + q) >> 1 if x & 1 else x >> 1
    n = 0
    for n0, a, q, steps in ((27, 3, 1, 59), (1723519, 3, 1, 230), (-5, 3, 1, 9), (-17, 3, 1, 33), (7, 5, 1, 200), (187, 3, 5, 60)):
        x = n0; k = C = 0
        for j in range(1, steps + 1):
            if x & 1: C = a * C + (1 << (j - 1)); k += 1
            x = Tq(x, a, q); W = 1 << j; M = a ** k; mu = W - M; Dl = n0 - x; c = F(q * C, mu)
            assert mu * n0 - W * Dl == q * C == mu * x - M * Dl and x - c == F(M, W) * (n0 - c)
            if Dl: assert v2((c - n0).numerator) - v2((c - n0).denominator) == j + v2(Dl)
            else: assert c == n0
            if mu < 0 and n0 > 0: assert c < 0
            assert F(M, W) * F(a ** (j - k), W) == F(a, 4) ** j
            n += 1
    fails = 0
    for q in (5, 7):
        for n0 in range(1, 1501, 2):
            if n0 % q == 0: continue
            x = n0; j = k = 0; E = F(1)
            while j < 300:
                if x & 1:
                    k += 1; y = 3 * n0 if k == 1 else 3 * (n0 + 3 * (k - 1) - 2); E *= F(y + q, y)
                x = Tq(x, 3, q); j += 1
                if x < n0: break
                assert F(x << j, 3 ** k * n0) <= E
                if (1 << j) > 3 ** k: assert F(1 << j, 3 ** k) <= E; fails += 1; break
    assert fails > 10
    def breaches(xs, a, P=None):
        ks = [0]
        for x in xs[:-1]: ks.append(ks[-1] + (x & 1))
        proper = full = 0; rng = range(P) if P else range(len(xs) - 1)
        for i in rng:
            for j in range(i + 1, (i + P + 1) if P else len(xs)):
                if (1 << (j - i)) > a ** (ks[j] - ks[i]) and xs[j] >= xs[i]:
                    if P and j - i == P: full += 1
                    else: proper += 1
        return proper, full
    for n0 in (19, 187, 347):
        cyc = [n0]
        while True:
            cyc.append(Tq(cyc[-1], 3, 5))
            if cyc[-1] == n0: break
        P = len(cyc) - 1; assert breaches(cyc[:-1] * 3, 3, P) == (0, P)
    xs = [27]
    while xs[-1] >= 27: xs.append(Tq(xs[-1], 3, 1))
    assert breaches(xs, 3)[0] == 3
    print(f"PASS  verify_self_caused (R44): A23 finished/dissolved forms and two-place statement at {n} times on six orbits; "
          f"A24 offset bound E_q on 3x+5, 3x+7 with {fails} failures of (S) all inside 2^j/3^k <= E_q; "
          f"A25 the cycles of 3x+5 through 19, 187, 347 fail in every rotation and on no proper subword")



# ---- R45 additions ----
def main3():
    """A26 (the height as a fair game exactly at a = 3).  Over all 2^L parity words the mean of a^k/2^L is ((a+1)/4)^L:
          1 for a = 3; so the fraction of words whose height ever reaches H is at most 1/H (L = 16, H = 2, 4, 16).
          Control: a = 5 exceeds 1/H.
       A27 (first-power balance at every time).  sum(even values) - (a-2) sum(odd values) = k + 2(n0 - x_j).
       A28 (residue-dependent offset q(x) = 5 if x mod 16 in {1,3} else 1).  x_j 2^j/3^k = n0 prod(1 + q(x_i)/(3x_i));
          tail minima inside the horizon each lie in (m, (3m+5)/2].
       A29 (Track G D-G69a, L = 4).  An odd value x in (n0, (4n0-2)/3] of the orbit of n0 with four further values
          >= n0 lies in {7, 11, 23, 31, 43, 47} mod 48.  Control: with only three further values the class 19 occurs.
       A30 (two different complements).  For an odd start with r trailing ones, the least start of the bit-exchanged
          word agrees with W - 1 - start on at least r + 1 low bits, and on exactly r + 1 when r is odd (L = 10)."""
    from math import comb
    def Tq(x, a=3, q=1): return (a * x + q) >> 1 if x & 1 else x >> 1
    L = 16
    for a in (3, 5):
        assert sum(F(a ** k, 1 << L) * comb(L, k) for k in range(L + 1)) / (1 << L) == F(a + 1, 4) ** L
        for H in (2, 4, 16):
            st = {0: [1, 0]}
            for j in range(1, L + 1):
                nx = {}
                for k, (c0, c1) in st.items():
                    for b in (0, 1):
                        k2 = k + b; e = nx.setdefault(k2, [0, 0])
                        if a ** k2 >= H * (1 << j): e[1] += c0 + c1
                        else: e[0] += c0; e[1] += c1
                st = nx
            reached = F(sum(v[1] for v in st.values()), 1 << L)
            assert (reached <= F(1, H)) == (a == 3)
    for n0, a, steps in ((27, 3, 59), (7, 5, 300), (-17, 3, 33)):
        x = n0; se = so = k = 0
        for j in range(steps):
            if x & 1: so += x; k += 1
            else: se += x
            x = Tq(x, a); assert se - (a - 2) * so == k + 2 * (n0 - x)
    q55 = lambda x: 5 if x % 16 in (1, 3) else 1
    x = 15; P = F(1); k = 0; orb = [15]
    for j in range(1, 601):
        if x & 1: P *= F(3 * x + q55(x), 3 * x); k += 1
        x = (3 * x + q55(x)) >> 1 if x & 1 else x >> 1; orb.append(x)
        if j <= 150: assert F(x << j, 3 ** k) == 15 * P
    suf = orb[:]
    for i in range(len(orb) - 2, -1, -1): suf[i] = min(orb[i], suf[i + 1])
    mem = [orb[i] for i in range(300) if orb[i] == suf[i]]
    assert len(mem) > 50 and all(a_ < b_ <= (3 * a_ + 5) // 2 for a_, b_ in zip(mem, mem[1:]))
    ok = {7, 11, 23, 31, 43, 47}; cnt = 0; ctl = 0
    for n0 in range(3, 8002, 2):
        xs = [n0]
        while xs[-1] >= n0: xs.append(Tq(xs[-1]))
        for i, y in enumerate(xs[1:-1], 1):
            if y & 1 and 3 * y <= 4 * n0 - 2:
                if len(xs) - 1 - i >= 5: assert y % 48 in ok; cnt += 1
                elif len(xs) - 1 - i == 4: ctl += y % 48 not in ok
    assert ctl > 0
    LL = 10
    for u in range(1, 1 << LL, 2):
        x = u; bits = []
        for _ in range(LL): bits.append(x & 1); x = Tq(x)
        k = LL - sum(bits); C = 0
        for j, b in enumerate(bits):
            if not b: C = 3 * C + (1 << j)
        ub = (-C * pow(3 ** k, -1, 1 << LL)) % (1 << LL); s = (u + ub + 1) % (1 << LL)
        t = LL if s == 0 else (s & -s).bit_length() - 1
        r = 0
        while (u >> r) & 1 and r < LL: r += 1
        assert t >= min(r + 1, LL) and (r % 2 == 0 or t == min(r + 1, LL))
    print(f"PASS  verify_self_caused (R45): A26 mean height ((a+1)/4)^L and the 1/H bound at a = 3 only; A27 first-power balance; "
          f"A28 residue-dependent product form with {len(mem)} tail minima; A29 {cnt} low odd values all in 6 classes mod 48 ({ctl} control trips); "
          f"A30 bit-exchanged word against NOT(start): r + 1 low bits")



# ---- R46 additions ----
def main4():
    """A31 (one numeral from both sides).  With theta = log_3 2:  1 - H(theta) = D(theta|1/2) = D(theta|3/4)
          = -log2 min_s ((3/2)^s + (1/2)^s)/2  (to 1e-12);  the share of the total height 2^j held by one word is
          3^k/4^j = (3/4)^k (1/4)^(j-k) exactly.
       A32 (the word's matrix [[a^k, qC],[0, 2^j]]).  trace^2 - 4 det = (2^j - a^k)^2; the n-th power keeps the
          balance point.  The reflection x -> -1 - x carries 3x+1 to (even y -> 3y/2, odd y -> (y-1)/2), whose
          cycles on 0 <= y < 2000 have least members 0, 4, 16.
       A33 (law (K) as a table with typed zeros).  Odd |n| <= 4001, both signs, every prefix to the first crossing
          or return: the cells (uncrossed, lower) and (crossed, higher) are empty; the equal cells hold exactly
          n = 1 (crossed) and n = -1, -5, -17 (uncrossed).
       A34 (coalescence, Track G D-G70d).  T^4(16m+3) = T(6m+1), T^4(16m+5) = 3m+1, T^4(16m+1) = 9m+1."""
    from math import log, log2
    def Tq(x, a=3, q=1): return (a * x + q) >> 1 if x & 1 else x >> 1
    th = log(2) / log(3); H = -th * log2(th) - (1 - th) * log2(1 - th)
    D = lambda r: th * log2(th / r) + (1 - th) * log2((1 - th) / (1 - r))
    s = log(log(2) / log(1.5)) / log(3); m = -log2((1.5 ** s + 0.5 ** s) / 2)
    assert max(abs(1 - H - D(0.5)), abs(D(0.5) - D(0.75)), abs(m - D(0.5))) < 1e-12 and abs(D(0.5) - 0.0500444728) < 1e-9
    x = 27; k = 0
    for j in range(1, 59):
        k += x & 1; x = Tq(x); assert F(3 ** k, 4 ** j) == F(3, 4) ** k * F(1, 4) ** (j - k)
    for a, q, n0, L in ((3, 1, 27, 59), (5, 1, 7, 40), (3, 5, 187, 27)):
        x = n0; k = C = 0
        for j in range(1, L + 1):
            if x & 1: C = a * C + (1 << (j - 1)); k += 1
            x = Tq(x, a, q); W = 1 << j; M = a ** k
            assert (W + M) ** 2 - 4 * W * M == (W - M) ** 2
            assert F(q * C * (W ** 3 - M ** 3) // (W - M), W ** 3 - M ** 3) == F(q * C, W - M)
    Tn = lambda y: 3 * y // 2 if y % 2 == 0 else (y - 1) // 2
    for x in range(-500, 501): assert Tn(-1 - x) == -1 - Tq(x)
    cm = set()
    for y0 in range(2000):
        y = y0; orb = [y0]
        for _ in range(300):
            y = Tn(y)
            if y == y0: cm.add(min(orb)); break
            if y > 10 ** 10: break
            orb.append(y)
    assert cm == {0, 4, 16}
    eq = []
    for sgn in (1, -1):
        for mm in range(1, 4002, 2):
            n = sgn * mm; x = n; j = k = 0
            while True:
                k += x & 1; x = Tq(x); j += 1
                crossed = (1 << j) > 3 ** k
                assert not (crossed and abs(x) > mm) and not (not crossed and abs(x) < mm)
                if abs(x) == mm: eq.append((n, crossed)); break
                if crossed: break
    assert sorted(eq) == [(-17, False), (-5, False), (-1, False), (1, True)]
    for mm in range(2000):
        y = 16 * mm + 3
        for _ in range(4): y = Tq(y)
        assert y == Tq(6 * mm + 1)
        y = 16 * mm + 5
        for _ in range(4): y = Tq(y)
        assert y == 3 * mm + 1
        y = 16 * mm + 1
        for _ in range(4): y = Tq(y)
        assert y == 9 * mm + 1
    print("PASS  verify_self_caused (R46): A31 one rate from both measures and the share 3^k/4^j; A32 word matrix (discriminant = gap^2, "
          "powers keep the balance point) and the reflected map with cycles at 0, 4, 16; A33 the table of law (K) with its four typed zeros; "
          "A34 coalescence identities")



# ---- R47 additions ----
def main5():
    """A35 (unit scale gap).  The pairs (j, k), j <= 12, with |2^j - 3^k| = 1 are (1,1), (2,1), (3,2); the balance
          points of their words are -1; 1, 2; -5, -7, -10.  The cycle through -17 has gap -139 and offset 17*139.
       A36 (the fair game stopped at the first crossing).  For every L <= 30:
          sum over first crossings of length <= L of 3^k/4^len  +  sum over uncrossed words of length L of 3^k/4^L = 1.
       A37 (two letters exchanged).  Exchanging the 3rd and 4th letters maps first-crossing words beginning 1110
          onto those beginning 1101, so starts 7 and 11 mod 16 occur equally often at every length (L <= 16)."""
    from itertools import product
    def Tq(x): return (3 * x + 1) >> 1 if x & 1 else x >> 1
    units = {}
    for j in range(1, 13):
        for k in range(1, j + 1):
            mu = (1 << j) - 3 ** k
            if abs(mu) == 1:
                pts = set()
                for bits in product((0, 1), repeat=j):
                    if sum(bits) == k:
                        C = 0
                        for p, b in enumerate(bits):
                            if b: C = 3 * C + (1 << p)
                        pts.add(C // mu)
                units[(j, k)] = pts
    assert units == {(1, 1): {-1}, (2, 1): {1, 2}, (3, 2): {-5, -7, -10}}
    x = -17; bits = []
    while True:
        bits.append(x & 1); x = Tq(x)
        if x == -17: break
    C = 0
    for p, b in enumerate(bits):
        if b: C = 3 * C + (1 << p)
    assert (1 << len(bits)) - 3 ** sum(bits) == -139 and C == 17 * 139
    unc = {0: 1}; stopped = F(0)
    for L in range(1, 31):
        nxt = {}
        for k, c in unc.items():
            for b in (1, 0):
                k2 = k + b
                if (1 << L) < 3 ** k2: nxt[k2] = nxt.get(k2, 0) + c
                else: stopped += F(c * 3 ** k2, 4 ** L)
        unc = nxt
        assert stopped + sum(F(c * 3 ** k, 4 ** L) for k, c in unc.items()) == 1
    def fc(L):
        out = []
        def rec(j, k, w):
            if j == L:
                if (1 << L) > 3 ** k: out.append(w)
                return
            for b in (1, 0):
                k2 = k + b
                if j + 1 == L or (1 << (j + 1)) < 3 ** k2: rec(j + 1, k2, w + (b,))
        rec(0, 0, ()); return out
    for L in range(5, 17):
        ws = set(fc(L)); a = {w for w in ws if w[:4] == (1, 1, 1, 0)}; b = {w for w in ws if w[:4] == (1, 1, 0, 1)}
        assert {w[:2] + (w[3], w[2]) + w[4:] for w in a} == b
    print("PASS  verify_self_caused (R47): A35 unit-gap words are the cycles 1, -1, -5 (and -17 is the gap -139 word); "
          "A36 fair game stopped at the first crossing sums to 1 at every L <= 30; A37 starts 7 and 11 mod 16 by exchange of two letters")



# ---- R48 additions ----
def main6():
    """A38 (drift identity at the first crossing).  Over the first-crossing code (lengths <= 300, Haar mass within
          1e-8 of 1): mean of log2(3^k/2^len) = ((log2 3 - 2)/2) * mean length, to 1e-6.
       A39 (the gap of a repeated word).  W^n - M^n = product of the cells Phi_d(W, M), d | n, for n = 2, 3, 4, 6.
       A40 (the odd value before a first crossing).  It is 1 or 5 mod 8, never 3 or 7 (starts mod 2^14)."""
    from math import log2
    th = log2(3); unc = {0: 1}; Et = 0.0; El = 0.0; mass = 0.0
    for L in range(1, 301):
        nxt = {}
        for k, c in unc.items():
            for b in (1, 0):
                k2 = k + b
                if (1 << L) < 3 ** k2: nxt[k2] = nxt.get(k2, 0) + c
                else:
                    w = c / (1 << L); Et += w * L; mass += w; El += w * (k2 * th - L)
        unc = nxt
    # stopped form (exact identity for the walk stopped at min(first crossing, 300)): add the uncrossed words
    for k, c in unc.items():
        w = c / (1 << 300); Et += w * 300; mass += w; El += w * (k * th - 300)
    assert abs(mass - 1) < 1e-12 and abs(El - (th - 2) / 2 * Et) < 1e-9
    for L, k in ((5, 3), (8, 5), (27, 17)):
        W = 1 << L; M = 3 ** k
        assert W ** 6 - M ** 6 == (W - M) * (W + M) * (W * W + W * M + M * M) * (W * W - W * M + M * M)
        assert W ** 4 - M ** 4 == (W - M) * (W + M) * (W * W + M * M)
    def Tq(x): return (3 * x + 1) >> 1 if x & 1 else x >> 1
    seen = set()
    for u in range(3, 1 << 14, 2):
        x = u; j = k = 0; last = None
        while j < 11:
            if x & 1: last = x
            k += x & 1; x = Tq(x); j += 1
            if (1 << j) > 3 ** k: seen.add(last % 8); break
    assert seen == {1, 5}
    print(f"PASS  verify_self_caused (R48): A38 mean log-height at the first crossing = drift * mean length ({El:.6f}, mean length {Et:.6f}); "
          "A39 gap of a repeated word factors into the cells; A40 the odd value before a first crossing is 1 or 5 mod 8")



# ---- R52 additions ----
def main7():
    """A41 (one rate from both measures, every base; with Track G D-G71b).  For base b and multiplier b + 1, with
          theta_b = log b / log(b+1):  D(theta_b | (b-1)/b) = D(theta_b | (b^2-1)/b^2)  to 1e-12, b = 2..12.
       A42 (cycles and gaps).  On |x| <= 1500: the base-3 symmetric map (4x -+ 1)/3 has only the cycles 0, 1, -1, all
          of unit gap; 3x+1 has least members -17, -5, -1, 0, 1 with gaps -139, -1, -1, 1, 1."""
    from math import log, log2
    for b in range(2, 13):
        th = log(b) / log(b + 1); p0 = (b - 1) / b; p1 = p0 * (b + 1) / b
        D = lambda r: th * log2(th / r) + (1 - th) * log2((1 - th) / (1 - r))
        assert abs(D(p0) - D(p1)) < 1e-12
    def T3s(x):
        r = x % 3
        return x // 3 if r == 0 else (4 * x - 1) // 3 if r == 1 else (4 * x + 1) // 3
    def T2(x): return (3 * x + 1) >> 1 if x & 1 else x >> 1
    def cycles(f, b):
        out = {}
        for x0 in range(-1500, 1501):
            x = x0; path = []
            for _ in range(500):
                path.append(x); x = f(x)
                if abs(x) > 10 ** 25: break
                if x in path:
                    cyc = path[path.index(x):]; m = min(cyc, key=abs)
                    out[m] = b ** len(cyc) - (b + 1) ** sum(1 for y in cyc if y % b); break
        return out
    assert cycles(T3s, 3) == {0: 2, 1: -1, -1: -1}
    assert cycles(T2, 2) == {-17: -139, -5: -1, -1: -1, 0: 1, 1: 1}
    print("PASS  verify_self_caused (R52): A41 the rate identity for bases 2..12; A42 cycles and gaps of the base-3 symmetric map and of 3x+1")



# ---- R57 addition ----
def main8():
    """A43 (forward and backward curves are one).  Per odd step, F(s) = sum_{c>=1} 2^-c (3/2^c)^s = 3^s/(2^(s+1) - 1)
          has F(0) = F(1) = 1, and Track G's backward-tree curve Phi(alpha) = 3^(alpha-1)/(2^alpha - 1) is F(alpha - 1).
          The least value of F gives -log2 = 0.079319 bits per odd step = (1 - H(theta)) * log2(3) (to 1e-9).
          On the negative face x_j 2^j/3^k = n0 * prod_odd (1 - 1/(3|x_i|)); over one period of the cycles through
          -5 and -17 the product is 2^3/3^2 and 2^11/3^7.   Control: the product over a non-period is not 2^j/3^k."""
    from math import log, log2
    Fo = lambda s: 3 ** s / (2 ** (s + 1) - 1)
    assert Fo(0) == 1 and abs(Fo(1) - 1) < 1e-15
    assert all(abs(Fo(a - 1) - 3 ** (a - 1) / (2 ** a - 1)) < 1e-13 for a in (0.3, 1.0, 1.438, 2.0, 4.1))
    lo, hi = 0.0, 1.0
    for _ in range(300):
        m1 = lo + (hi - lo) / 3; m2 = hi - (hi - lo) / 3
        if Fo(m1) < Fo(m2): hi = m2
        else: lo = m1
    th = log(2) / log(3); H = -th * log2(th) - (1 - th) * log2(1 - th)
    assert abs(-log2(Fo((lo + hi) / 2)) - (1 - H) * log2(3)) < 1e-9
    def Tq(x): return (3 * x + 1) >> 1 if x & 1 else x >> 1
    for n0, per in ((-5, 3), (-17, 11)):
        x = n0; P = F(1); k = 0
        for j in range(1, per + 1):
            if x & 1: P *= F(3 * x + 1, 3 * x); k += 1
            x = Tq(x)
            assert F(x << j, 3 ** k) == n0 * P
            if j < per: assert P != F(1 << j, 3 ** k)
        assert x == n0 and P == F(1 << per, 3 ** k)
    print("PASS  verify_self_caused (R57): A43 the per-odd-step curve F(s) with F(0) = F(1) = 1, the backward-tree curve as F(alpha - 1), "
          "one rate 0.079319 bits per odd step; negative-face product form closing over one period")



# ---- R59 addition ----
def main9():
    """A44 (both shift signs and both start signs on one footing; with Track G D-G74, D-G75).
          T_q(qx) = q T_1(x) for every integer x and q in {5, 7, -1, -5};  on odd x, (3x+1)/2 = ceil(3x/2) and
          (3x-1)/2 = floor(3x/2);  a negative value can step to a non-negative one only from an odd x with
          -q/3 <= x < 0, a set that is empty exactly for q = 1 among q = 1, 5, 7, 11;  the integer balance points
          of all words of length <= 10 are -10, -7, -5, -1, 0, 1, 2.   Control: T_5(3x) != 3 T_1(x) somewhere."""
    from itertools import product
    def Tq(x, q=1): return (3 * x + q) >> 1 if x & 1 else x >> 1
    for q in (5, 7, -1, -5):
        assert all(Tq(q * x, q) == q * Tq(x) for x in range(-200, 201))
    assert any(Tq(3 * x, 5) != 3 * Tq(x) for x in range(1, 50))
    assert all(Tq(x, 1) == -((-3 * x) // 2) and Tq(x, -1) == (3 * x) // 2 for x in range(-499, 500, 2))
    gates = {q: [x for x in range(-q, 0) if x & 1 and 3 * x + q >= 0] for q in (1, 5, 7, 11)}
    assert gates == {1: [], 5: [-1], 7: [-1], 11: [-3, -1]}
    ints = set()
    for L in range(1, 11):
        for w in product((0, 1), repeat=L):
            mu = (1 << L) - 3 ** sum(w); C = 0
            for j, b in enumerate(w):
                if b: C = 3 * C + (1 << j)
            if C % mu == 0: ints.add(C // mu)
    assert ints == {-10, -7, -5, -1, 0, 1, 2}
    print("PASS  verify_self_caused (R59): A44 3x+q carries 3x+1 on multiples of q; shift sign = rounding direction; "
          "the exit from the negatives is empty exactly at q = 1; integer balance points of words to length 10")



# ---- R67 addition ----
def main10():
    """A45 (the step as a surjection; operator: "epimorphism solves"; sources [UT2], [UT6], [UT7] of the operator's
          UNBOUNDED_NONSYMMETRIC_TESSELLATION.md).
          (i) One step is well defined Z/2^m -> Z/2^(m-1), onto and exactly two-to-one (m <= 10); j steps
              Z/2^m ->> Z/2^(m-j) is onto and every fibre holds each word of length j exactly once (m = 10, j = 4):
              Z/2^m = (words of length j) x Z/2^(m-j).
          (ii) The step descends to a self-map of Z/m for no m in 2..40 ([UT2]: the kernel pair is not a congruence).
          (iii) The rank-free chart H is additive for XOR, blind to NOT, and H(x + y) = H(x) + H(y) + H(carry) on
              integers of both signs; the step is one addition T(x) = q + r(x+1), x = 2q + r.
          Control: three steps do not descend from Z/2^m to Z/2^(m-2)."""
    def Tq(x): return (3 * x + 1) >> 1 if x & 1 else x >> 1
    def Hc(x):
        w = x if x >= 0 else ~x; h = 0; pos = 1
        while w:
            if w & 1: h ^= pos
            w >>= 1; pos += 1
        return h
    for m in range(1, 11):
        img = {}
        for x in range(1 << m):
            assert Tq(x) % (1 << (m - 1)) == Tq(x + (1 << m)) % (1 << (m - 1)) == Tq(x - 3 * (1 << m)) % (1 << (m - 1))
            img[Tq(x) % (1 << (m - 1))] = img.get(Tq(x) % (1 << (m - 1)), 0) + 1
        assert len(img) == 1 << (m - 1) and set(img.values()) == {2}
    m, j = 10, 4; fib = {}
    for x in range(1 << m):
        y = x; w = []
        for _ in range(j): w.append(y & 1); y = Tq(y)
        fib.setdefault(y % (1 << (m - j)), set()).add(tuple(w))
    assert len(fib) == 1 << (m - j) and all(len(v) == 1 << j for v in fib.values())
    def T3(x): return Tq(Tq(Tq(x)))
    assert any(T3(x) % (1 << 6) != T3(x + (1 << 8)) % (1 << 6) for x in range(256))                 # control
    assert not [mm for mm in range(2, 41) if all(Tq(x) % mm == Tq(x + mm) % mm for x in range(4 * mm))]
    for x in range(-200, 201, 3):
        assert Hc(~x) == Hc(x)
        q, r = divmod(x, 2); assert Tq(x) == q + r * (x + 1)
        for y in range(-200, 201, 7):
            assert Hc(x ^ y) == Hc(x) ^ Hc(y) and Hc(x + y) == Hc(x) ^ Hc(y) ^ Hc((x + y) ^ x ^ y)
    print("PASS  verify_self_caused (R67): A45 the step as a two-to-one surjection down the tower of powers of 2, every fibre of j steps "
          "holding each word once; no descent to any Z/m (m <= 40); rank-free chart laws on integers of both signs")



def main11():
    """A46 (the least start, stated jointly; operator: "your SOP forbids 'by itself'"; operator_leads_9.py).
    (i) tree of uncrossed words: the two children of a word have starts u and u+2^L and complementary letters; a word
    on the floor keeps exactly one child, the odd letter, and it is the stay child iff the arrival is odd; no word
    loses both.  (ii) n and n-2^b share b letters, differ at letter b, arrivals differ by 3^k.  (iii) every uncrossed
    word has balance point C/mu < 0, congruent to its least start mod 2^L, and -C is a cycle point of 3x+|mu| running
    the word; the balance point is an integer only at -1, -5, -17 (L <= 12).  (iv) |mu_j| n + C_j = 2^j (T^j n - n).
    (v) on the uncrossed side G's barycentric law is an average.  (vi) sign: u < 2^L iff v < 3^k, on all words."""
    from fractions import Fraction
    def Tq(x): return (3 * x + 1) // 2 if x & 1 else x // 2
    def dat(w):
        M, C = 1, 0
        for j, r in enumerate(w):
            if r: C = 3 * C + (1 << j); M *= 3
        return M, C
    level = [(0, 0, 1, ())]; ints = set()
    for j in range(13):
        nxt = []
        for (u, v, M, w) in level:
            kids = []
            for mv in (0, 1):
                uu, vv = u + mv * (1 << j), v + mv * M
                r = vv & 1; MM = 3 * M if r else M
                if MM > (1 << (j + 1)): kids.append((uu, Tq(vv), MM, w + (r,), mv))
            assert ((v ^ (v + M)) & 1) == 1 and len(kids) >= 1
            if len(kids) == 1: assert kids[0][3][-1] == 1 and (kids[0][4] == 0) == (v & 1 == 1)
            nxt.extend(k[:4] for k in kids)
        level = nxt; L = j + 1
        for (u, v, M, w) in level:
            W = 1 << L; M2, C = dat(w); mu = W - M
            assert M2 == M and mu < 0 and ((-mu) * u + C) % W == 0 and v * W == M * u + C and 0 <= v < M
            x = -C
            for r in w:
                assert (x & 1) == r; x = (3 * x - mu) // 2 if x & 1 else x // 2
            assert x == -C
            if C % (-mu) == 0: ints.add(C // mu)
            if L <= 9:
                for i in range(1, L):
                    Ma, Ca = dat(w[:i]); Mb, Cb = dat(w[i:]); mua, mub = (1 << i) - Ma, (1 << (L - i)) - Mb
                    if mub < 0:
                        la, lb = Fraction(Mb * mua, mu), Fraction((1 << i) * mub, mu)
                        ca, cb, cab = Fraction(Ca, mua), Fraction(Cb, mub), Fraction(C, mu)
                        assert la + lb == 1 and 0 < la < 1 and cab == la * ca + lb * cb and min(ca, cb) <= cab <= max(ca, cb)
    assert ints == {-1, -5, -17}
    for n in range(1, 512):
        b = n.bit_length(); x, y, M = n, n - (1 << b), 1
        for _ in range(b):
            assert (x & 1) == (y & 1); M *= 3 if x & 1 else 1; x, y = Tq(x), Tq(y)
        assert x - y == M and (x & 1) != (y & 1)
    for n in range(3, 400, 2):
        x, w = n, []
        for j in range(1, 40):
            w.append(x & 1); x = Tq(x); M, C = dat(w)
            if M <= (1 << j): break
            assert (M - (1 << j)) * n + C == (x - n) << j
    for L in range(1, 11):                                   # sign, on all words
        for u in range(1 << L):
            x, M = u, 1
            for _ in range(L): M *= 3 if x & 1 else 1; x = Tq(x)
            assert 0 <= x < M
    print("PASS  verify_self_caused (R68): A46 the least start stated jointly - stay/move children with complementary letters, "
          "floor words keep the odd child; n and n-2^b; uncrossed balance points negative and integral only at -1, -5, -17 (L <= 13); "
          "shadow identity; barycentric average on the uncrossed side; sign law on all words (L <= 10)")



def main12():
    """A47 (C and its complement Z; first worded "two sources sent separately", withdrawn in R70 - see A48; operator: "accounting for the needless embedded topography by
    transmitting its sources separately ... through the NOTS"; operator_leads_10.py).  C = sum over odd letters at d of
    3^(odd letters after d) 2^d, Z = the same sum over even letters.  (i) 3^k - 2^L = C - Z (Z = C + mu, A6), so the
    height is the difference of the sources; height > 1 iff C > Z at every prefix.  (ii) 2^L (T^L(n) - n) = (n+q)C - nZ
    for 3x+q, both signs.  (iii) low parts complementary in the carrier 2^L.  (iv) sum of C = sum of Z = L 4^(L-1) over
    all words.  (v) c = C/(Z-C): <= -1 when C > Z, -1 only at 1^L; > 0 when Z > C > 0.  (vi) at a cycle point
    (n+1)C = nZ exactly.  (vii) (S) in source form on odd n < 20001."""
    from itertools import product
    def Tq(x, q=1): return (3 * x + q) // 2 if x & 1 else x // 2
    def cz(w):
        C = Z = 0; M = 1
        for j, r in enumerate(w):
            if r: C, Z, M = 3 * C + (1 << j), 3 * Z, 3 * M
            else: Z += 1 << j
        return C, Z, M
    for L in range(1, 11):
        sC = sZ = 0
        for w in product((0, 1), repeat=L):
            C, Z, M = cz(w); W = 1 << L; sC += C; sZ += Z
            assert C == sum(3 ** sum(w[d + 1:]) << d for d in range(L) if w[d])
            assert Z == sum(3 ** sum(w[e + 1:]) << e for e in range(L) if not w[e])
            assert M - W == C - Z
            for j in range(1, L + 1):
                Cj, Zj, Mj = cz(w[:j]); assert (Mj > (1 << j)) == (Cj > Zj)
            if C > Z: assert Z >= 0 and ((C == C - Z) == (Z == 0))   # c = -C/(C-Z) <= -1, equal to -1 iff Z = 0
            elif Z > C > 0: assert C * (Z - C) > 0
        assert sC == sZ == L * 4 ** (L - 1)
    for q in (1, -1, 5, 7):
        for n in range(-130, 130):
            x = n; w = []
            for L in range(1, 13):
                w.append(x & 1); x = Tq(x, q); C, Z, M = cz(w); W = 1 << L
                assert (x - n) << L == (n + q) * C - n * Z
                if q == 1: assert (M * n + C) % W == 0 and (M * (n + 1) + Z) % W == 0
                if x == n and q == 1: assert (n + 1) * C == n * Z
    for n in range(3, 20001, 2):
        x, C, Z, j = n, 0, 0, 0
        while True:
            if x & 1: C, Z = 3 * C + (1 << j), 3 * Z
            else: Z += 1 << j
            x = Tq(x); j += 1
            if Z > C: break
        assert n * Z > (n + 1) * C and x < n
    print("PASS  verify_self_caused (R69): A47 the offset of the odd letters C and its complement Z in one carrier - 3^k - 2^L = C - Z; "
          "2^L (T^L(n) - n) = (n+q)C - nZ on both signs and q in (1,-1,5,7); low parts complementary; sum C = sum Z = L 4^(L-1); "
          "cycle points (n+1)C = nZ; (S) as Z/C > 1 + 1/n at the first length with Z > C (odd n < 20001)")



def main13():
    """A48 (one remainder stream pushed through as it goes; operator: "the signal is pushed through and comes from the
    remainders as it goes along; nothing is processed separately anywhere"; operator_leads_11.py).
    (i) T(x) = q + r(x+1) and the next remainder is the remainder of the quotient.  (ii) 2^L T^L(n) = n + sum over odd
    steps j < L of 2^j (2 x_j + q), for 3x+q, both signs - no power of 3.  (iii) the pushed sum is -n below every cut and
    equals (3^k - 1) n + C.  (iv) C + Z = P with P <- 3^r P + 2^L: Z is the complement of C in one carrier; C takes fewer
    values than there are words, and so does Z (L = 12; what the readings dictate together is A49).  (v) above the start's bit length the pushed sum below the cut is 2^j - n and
    the value is (pushed >> j) + 1.  (vi) over one period of a cycle the pushed sum is (2^L - 1) n, the start being carried above the cut again (A49)."""
    from itertools import product
    def Tq(x, q=1): return (3 * x + q) // 2 if x & 1 else x // 2
    for x in range(-600, 600):
        q, r = divmod(x, 2); y = Tq(x); q2, r2 = divmod(y, 2)
        assert y == q + r * (x + 1) and r2 == q % 2 and q2 == (3 ** r * q - r2) // 2 + r
    for q in (1, -1, 5, 7):
        for n in range(-150, 150):
            x, S, C, M = n, 0, 0, 1
            for j in range(20):
                if x & 1: S += (2 * x + q) << j; C = 3 * C + (1 << j); M *= 3
                x = Tq(x, q)
                assert (x << (j + 1)) == n + S and S == (M - 1) * n + q * C
    for n in range(1, 600):
        x, S, b = n, 0, n.bit_length()
        for j in range(30):
            assert (x & 1) == ((n + S) >> j) & 1
            if j >= b: assert S % (1 << j) == (1 << j) - n and x == (S >> j) + 1
            if x & 1: S += (2 * x + 1) << j
            x = Tq(x)
    Cs, Zs = set(), set()
    for w in product((0, 1), repeat=12):
        C = Z = P = 0; M = 1
        for j, r in enumerate(w):
            if r: C, Z, P, M = 3 * C + (1 << j), 3 * Z, 3 * P + (1 << j), 3 * M
            else: Z, P = Z + (1 << j), P + (1 << j)
        assert C + Z == P and M - (1 << 12) == 2 * C - P
        Cs.add(C); Zs.add(Z)
    assert len(Cs) < 4096 and len(Zs) < 4096
    for n, per in ((-1, 1), (-5, 3), (-17, 11), (1, 2)):
        x, S = n, 0
        for j in range(per):
            if x & 1: S += (2 * x + 1) << j
            x = Tq(x)
        assert x == n and S == ((1 << per) - 1) * n
    print("PASS  verify_self_caused (R70): A48 one remainder stream pushed through - T(x) = q + r(x+1), next remainder = remainder of "
          "the quotient; 2^L T^L(n) = n + sum over odd steps of 2^j (2 x_j + q) with no power of 3; pushed sum = -n below every cut; "
          "C + Z = P; at a period the pushed sum is (2^L - 1) n with the start carried above the cut (wording 'neither alone' and 'close exactly' withdrawn, see A49)")



def main14():
    """A49 (three carriers; what the whole set dictates; no exact comparator with the remainder kept; operator:
    "The remainder versus the scene is the potential relative to all of the NOTs carried; you are only seeing 1/3rd of
    the picture", "The WHOLE SET OF ALL IN THE MOMENT WITH SCENE AND PRESENTATION DICTATES", "no dual comparator in here
    can be exact if you are maintaining the remainder through and allowing nonsymmetric reveal"; operator_leads_12.py).
    (i) one line W x = M n + C has three word-fixed remainders: n mod 2^L, x mod 3^k, (x - n) mod |gap|.
    (ii) an odd step lands on 2 mod 3 only; after the first odd letter the value mod 3 is 2 or 1 by the parity of the
    count of even letters since the last odd letter, never 0.  (iii) above the bit length of n > 0 the value is
    C 2^-j mod 3^k; for n - 2^b it is that minus 3^k.  (iv) over all words of L <= 10 together: (k, Z) dictates the
    word, (C, Z) dictates it, (L, k, C) dictates it, (k, C) does not; within one length every fibre of C and of Z holds
    one word per odd count.  (v) C - Z is odd on every word; pushed sum + n = 2^L x_L with x_L never 0 for n != 0;
    from any step i: 2^(L-i) x_L = x_i + sum 2^(j-i)(2 x_j + 1); the period sums from the points of a cycle differ."""
    def Tq(x): return (3 * x + 1) // 2 if x & 1 else x // 2
    rows = []
    for L in range(1, 11):
        W = 1 << L
        for u in range(W):
            x, C, Z, M, k, w = u, 0, 0, 1, 0, 0
            for j in range(L):
                if x & 1: C, Z, M, k, w = 3 * C + (1 << j), 3 * Z, 3 * M, k + 1, w | (1 << j)
                else: Z += 1 << j
                x = Tq(x)
            mu = W - M
            assert (C - Z) & 1 and C - Z == M - W
            for t in (-2, -1, 1, 3):
                n, y = u + t * W, x + t * M
                z = n
                for _ in range(L): z = Tq(z)
                assert z == y and n % W == u
                if M > 1: assert y % M == C * pow(W, -1, M) % M
                if abs(mu) > 1: assert (y - n) % abs(mu) == C * pow(W, -1, abs(mu)) % abs(mu)
            rows.append((L, k, C, Z, w))
    nw = len(rows)
    assert len({(k, Z) for (L, k, C, Z, w) in rows}) == nw
    assert len({(C, Z) for (L, k, C, Z, w) in rows}) == nw
    assert len({(L, k, C) for (L, k, C, Z, w) in rows}) == nw
    assert len({(k, C) for (L, k, C, Z, w) in rows}) < nw
    for sel in (2, 3):
        seen = {}
        for r in rows:
            if r[0] == 10:
                key = (r[sel], r[1])
                assert key not in seen
                seen[key] = r[4]
    for n in list(range(-400, 0)) + list(range(1, 400)):
        xs = [n]
        for _ in range(40): xs.append(Tq(xs[-1]))
        assert 0 not in xs
        run = None
        for j in range(40):
            assert xs[j + 1] % 3 == 2 or not xs[j] & 1
            if xs[j] & 1: run = 0
            elif run is not None: run += 1
            if run is not None: assert xs[j + 1] % 3 == (2 if run % 2 == 0 else 1)
        for i in (0, 5, 11):
            S = 0
            for j in range(i, 30):
                if xs[j] & 1: S += (2 * xs[j] + 1) << (j - i)
                assert (xs[j + 1] << (j + 1 - i)) == xs[i] + S
    for n in range(1, 300):
        b = n.bit_length()
        for s, nn in ((1, n), (-1, n - (1 << b))):
            x, C, M = nn, 0, 1
            for j in range(b + 10):
                if j >= b:
                    v = C * pow(1 << j, -1, M) % M if M > 1 else 0
                    assert x == (v if s == 1 else v - M)
                if x & 1: C, M = 3 * C + (1 << j), 3 * M
                x = Tq(x)
    for n, per in ((-5, 3), (-17, 11)):
        pts = [n]
        for _ in range(per - 1): pts.append(Tq(pts[-1]))
        sums = set()
        for pt in pts:
            x, S = pt, 0
            for j in range(per):
                if x & 1: S += (2 * x + 1) << j
                x = Tq(x)
            assert x == pt and S == ((1 << per) - 1) * pt
            sums.add(S)
        assert len(sums) == per
    print("PASS  verify_self_caused (R71): A49 three carriers of one line - start mod 2^L, arrival mod 3^k, move mod |gap| all "
          "fixed by the word; value mod 3 = parity of the even letters since the last odd letter; above the start's bits the "
          "value is C 2^-j mod 3^k (its NOT side for negative starts); (k, Z), (C, Z), (L, k, C) each dictate the word; "
          "C - Z odd on every word, x_L never 0, period sums differ by cycle point: no comparator is exact with the remainder kept")



def main15():
    """A50 (own leads N1-N16 and Track G's D-G80..D-G84 taken with A48/A49; operator: "Onward."; own_leads_1.py,
    expand_batch15.py).  (i) (S) with the start eliminated: on a first-crossing word the least start of 3x+q drops
    strictly exactly when (qC 2^-L mod gap) > floor(qC / 2^L) - the same quotient read in the carrier gap and in the
    integers.  (ii) det(2P - D_w) = (-1)^(L-1) (2^L - 3^k).  (iii) T^L(n) = 1 exactly when C = 2^L mod 3^k (L above the
    bit length).  (iv) v_2(Tx - Ty) = v_2(x - y) - 1 and v_3(Tx - Ty) = v_3(x - y) + letter for x = y mod 2.
    (v) T + T^neg = 2x and, over L steps, pushed sum of n under T + pushed sum of NOT n under T^neg = 1 - 2^L.
    (vi) (2n+1) Phi(n) + n + 2 D(n) = 0 on the cycles of -1, -5, -17, 1 and on every n <= 200 (Phi the word as a 2-adic
    number, D = sum over odd steps of 2^j (x_j - n)).  (vii) Z(w) = C(NOT w) exactly on the words where after every
    even letter there are as many odd as even letters.  (viii) value mod 9 is fixed by (even run now mod 6, even run
    before mod 2)."""
    from fractions import Fraction
    from itertools import product
    def Tq(x, q=1): return (3 * x + q) // 2 if x & 1 else x // 2
    def Tr(y): return (y - 1) // 2 if y & 1 else 3 * y // 2
    unc = [(0, 0, 0, 1, 0)]
    nS = nF = 0
    for j in range(14):
        nu = []
        for (u, v, k, M, C) in unc:
            for mv in (0, 1):
                uu, vv = u + mv * (1 << j), v + mv * M
                r = vv & 1
                kk, MM, CC = (k + 1, 3 * M, 3 * C + (1 << j)) if r else (k, M, C)
                L = j + 1; W = 1 << L
                if MM > W: nu.append((uu, Tq(vv), kk, MM, CC)); continue
                if L < 4: continue
                mu = W - MM
                for q in (1, 5, 7):
                    s0 = q * uu % W; x = s0
                    for _ in range(L): x = Tq(x, q)
                    strict = (q * CC * pow(W, -1, mu)) % mu > (q * CC) // W
                    assert (x < s0) == strict
                    nS += strict; nF += not strict
                    if q == 1: assert strict
        unc = nu
    assert nF > 0
    for L in range(1, 7):
        for w in product((0, 1), repeat=L):
            A = [[Fraction(0)] * L for _ in range(L)]
            for j in range(L):
                A[j][j] -= 3 if w[j] else 1; A[j][(j + 1) % L] += 2
            d = Fraction(1)
            for i in range(L):
                pv = next((r for r in range(i, L) if A[r][i] != 0), None)
                if pv is None: d = Fraction(0); break
                if pv != i: A[i], A[pv] = A[pv], A[i]; d = -d
                d *= A[i][i]
                for r in range(i + 1, L):
                    f = A[r][i] / A[i][i]
                    for c in range(i, L): A[r][c] -= f * A[i][c]
            assert d == (-1) ** (L - 1) * (2 ** L - 3 ** sum(w))
            C = Z = 0
            for j, r in enumerate(w):
                if r: C, Z = 3 * C + (1 << j), 3 * Z
                else: Z += 1 << j
            Cn = 0
            for j, r in enumerate(w):
                if not r: Cn = 3 * Cn + (1 << j)
            tw = all(2 * sum(w[j + 1:]) == L - 1 - j for j in range(L) if not w[j])
            assert (Z == Cn) == tw
    def v(pp, z):
        e = 0
        while z % pp == 0: z //= pp; e += 1
        return e
    for x in range(-60, 60):
        for y in range(x + 2, x + 120, 2):
            assert v(2, Tq(x) - Tq(y)) == v(2, x - y) - 1 and v(3, Tq(x) - Tq(y)) == v(3, x - y) + (x & 1)
    for n in range(-150, 150):
        x, y, S, R = n, -1 - n, 0, 0
        for j in range(20):
            assert Tq(x) + Tr(x) == 2 * x
            if x & 1: S += (2 * x + 1) << j; R += (2 * y) << j
            else: R -= 1 << j
            x, y = Tq(x), Tr(y)
            assert y == -1 - x and S + R == 1 - (1 << (j + 1))
    for n in list(range(-120, 0)) + list(range(1, 120)):          # product form, both signs (joins R57)
        x, C, k, P = n, 0, 0, Fraction(1)
        for j in range(25):
            if x & 1: P *= Fraction(3 * x + 1, 3 * x); C = 3 * C + (1 << j); k += 1
            x = Tq(x)
            assert Fraction(C, 3 ** k) == n * (P - 1) and Fraction(x << (j + 1), 3 ** k) == n * P and (P > 1) == (n > 0 and k > 0)
    for n, per in ((-1, 1), (-5, 3), (-17, 11), (1, 2)):
        x, w, D = n, 0, 0
        for j in range(per):
            if x & 1: w |= 1 << j; D += (x - n) << j
            x = Tq(x)
        assert x == n and (2 * n + 1) * Fraction(w, 1 - (1 << per)) + n + 2 * Fraction(D, 1 - (1 << per)) == 0
    f9 = {}
    for n in range(1, 201):
        x, j, w, D, C, k = n, 0, 0, 0, 0, 0
        b = n.bit_length()
        while x != 1:
            if x & 1: w |= 1 << j; D += (x - n) << j; C = 3 * C + (1 << j); k += 1
            x = Tq(x); j += 1
        if j >= b and k: assert (C - (1 << j)) % 3 ** k == 0
        Phi = w - Fraction(1 << j, 3)
        assert (2 * n + 1) * Phi + n + 2 * (D - Fraction((1 - n) << j, 3)) == 0 and Phi.denominator == 3
        x, runs, cur = n, [], None
        for _ in range(60):
            if x & 1:
                if cur is not None: runs.append(cur)
                cur = 0
            elif cur is not None: cur += 1
            x = Tq(x)
            if cur is not None and runs:
                assert f9.setdefault((cur % 6, runs[-1] % 2), x % 9) == x % 9
    assert len(f9) == 12
    print("PASS  verify_self_caused (R72): A50 (S) with the start eliminated - the least start of 3x+q on a first-crossing word drops "
          f"strictly exactly when (qC 2^-L mod gap) > floor(qC/2^L) ({nS} drops, {nF} not, q in 1,5,7; never fails at q = 1 to L = 14); "
          "det(2P - D_w) = +-gap; T^L(n) = 1 iff C = 2^L mod 3^k; v_2 falls by 1 and v_3 rises by the letter; pushed sums of n under T and "
          "NOT n under T^neg add to 1 - 2^L; (2n+1) Phi + n + 2D = 0; value mod 9 from the last two even runs")



def main16():
    """A51 (Track G's D-G77a, 77c, 78d, 79b, 79c taken with the three carriers; operator: "Onward."; expand_batch16.py).
    (i) an odd step appends the digit 1 to x in base 3 and T(x) is that number with a final 0 removed in base 2.
    (ii) after the first odd letter the value mod 6 is 2, 5, 4, 1 by (parity of the even run, next letter).
    (iii) the number of values sent to y in d steps is fixed by y mod 3^d and sums to 4^d over the residues (d = 1, 2, 3).
    (iv) a swap 10 -> 01 at place j raises C by 3^(odd letters after) 2^j.  (v) for 3x+q the odd step lands on 2q mod 3."""
    from itertools import product
    from collections import Counter
    def Tq(x, q=1): return (3 * x + q) // 2 if x & 1 else x // 2
    def dg(x, b):
        d = []
        while x: d.append(x % b); x //= b
        return d
    for x in range(1, 1500, 2):
        assert dg(3 * x + 1, 3) == [1] + dg(x, 3) and dg(3 * x + 1, 2) == [0] + dg(Tq(x), 2)
    want = {(0, 0): 2, (0, 1): 5, (1, 0): 4, (1, 1): 1}
    for n in range(1, 400):
        x, run = n, None
        for _ in range(50):
            if x & 1: run = 0
            elif run is not None: run += 1
            x = Tq(x)
            if run is not None: assert x % 6 == want[(run % 2, x & 1)]
    for d, m in ((1, 3), (2, 9), (3, 27)):
        img = Counter()
        for x in range(-9000, 9000):
            y = x
            for _ in range(d): y = Tq(y)
            img[y] += 1
        byr = {}
        for y in range(-500, 500):
            assert byr.setdefault(y % m, img[y]) == img[y]
        assert sum(byr.values()) == 4 ** d
    for L in range(2, 9):
        for w in product((0, 1), repeat=L):
            C = 0
            for j, r in enumerate(w):
                if r: C = 3 * C + (1 << j)
            for j in range(L - 1):
                if w[j] == 1 and w[j + 1] == 0:
                    w2 = w[:j] + (0, 1) + w[j + 2:]
                    C2 = 0
                    for i, r in enumerate(w2):
                        if r: C2 = 3 * C2 + (1 << i)
                    assert C2 - C == 3 ** sum(w[j + 2:]) << j
    for q in (1, -1, 5, 7, 3):
        for x in range(-199, 200, 2): assert Tq(x, q) % 3 == (2 * q) % 3
    print("PASS  verify_self_caused (R73): A51 an odd step appends 1 in base 3 and drops a 0 in base 2; value mod 6 from (even-run parity, "
          "next letter); d-step preimage count fixed by y mod 3^d with total 4^d; swap 10 -> 01 raises C by 3^(odd after) 2^j; 3x+q lands on 2q mod 3")

if __name__ == "__main__":
    for _fn in (
        main, main2, main3, main4, main5, main6, main7, main8,
        main9, main10, main11, main12, main13, main14, main15, main16,
    ):
        _fn()
