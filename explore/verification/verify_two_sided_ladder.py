#!/usr/bin/env python3
"""Gate verifier (R31-R32): one object per word, read on every ruler, with both sides kept.  Exact integers.

For a first-crossing word w: W = 2^L, M = 3^k, mu = W - M, least start u, arrival v, Delta = u - v, C = W v - M u,
Z = C + mu (the sum over the even steps, A6), c_w = C/mu.

A12 (one object).  Euclid rulers R_i = (-1)^i (s_i W - t_i M) > 0 with coordinates a_i = (-1)^i (s_i u - t_i v):
     R_i a_(i+1) - R_(i+1) a_i = (-1)^i C at every stage;   a_i W = R_i u - (-1)^i t_i C;
     kernel form  (s u - t v) mu W = (mu u - C)(s W - t M) + C (s - t) W   -- every ruler reads u - c_w, plus its own
     imbalance s - t, which is zero on the ruler mu only.  Also on Pi_+ = W + M, (s, t) = (1, -1)  (Track G, D-G42).
A13 (two sides).  The class {u + m W} reads a_i + m R_i on ruler i.  Even i: a_i < R_i always, and a_i > 0 <=> t_i C < R_i u.
     Odd i: a_i > 0 always, and a_i < R_i <=> t_i C < R_i (W - u).  Stage 1, NOT side: v < M, and the same word run on
     u - W arrives at v - M < 0 (a negative start stays negative).  Stage 2, start side: Delta > 0 is (S) -- CHECKED on
     the range here, not derived.  Exits occur at both parities (the one-sided reading "odd stages are automatic" fails).
A14 (NOT face).  W Delta = Z u + C (NOT u),  NOT u = -1 - u;   2 Delta = sum over even steps of x_j + sum over odd
     steps of NOT x_j;   Delta/mu < u/W < v/M with u/W the mediant, and 0 < Delta < mu, 0 < v < M on the range.
A15 (finite checks, labelled as such).  Mirror quadrant: an odd negative start is never smaller in magnitude at an
     uncrossed prefix, with equality exactly at -1, -5, -17 (range below).  Past the first crossing the same law is
     false (7 -> 8 at j = 8).
Controls: C + 1 breaks the flux; exchanging the sides breaks A13.
"""

def words(L):
    out = []
    def rec(j, k, C):
        if j == L:
            if (1 << L) > 3 ** k: out.append((k, C))
            return
        if j + 1 == L or (1 << (j + 1)) < 3 ** (k + 1): rec(j + 1, k + 1, 3 * C + (1 << j))
        if j + 1 == L or (1 << (j + 1)) < 3 ** k: rec(j + 1, k, C)
    rec(0, 0, 0); return out

def ladder(W, M, u, v):
    out = [(0, W, u, 1, 0)]
    R0, R1, a0, a1, s0, t0, s1, t1, i = W, M, u, v, 1, 0, 0, 1, 0
    while R1:
        i += 1; out.append((i, R1, a1, s1, t1)); q = R0 // R1
        R0, R1, a0, a1, s0, s1, t0, t1 = R1, R0 - q * R1, a1, a0 - q * a1, s1, s0 + q * s1, t1, t0 + q * t1
    return out

def run(x, L):
    bits = []; vals = []
    for _ in range(L):
        vals.append(x); bits.append(x & 1); x = (3 * x + 1) >> 1 if x & 1 else x >> 1
    return bits, vals, x

