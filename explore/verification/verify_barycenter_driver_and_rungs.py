#!/usr/bin/env python3
"""
explore/verification/verify_barycenter_driver_and_rungs.py -- exact-integer / Fraction verification of the 2-adic/3-adic barycenter interpolant (A1), carry machine & driver state kappa (A2), and first admissible rung time L_1(p) (A3).

Everything here is exact integer / Fraction arithmetic on FIVE systems run through one code path:
3x+1 on positive starts, 3x+1 on negative starts, 3x+5, 3x+7, 3x-1.  A start x0 of 3x+q is the 2-adic
number xi = x0/q under the plain 3x+1 map; its binary digits b_j are the DRIVER.

A1  THE BARYCENTER IS THE 2-ADIC / 3-ADIC INTERPOLANT OF ONE RUN.   For every prefix j with mu_j != 0,
    c_j = q C_j / mu_j, d_j = x_j - x_0:
        q C_j - mu_j x_0 = 2^j d_j            (c_j == x_0 modulo 2^j : it is the start, read 2-adically)
        q C_j - mu_j x_j = 3^k d_j            (c_j == x_j modulo 3^k : it is the arrival, read 3-adically)
    and C_j/mu_j is a genuine rational cycle point: under 3x+1 on rationals its parity word is the prefix,
    repeated.  When mu_j > 0 the orbit point x_j lies between x_0 and c_j, at the fraction 3^k/2^j from c_j.
    So: a start descends at a crossed prefix exactly when the rational cycle it shadows lies below it.

A2  ONE CARRY MACHINE, ONE DRIVER.   Phases t_i(j) = 2^-(j - j_i) mod 3^i  (i-th odd step, at place j_i < j):
        digit at place j of the i-th odd step's contribution  =  parity of t_i(j)          (so T_j = #odd phases)
        r_j == T_j + N_j + b_j (mod 2),     N_{j+1} = (T_j + r_j + N_j - b_j)/2             (Proposition 11)
        sum_i t_i(j) 3^(k-i)  =  v_1(j) + N_j 3^k        (v_1 = arrival of the prefix's least start u_1)
        x_j = q v_1(j) - kappa_j 3^k,       kappa_j = (q u_1(j) - x_0)/2^j
        b_j = parity of kappa_j,            kappa_{j+1} = (kappa_j + q b_j)/2               (halving modulo q)
    The driver state kappa lives on {0, ..., q}.  It has exactly two fixed points: kappa = 0 (b = 0 forever,
    every column rounds UP: the positive integers) and kappa = q (b = 1 forever, every column rounds DOWN:
    the negative integers).  The interior {1..q-1} is permuted with period ord_q(2): the 3x+q starts.
    For q = 1 the interior is empty.  Sign and q are the same offset, read on one state.
    Figure 8 of the paper (27 against -5 at place 5, both with T + N = 3) is reproduced.

A3  THE FIRST ADMISSIBLE RUNG TIME.   A start p of 3x+1 can be at or above itself at a crossed time (L, k) only if
        3^k < 2^L <= 3^k (1 + 1/(3p))^k                     (x_L = p 3^k P / 2^L with 1 <= P <= (1 + 1/(3p))^k).
    Whether (L, k) passes is arithmetic of log_2 3 alone.  L_1(p) := the first such L.  It is the least-denominator
    fraction L/k in (log_2 3, log_2 3 + delta], hence an upper convergent or semiconvergent.  Then
        tau(p) < L_1(p)   ==>   p has a first crossing and descends there            (S and H1 for that p)
    because a failure at the first crossing is a rung at time tau.  L_1(2^40) = 17,087,915 and
    L_1(2^71) = 114,208,327,604 -- the constants the paper reaches by its own route (asserted here).
    L_1 is a staircase in p (8 for p <= 31, 27 for p <= 146, 46, 65, 149, ...).  On odd starts to 10^6 the
    starts with tau >= L_1 are exactly 27, 31, 47, 63, 71, 91, 103, 111, 703, 1055 (asserted).

CONTROLS (each must trip):  a wrong driver digit; a phase taken modulo the wrong power; the interpolant
identity with 2^j and 3^k exchanged; L_1 computed from convergents only (semiconvergents dropped).

TYPE (PROOF_METHOD_PRECEDENCE.rules, Rule 2): each identity is DERIVED (derivations in
docs/MASTER_QUILT.md §4; historical discovery notes archived in git tag pre-tier-abc-consolidation-2026-12-14); this file is its regression fixture.  All of them hold on all five systems:
they are Class-0.  What parts the systems is only WHERE kappa sits.

Run:  python3 -B -I explore/verification/verify_barycenter_driver_and_rungs.py
"""
from fractions import Fraction as F
from math import gcd


