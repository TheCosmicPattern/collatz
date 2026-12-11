#!/usr/bin/env python3
"""Gate verifier (R36-R39): both faces of a word and the scene's ruler as one object.  Exact integers / Fractions.

Word w: W = 2^L, M = 3^k, mu = W - M, least start u, arrival v, Delta = u - v, C = W v - M u; twin (ub, vb) = (W-u, M-v).

A16 (wedge).  u/v < W/M < ub/vb, W/M the mediant, ub/vb - u/v = C/(v vb).  A ruler R = sW - tM reads the member inside
     its own window (0 < su - tv < R, after orienting R > 0)  <=>  t/s is outside the closed wedge [u/v, ub/vb].
     Lever: with D = Wu + Mv, h = W^2 + M^2:  (D/h)(C/D) = (1 - D/h)(C/(h - D)) = C/h.
A17 (box and gluing).  At every time d the member and its twin are one box apart: x_d - xb_d = 3^(k_d) 2^(L-d),
     xb_d < 0 < x_d.  At every cut x_d = v_a mod 3^(k_d), and x_d < 3^(k_d) 2^(L-d): with x_d = u_b mod 2^(L-d) the two
     boundary residues give the interior value with no wrap.
A18 (balances over the complete code, every L).  With leaves = first-crossing words and U_L = uncrossed prefixes:
       sum_{leaves, len <= L} 2^-len (W - M)/W  =  sum_{U_L} 2^-L (M - W)/W
       sum_{leaves, len <= L} 2^-len (C/W - len/4)  +  sum_{U_L} 2^-L (C/W - L/4)  =  0
     The left side of the first is 1 - (probability that a Bernoulli(3/4) parity sequence has crossed by L).
A19 (count form).  The number of representations of C in <mu, W> is N = 1 + C/(mu W) - u/W - j/mu with j = C/W mod mu;
     N = 0  <=>  Delta >= 1, and then F - C = mu (W - 1 - u) + W (Delta - 1) with F = mu W - mu - W.   (S) itself is
     CHECKED on the range here, not derived.
Controls: C + 1 breaks A19's certificate; the unweighted sum breaks A18.
"""
from fractions import Fraction as Fr

def words(L):
    out = []
    def rec(j, k, C):
        if j == L:
            if (1 << L) > 3 ** k: out.append((k, C))
            return
        if j + 1 == L or (1 << (j + 1)) < 3 ** (k + 1): rec(j + 1, k + 1, 3 * C + (1 << j))
        if j + 1 == L or (1 << (j + 1)) < 3 ** k: rec(j + 1, k, C)
    rec(0, 0, 0); return out

def main(LMAX=14, LBAL=120):
    n = rul = cuts = trips = 0
    for L in range(3, LMAX + 1):
        for k, C in words(L):
            W = 1 << L; M = 3 ** k; mu = W - M
            u = (-C * pow(M, -1, W)) % W; v = (M * u + C) >> L; D = u - v
            if u == 1: continue
            n += 1; ub = W - u; vb = M - v; lo = Fr(u, v); hi = Fr(ub, vb)
            assert lo < Fr(W, M) < hi and hi - lo == Fr(C, v * vb) and Fr(u + ub, v + vb) == Fr(W, M)      # A16
            for s in range(1, 6):
                for t in range(-2, 10):
                    R = s * W - t * M; a = s * u - t * v
                    if R == 0: continue
                    if R < 0: R, a = -R, -a
                    assert (0 < a < R) == (not (lo <= Fr(t, s) <= hi)); rul += 1
            Dd = W * u + M * v; h = W * W + M * M
            assert Fr(Dd, h) * Fr(C, Dd) == (1 - Fr(Dd, h)) * Fr(C, h - Dd) == Fr(C, h)
            x = u; y = u - W; kd = 0; Ca = 0                                                               # A17
            for d in range(L):
                box = 3 ** kd << (L - d); assert x - y == box and y < 0 < x < box
                if d:
                    Wa = 1 << d; Ma = 3 ** kd; ua = (-Ca * pow(Ma, -1, Wa)) % Wa
                    assert x % Ma == ((Ma * ua + Ca) >> d) % Ma; cuts += 1
                if x & 1: Ca = 3 * Ca + (1 << d); kd += 1
                x = (3 * x + 1) >> 1 if x & 1 else x >> 1; y = (3 * y + 1) >> 1 if y & 1 else y >> 1
            assert x == v and y == v - M
            j = (C * pow(W, -1, mu)) % mu                                                                  # A19
            N = 1 + Fr(C, mu * W) - Fr(u, W) - Fr(j, mu)
            assert N == sum(1 for yy in range(C // W + 1) if (C - W * yy) % mu == 0) == 0 and D >= 1
            F = mu * W - mu - W; assert F - C == mu * (W - 1 - u) + W * (D - 1)
            trips += (F - (C + 1) != mu * (W - 1 - u) + W * (D - 1))
    unc = {0: (1, 0)}; lA = lC = lLen = lM = lT = Fr(0)                                                    # A18
    for j in range(LBAL):
        nxt = {}; W1 = 1 << (j + 1)
        for k, (cnt, sC) in unc.items():
            for b in (1, 0):
                k2 = k + b; s2 = 3 * sC + cnt * (1 << j) if b else sC; M2 = 3 ** k2
                if W1 < M2:
                    a, b_ = nxt.get(k2, (0, 0)); nxt[k2] = (a + cnt, b_ + s2)
                else:
                    lM += Fr(cnt, W1); lA += Fr(cnt * (W1 - M2), W1 * W1); lC += Fr(s2, W1 * W1)
                    lLen += Fr(cnt * (j + 1), W1); lT += Fr(3, 4) ** k2 * Fr(1, 4) ** (j + 1 - k2) * cnt
        unc = nxt; Lc = j + 1; WL = 1 << Lc
        uM = sum(Fr(c, WL) for c, _ in unc.values()); uA = sum(Fr(c * (3 ** k - WL), WL * WL) for k, (c, _) in unc.items())
        uC = sum(Fr(s, WL * WL) for _, s in unc.values())
        assert lM + uM == 1 and lA == uA and (lC - lLen / 4) + (uC - uM * Lc / 4) == 0 and lA == 1 - lT - uM
        trips += (lM != uA)
    assert trips > 0 and Fr(379, 1000) < lA < Fr(381, 1000)
    print(f"PASS  verify_wedge_and_balances: A16 wedge on {rul} (word, ruler) pairs, A17 box/gluing on {cuts} cuts, A19 on {n} words "
          f"(L <= {LMAX}); A18 balances exact for every L <= {LBAL} (held excess {float(lA):.6f}); {trips} control trips")

if __name__ == "__main__":
    main()