def check_translations():
    """For a contracting word and odd bias d, let e=v-u, B=hu+jv, D=hW+jM.
    Then (h+j)dC = D*e + mu*B. A lift q replaces (e,B) by
    (e-q*mu,B+q*D). The first coordinate tests non-descent. The second
    must lie in B+D*N, including the origin B even when B>=D.
    For d=1, 0<=B<D. If gcd(h+j,mu)=1 every nonnegative solution is a lift.
    In general the full solution lattice has step (-mu/g,D/g) for that gcd g.
    Keep the residue or fractional translations can enter the count.
    """
    from math import gcd
    cases = off_grid = below = 0
    for d in (-1, 1, 5, 7):
        for L in range(1, 10):
            W = 1 << L
            for u in range(W):
                x, M, C = u, 1, 0
                for i in range(L):
                    if x & 1:
                        M, C, x = 3*M, 3*C+(1 << i), (3*x+d)//2
                    else:
                        x //= 2
                v, mu = x, W-M
                if mu <= 0:
                    continue
                assert W*v-M*u == d*C
                last = (v-u)//mu
                for h, j in ((1, 0), (0, 1), (1, 1), (2, 1), (3, 2), (2, 5)):
                    D, B = h*W+j*M, h*u+j*v
                    g = gcd(h+j, mu)
                    assert gcd(D, mu) == g
                    target = (h+j)*d*C
                    assert target == D*(v-u)+mu*B
                    raw = [(a, (target-D*a)//mu) for a in range(target//D, -1, -1)
                           if (target-D*a) % mu == 0]
                    kept = [(a, b) for a, b in raw if b >= B and (b-B) % D == 0]
                    assert kept == [(v-u-q*mu, B+q*D) for q in range(last+1)]
                    if (d == 1 and g == 1) or (h, j) == (1, 0):
                        assert kept == raw
                    for a, b in raw:
                        assert (b-B) % (D//g) == 0
                        off_grid += (b-B) % D != 0
                        below += (b-B) % D == 0 and b < B
                    cases += 1
    assert off_grid and below
    print(f"PASS  {cases} changes of coordinates, rejecting {off_grid} fractional and {below} negative lifts")


def main(LMAX=17, NEG=200001):
    if not __debug__:
        raise RuntimeError("Run without Python optimization so the ladder identities are checked.")
    check_translations()
    n = 0; exits = set()
    flux_trips = side_trips = 0
    for L in range(2, LMAX + 1):
        ws = words(L)
        if not ws: continue
        k = ws[0][0]; W = 1 << L; M = 3 ** k; mu = W - M; i3 = pow(M, -1, W)
        for _, C in ws:
            u = (-C * i3) % W; v = (M * u + C) >> L; D = u - v
            if u == 1: continue                                             # the cycle 1 -> 2 -> 1: Delta = 0
            n += 1; lad = ladder(W, M, u, v); ex = None
            for a, b in zip(lad, lad[1:]):
                assert a[1] * b[2] - b[1] * a[2] == (C if a[0] % 2 == 0 else -C)                     # A12 flux
                flux_trips += (a[1] * b[2] - b[1] * a[2] != (C + 1 if a[0] % 2 == 0 else -C - 1))
            for (i, R, a, s, t) in lad[1:]:
                sg = 1 if i % 2 == 0 else -1
                assert R == sg * (s * W - t * M) > 0 and a == sg * (s * u - t * v)
                assert a * W == R * u - sg * t * C
                assert sg * a * mu * W == (mu * u - C) * (s * W - t * M) + C * (s - t) * W
                if i % 2:
                    assert a > 0 and ((a < R) == (t * C < R * (W - u)))                                # A13 odd
                    side_trips += ((a < R) != (t * C < R * u))                                       # control: wrong side
                else:
                    assert a < R and ((a > 0) == (t * C < R * u))                                      # A13 even
                if ex is None and not (0 < a < R): ex = i
            exits.add(ex % 2)
            bits, vals, y = run(u, L); bt, _, yt = run(u - W, L)
            assert y == v and bt == bits and yt == v - M < 0 and 0 < v < M                           # stage 1, NOT side
            assert 0 < D < mu                                                                        # stage 2 ((S): checked)
            assert D * W < u * mu and u * M < v * W                                                  # Delta/mu < u/W < v/M
            kp = 0; Z = 0
            for p, b in enumerate(bits):
                if b: kp += 1
                else: Z += 3 ** (k - kp) << p
            assert Z == C + mu and W * D == Z * u + C * (-1 - u)                                     # A14
            assert 2 * D == sum(x for x, b in zip(vals, bits) if not b) + sum(-1 - x for x, b in zip(vals, bits) if b)
            assert mu * (u + v) - (W + M) * D == 2 * C and (u + v) * mu * W == (mu * u - C) * (W + M) + 2 * C * W
    assert exits == {0, 1}
    assert flux_trips > 0, "no changed flux was distinguished"
    assert side_trips > 0, "no exchanged side was distinguished"
    ret = []
    for m in range(1, NEG, 2):                                                                       # A15
        x = -m; j = 0; p2 = 1; p3 = 1
        while j < 2000:
            if x & 1: p3 *= 3; x = (3 * x + 1) >> 1
            else: x >>= 1
            j += 1; p2 <<= 1
            if p2 > p3: assert -x < m; break
            assert -x >= m
            if -x == m: ret.append(m); break
        else:
            raise AssertionError(f"A15 cap=2000 reached without crossing or return at m={m}")
    assert ret == [1, 5, 17]
    _, _, x8 = run(7, 8); assert x8 == 8 and 2 ** 8 > 3 ** 5                                         # false past the leaf
    print(f"PASS  verify_two_sided_ladder: A12-A14 on {n} first-crossing words (L <= {LMAX}), exits at both parities, "
          f"{flux_trips} changed fluxes and {side_trips} exchanged sides distinguished; "
          f"A15 mirror quadrant on odd negatives to -{NEG - 2}: equality exactly at -1, -5, -17")

if __name__ == "__main__":
    main()