def run(q, x0, n):
    """orbit of x0 under x -> (3x+q)/2 | x/2, with per-prefix k, C (q-free offset) and places of odd steps."""
    xs, rs, ks, Cs, places = [x0], [], [0], [0], []
    for j in range(n):
        x = xs[-1]; r = x & 1
        rs.append(r)
        if r:
            places.append(j); xs.append((3 * x + q) // 2); ks.append(ks[-1] + 1); Cs.append(3 * Cs[-1] + 2 ** j)
        else:
            xs.append(x // 2); ks.append(ks[-1]); Cs.append(Cs[-1])
    return xs, rs, ks, Cs, places


def T_rational(x):
    return (3 * x + 1) / 2 if x.numerator & 1 else x / 2


def check(q, x0, n, flip_driver_at=None, bad_phase=False):
    xs, rs, ks, Cs, places = run(q, x0, n)
    big = 2 ** (n + 8)
    xi = (x0 * pow(q, -1, big)) % big                      # x0/q as a 2-adic integer, to n+8 digits
    N, stats = 0, {"cols": 0, "floorS": 0}
    for j in range(n + 1):
        k, C, x = ks[j], Cs[j], xs[j]
        W, M = 2 ** j, 3 ** k; mu = W - M
        # ---- A1
        d = x - x0
        assert q * C - mu * x0 == W * d and q * C - mu * x == M * d
        if mu != 0 and 0 < j <= 40:
            c = F(C, mu); y = c
            for i in range(j):
                assert (y.numerator & 1) == rs[i]
                y = T_rational(y)
            assert y == c                                   # a genuine rational cycle with the prefix as period
        if mu > 0 and j > 0:
            c = F(q * C, mu)
            assert min(x0, c) <= x <= max(x0, c) and (x - c) == F(M, W) * (x0 - c)
        # ---- A2
        u1 = xi % W
        v1 = (M * u1 + C) // W
        assert W * v1 == M * u1 + C
        t = [pow(2, -(j - places[i - 1]), 3 ** (i if not bad_phase else max(1, i - 1))) for i in range(1, k + 1)]
        assert sum(ti * 3 ** (k - i) for i, ti in enumerate(t, 1)) == v1 + N * M
        if 0 <= v1 < M:
            assert N == sum(F(ti, 3 ** i) for i, ti in enumerate(t, 1)).__floor__(); stats["floorS"] += 1
        kap = (q * u1 - x0) // W
        assert q * u1 - x0 == kap * W and x == q * v1 - kap * M
        if j == n:
            break
        b = (xi >> j) & 1
        assert b == (kap & 1)
        if flip_driver_at == j:
            b ^= 1
        Tj = sum(ti & 1 for ti in t)
        assert rs[j] == (Tj + N + b) & 1
        assert (Tj + rs[j] + N - b) % 2 == 0
        N = (Tj + rs[j] + N - b) // 2
        kap_next = (q * (xi % (2 * W)) - x0) // (2 * W)
        assert 2 * kap_next == kap + q * b
        h = abs(x0).bit_length() + 1
        if j >= h:
            assert 0 <= kap <= abs(q) if q > 0 else True
            if q == 1:
                assert kap == (0 if x0 > 0 else 1) and b == (0 if x0 > 0 else 1)      # the two fixed points
            elif q > 1 and gcd(x0, q) == 1:
                assert (1 <= kap <= q - 1) if x0 > 0 else (1 <= kap <= q)
        stats["cols"] += 1
    return stats


def first_admissible(p, semiconvergents=True, prec=120):
    """(L, k) with least L such that 0 < L ln2 - k ln3 <= k ln(1 + 1/(3p)); searched among the upper convergents and
    (optionally) upper semiconvergents of log_2 3, in order of denominator."""
    from decimal import Decimal as D, getcontext
    getcontext().prec = prec
    ln2, ln3 = D(2).ln(), D(3).ln()
    eps = (1 + 1 / (D(3) * p)).ln()
    x, p0, q0, p1, q1, convs = ln3 / ln2, 0, 1, 1, 0, []
    for _ in range(80):
        a = int(x); p0, q0, p1, q1 = p1, q1, a * p1 + p0, a * q1 + q0; convs.append((a, p1, q1)); x = 1 / (x - a)
    for j in range(1, len(convs) - 1, 2):                 # odd index = upper convergent m/k > log_2 3
        (_, mp, kp), (_, me, ke), a_next = convs[j], convs[j + 1], convs[j + 2][0]
        for t in range(a_next if semiconvergents else 1):
            m, k = mp + t * me, kp + t * ke
            gap = m * ln2 - k * ln3
            assert gap > 0
            if gap <= k * eps:
                return m, k
    raise AssertionError("no admissible time found within 80 partial quotients")


def admissible_staircase(prec=60, terms=40):
    """[(L, k, p_max)] over the upper convergents and semiconvergents of log_2 3 in order of L: (L, k) is an
    admissible rung time exactly for the starts p <= p_max."""
    from decimal import Decimal as D, getcontext
    getcontext().prec = prec
    ln2, ln3 = D(2).ln(), D(3).ln()
    x, p0, q0, p1, q1, convs, out = ln3 / ln2, 0, 1, 1, 0, [], []
    for _ in range(terms):
        a = int(x); p0, q0, p1, q1 = p1, q1, a * p1 + p0, a * q1 + q0; convs.append((a, p1, q1)); x = 1 / (x - a)
    for j in range(1, len(convs) - 1, 2):
        (_, mp, kp), (_, me, ke), a_next = convs[j], convs[j + 1], convs[j + 2][0]
        for t in range(a_next):
            m, k = mp + t * me, kp + t * ke
            out.append((m, k, int(1 / (3 * (((m * ln2 - k * ln3) / k).exp() - 1)))))
    return out


def first_admissible_brute(p, L_max):
    a, b, k = 3 * p + 1, 3 * p, 0
    for L in range(1, L_max + 1):
        while 3 ** (k + 1) < 2 ** L:
            k += 1
        if 2 ** L * b ** k <= 3 ** k * a ** k:
            return L, k
    return None


def first_crossing(x):
    x0, j, k = x, 0, 0
    while True:
        if x & 1:
            x = (3 * x + 1) >> 1; k += 1
        else:
            x >>= 1
        j += 1
        if (1 << j) > 3 ** k:
            return j, k, x < x0


def trips(fn):
    try:
        fn()
    except AssertionError:
        return True
    return False


def main():
    cols = floors = runs = 0
    systems = [(1, range(1, 400, 2)), (1, range(-399, 0, 2)), (5, range(1, 400, 2)), (7, range(1, 400, 2)),
               (-1, range(1, 200, 2)), (1, (27, 703, 27375, 837799)), (5, (123, 171, 259, 347, 187, 19)),
               (1, (-1, -5, -17)), (25, (79,)), (257, (1951,))]
    for q, starts in systems:
        for x0 in starts:
            if q != 1 and q != -1 and gcd(x0, q) > 1:
                continue
            s = check(q, x0, 90 if abs(x0) < 1000 else 140)
            cols += s["cols"]; floors += s["floorS"]; runs += 1
    # 3x+5 from 123 over its whole first crossing (m = 298) and beyond
    s = check(5, 123, 320); cols += s["cols"]; runs += 1

    # the driver on Z/q: halving, period ord_q(2), parity pattern = the digits
    for q, x0 in ((5, 123), (7, 11), (17, 3), (257, 1951)):
        xi = (x0 * pow(q, -1, 2 ** 600)) % 2 ** 600
        h = x0.bit_length() + 1
        kap = [(q * (xi % 2 ** j) - x0) // 2 ** j for j in range(h, h + 300)]
        o = next(e for e in range(1, q + 1) if pow(2, e, q) == 1)
        assert all(kap[i + 1] == (kap[i] * pow(2, -1, q)) % q for i in range(len(kap) - 1))
        assert all(kap[i + o] == kap[i] for i in range(len(kap) - o)) and all(1 <= z <= q - 1 for z in kap)

    # Figure 8: 27 against -5.  Same residue modulo 32, same columns 0..4, same T_5 + N_5 = 3, then they part.
    def columns(x0, n):
        xs, rs, ks, Cs, places = run(1, x0, n)
        out, N = [], 0
        for j in range(n):
            t = [pow(2, -(j - places[i - 1]), 3 ** i) for i in range(1, ks[j] + 1)]
            Tj = sum(ti & 1 for ti in t); b = (x0 >> j) & 1
            N1 = (Tj + rs[j] + N - b) // 2
            out.append((Tj, N, b, rs[j], N1)); N = N1
        return out
    a, c = columns(27, 7), columns(-5, 7)
    assert a[:5] == c[:5] and a[5][0] + a[5][1] == 3 == c[5][0] + c[5][1]
    assert (a[5][2], a[5][3], a[5][4]) == (0, 1, 2) and (c[5][2], c[5][3], c[5][4]) == (1, 0, 1)

    # A3: the first admissible rung time
    for pp, want in ((27, (8, 5)), (703, (65, 41)), (10087, (317, 200)), (35655, (485, 306))):
        assert first_admissible(pp) == want == first_admissible_brute(pp, 600), pp           # exact search agrees
    assert first_admissible(2 ** 40) == (17_087_915, 10_781_274)                             # the paper's 17,087,914 + 1
    assert first_admissible(2 ** 71) == (114_208_327_604, 72_057_431_991)                    # the paper's 2^71 length
    # the staircase: L_1(p) = L of the first candidate with p <= p_max(L, k), p_max = floor(1 / (3 (exp(gap/k) - 1)))
    stairs = admissible_staircase()
    assert [(m, pm) for m, k, pm in stairs[1:7]] == [(5, 5), (8, 31), (27, 146), (46, 386), (65, 1192), (149, 3342)]
    for pp in (27, 703, 10087, 35655, 99780, 99781, 2 ** 40):
        assert next(m for m, k, pm in stairs if pp <= pm) == first_admissible(pp)[0]
    below, exceptions = 0, []
    for pp in range(3, 1_000_001, 2):                    # tau < L_1 forces descent; tau >= L_1 forces nothing
        t, k, desc = first_crossing(pp)
        if t < next(m for m, kk, pm in stairs if pp <= pm):
            assert desc; below += 1
        else:
            exceptions.append(pp)
    # THE EXCEPTION SET of route Q on odd starts to 10^6 (a separate run to 4,000,001 finds no more):
    assert exceptions == [27, 31, 47, 63, 71, 91, 103, 111, 703, 1055]
    # control: at p = 10087 the first admissible time 317/200 is a semiconvergent (65 + 3*84)/(41 + 3*53)
    assert first_admissible(10087, semiconvergents=False) != (317, 200), "dropping semiconvergents not caught"

    # controls
    assert trips(lambda: check(1, 27, 60, flip_driver_at=20)), "wrong driver digit was not caught"
    assert trips(lambda: check(5, 123, 60, bad_phase=True)), "phase modulo the wrong power was not caught"
    xs, rs, ks, Cs, _ = run(1, 27, 30)
    assert any(Cs[j] - (2 ** j - 3 ** ks[j]) * 27 != 3 ** ks[j] * (xs[j] - 27) for j in range(1, 30)), "2^j/3^k exchange not caught"

    print(f"A1 interpolant + rational-cycle + betweenness, A2 phases/carry/driver: {runs} runs, {cols} columns, "
          f"5 systems, 0 violations ({floors} columns with N = floor(sum of phases)).")
    print("driver kappa: fixed point 0 = positive integers (round up), fixed point q = negative integers (round down),")
    print("             interior = 3x+q starts, halving modulo q with period ord_q(2).  Figure 8 column reproduced.")
    print(f"A3 first admissible rung time: L_1(2^40) = 17,087,915, L_1(2^71) = 114,208,327,604 (the paper's constants);")
    print(f"   odd starts 3..1,000,001: {below} have tau < L_1 (each descends, asserted); the exceptions are exactly {exceptions}.")
    print("controls trip: wrong driver digit, wrong phase modulus, exchanged 2^j / 3^k, convergents-only L_1.")
    print("ALL TRACK A IDENTITY CHECKS PASSED")


if __name__ == "__main__":
    main()
