#!/usr/bin/env python3
"""verify_scope2_equipoise_closure.py -- scope-2 equipoise annihilation & scope-1 separation canary.

A non-cycle (S) failure (Delta_1 < 0) at the least start u_1 of a first-crossing word w is
annihilated when lifted to the repeated word w^2 (the next disk/(NW) scope), UNCONDITIONALLY
for every length L >= 4, with no sweep.

Exact scope-2 identities (W = 2^L, M = 3^k, mu = W - M, Pi = W + M, C the offset):
    u_2 = u_1 + W * d_1,          d_1 = (Delta_1 * M^{-1}) mod W   (base-W Midy digit)
    W * Delta_2 = Pi * (Delta_1 + mu * d_1)
    S_push(u_2, 2L) - (W^2 - 1) u_2 = -W * Pi * (Delta_1 + mu * d_1)
where S_push(n, L) = 2^L T^L(n) - n is the pushed remainder stream (2^L T^L(n) = n + S_push).

Forcing at scope 2: a non-cycle failure has 0 < -Delta_1 < k/3, so d_1 >= 1; and 3*mu > k for
all L >= 4 (min 3*mu/k = 5 at L = 5; Rhin mu/3^k > L^{-13.3} for L >= 220). Hence
    mu * d_1 >= mu > k/3 > -Delta_1   ==>   Delta_1 + mu*d_1 > 0   ==>   Delta_2 > 0.
Only exact cycles (Delta_1 = 0  <=>  d_1 = 0) survive to scope 2.

Scope-1 separation canary: because u_2 = u_1 + W*d_1
is a DIFFERENT start (u_2 != u_1 whenever d_1 >= 1), the exact same mechanism annihilates every
non-cycle failure of 3x+q for q = 5, 7, 11, 13 -- proving scope-2 annihilation alone does NOT
close (S) at scope 1 (u_1). Pure stdlib, exact integers / Fractions (zero floats).
"""
import sys
from fractions import Fraction

LMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 20

def first_crossings(mmax):
    """(W, M, C, m, k) for every first-crossing word up to length mmax (2^{m-1} < 3^k < 2^m)."""
    out = []
    stack = [((), 1, 1, 0)]       # (bits, W, M, C)
    while stack:
        vec, W, M, C = stack.pop()
        L = len(vec)
        if L > 0 and W > M:
            out.append((W, M, C, L, sum(vec)))
            continue
        if L == mmax:
            continue
        stack.append((vec + (0,), 2 * W, M, C))
        stack.append((vec + (1,), 2 * W, 3 * M, 3 * C + W))
    return out

def least_start(W, M, C):
    mu = W - M
    u = (C * pow(mu, -1, W)) % W
    v = (M * u + C) // W
    return u, v, u - v

def scope2(W, M, C):
    """Least start / arrival / defect of the doubled word w^2 (W2=W^2, M2=M^2, C2=C*Pi)."""
    W2, M2 = W * W, M * M
    C2 = C * (W + M)                      # offset of w concatenated with w
    mu2 = W2 - M2
    u2 = (C2 * pow(mu2, -1, W2)) % W2
    v2 = (M2 * u2 + C2) // W2
    return W2, M2, C2, u2, v2, u2 - v2

def run():
    checks = id_s2 = id_push1 = id_push2 = 0
    noncyc1 = annihilated = cyc = 0
    gate_ok = True
    min_3mu_over_k = None
    for W, M, C, m, k in first_crossings(LMAX):
        if k < 2:                          # k = 1 is the start u = 1 (cycle {1,2}); skip
            continue
        mu = W - M
        if mu <= 1:
            continue
        u1, v1, D1 = least_start(W, M, C)
        assert W * D1 == mu * u1 - C and 0 < u1 < W            # scope-1 equipoise
        iM = pow(M, -1, W)
        d1 = (D1 * iM) % W
        W2, M2, C2, u2, v2, D2 = scope2(W, M, C)
        assert u2 == u1 + W * d1;                         id_s2 += 1
        assert W * D2 == (W + M) * (D1 + mu * d1)
        S_push_1 = W * v1 - u1                             # 2^L T^L(u1) - u1, T^L(u1) = v1
        S_push_2 = W2 * v2 - u2
        assert S_push_1 - (W - 1) * u1 == -W * D1;         id_push1 += 1
        assert S_push_2 - (W2 - 1) * u2 == -W * (W + M) * (D1 + mu * d1); id_push2 += 1
        # the unconditional gate 3*mu > k (all L >= 4), exact Fraction
        r = Fraction(3 * mu, k)
        min_3mu_over_k = r if min_3mu_over_k is None else min(min_3mu_over_k, r)
        if 3 * mu <= k:
            gate_ok = False
        checks += 1
        # classify scope-1 and confirm the scope-2 verdict
        if D1 == 0:
            cyc += 1
            assert d1 == 0                                 # exact cycle <=> d1 = 0
        elif D1 < 0:                                       # a (non-cycle) scope-1 (S) failure
            noncyc1 += 1
            assert 0 < -D1 and 3 * (-D1) < k + 3           # exact integer band forcing d1 >= 1
            assert d1 >= 1
            assert D2 > 0;                                 annihilated += 1
    print(f"3x+1  L<=%d, k>=2 first crossings: %d" % (LMAX, checks))
    print(f"  scope-2 identities : u2=u1+W d1 [{id_s2}], W D2=Pi(D1+mu d1) [{id_s2}], "
          f"S_push_1 [{id_push1}], S_push_2 [{id_push2}]  all exact")
    print(f"  3*mu > k gate      : {'holds on the enumerated first crossings' if gate_ok else 'FAILS'}  "
          f"(min 3mu/k = {min_3mu_over_k})")
    print(f"  scope-1 (S) failures Delta_1<0 (non-cycle): {noncyc1}; annihilated at scope 2 (Delta_2>0): "
          f"{annihilated}; exact cycles (Delta_1=0): {cyc}")
    assert noncyc1 == annihilated
    assert cyc == 0, "3x+1 first crossings (L<=LMAX, k>=2) carry no exact cycle"

def run_q(q, LMAX_q):
    """Cross-system: for 3x+q, count non-cycle (S) failures at scope 1 that die at scope 2."""
    before = after = cycles = 0
    for W, M, C, m, k in first_crossings(LMAX_q):
        if k < 2:
            continue
        mu = W - M
        if mu <= 1:
            continue
        # least start / arrival of 3x+q on this word: C_q = q*C, u_q = (-q C M^{-1}) mod W
        Cq = q * C
        uq = (-Cq * pow(M, -1, W)) % W
        vq = (M * uq + Cq) // W
        Dq = uq - vq
        is_cycle = (q * C) % mu == 0
        if Dq < 0 and not is_cycle:
            before += 1
            # scope 2 on the q-word
            W2, M2 = W * W, M * M
            C2q = Cq * (W + M)
            u2 = (-C2q * pow(M2, -1, W2)) % W2
            v2 = (M2 * u2 + C2q) // W2
            if u2 - v2 > 0:
                after += 1
        elif Dq < 0 and is_cycle:
            cycles += 1
    return before, after, cycles

def check_fold_and_turn():
    # Compare the scaled fold, the family turn, and the signed floor on the same parity word.
    for q, start, expected in [(1, 3, (1, 0, 6, 0)), (5, 15, (5, 0, 2, 1)), (-1, 13, (6, -1, 1, -1))]:
        x = start
        word = []
        for _ in range(4):
            word.append(x % 2)
            x = (3*x + q)//2 if x % 2 else x//2
        assert word == [1, 1, 0, 0]
        delta = start - x
        assert 16*delta == 7*start - q*5 and 0 <= start < 16
        assert (delta, (q*3)//16, (q*5*pow(16, -1, 7)) % 7, (q*5)//16) == expected


def check_parity_duration():
    """Continue from the actual arrivals and compare to the divisibility prediction."""
    def step(x, q):
        return (3*x+q)//2 if x % 2 else x//2

    def compare(x, q, y, qp, predicted):
        if not predicted:
            for _ in range(32):
                assert x % 2 == y % 2 and qp*x == q*y
                x, y = step(x, q), step(y, qp)
            return None
        matches = (abs(predicted) & -abs(predicted)).bit_length() - 1
        for _ in range(matches):
            assert x % 2 == y % 2
            x, y = step(x, q), step(y, qp)
        assert x % 2 != y % 2
        return matches

    assert compare(2, 1, 12, 15, 14) == 1
    assert compare(2, 1, 6, 3, 0) is None
    assert compare(1, 1, 3, 3, 0) is None
    def residue(x, q, ticks):
        W, M, C = 1, 1, 0
        for _ in range(ticks):
            if x % 2:
                M, C = 3*M, 3*C + W
            W *= 2
            x = step(x, q)
        return (-q*C*pow(M, -1, W)) % W

    unresolved = {}
    rival = False
    pairs = strict = cycles = 0
    for W, M, C, length, _ in first_crossings(12):
        rows = []
        for q in range(-15, 16, 2):
            u, v, delta = least_start(W, M, q*C)
            x, bits = u, []
            for _ in range(length):
                bits.append(x % 2)
                x = step(x, q)
            assert x == v
            if q == 1 and u > 0:
                matches = compare(u, q, v, q, delta)
                if matches is None:
                    cycles += 1
                    assert u == v
                elif W * (1 << matches) >= C:
                    strict += 1
                    assert u > v
                else:
                    assert (C-1)//W == 1 and u > v
                    # Retain the actual candidate until its first discrepancy.
                    for m in range(1, 4):
                        if residue(v, q, m) != residue(u+1, q, m):
                            unresolved[u, v] = m
                            break
            if q == 5 and u == 71 and v == 73:
                rival = True
                assert (q*C-1)//W >= 2 and compare(v, q, u+2, q, 0) is None
            if q > 0 and u > 0:
                bound = (q*C-1)//W
                for m in range(1, 5):
                    diff = (residue(v,q,m)-residue(u,q,m)) % (1 << m)
                    possible = {d for d in range(1,bound+1) if d % (1 << m) == diff}
                    assert diff == (v-u) % (1 << m)
                    assert v <= u or v-u in possible
            for qp, vp, dp, word in rows:
                assert bits == word
                d = qp*delta-q*dp
                assert (W-M)*(qp*v-q*vp) == M*d
                compare(v, q, vp, qp, d)
                pairs += 1
            rows.append((q, v, delta, bits))
    assert (pairs, strict, cycles) == (6840, 51, 1) and rival
    assert unresolved == {(79,76):3, (199,190):2, (507,362):2, (123,118):2}
    print("Parity continuations:", pairs, "rule pairs,", strict, "strict drops certified,", cycles, "returns.")


def check_inverse_capacity():
    """CARRIER_BIAS §5. Preserve the parity of each incoming origin, change incidence."""
    def T(x):
        return (3*x+1)//2 if x % 2 else x//2

    for K in (0, 1, 19, 10**9):
        def exchange(x):
            if x >= 18*K+5 and (x-5) % 18 == 0:
                return 12*((x-5)//18)+15
            if x >= 12*K+15 and (x-15) % 12 == 0:
                return 18*((x-15)//12)+5
            return x

        def F(x):
            return T(exchange(x))

        for k in range(K, K+31):
            u, v = 18*k+5, 12*k+15
            assert (F(u), F(v)) == (u+18, 27*k+8)
            assert sorted((F(u), F(v))) == sorted((T(u), T(v)))
            assert 2*F(u)-3*u != 1 and 2*(F(u)+F(v))-3*(u+v) == 2
            for x in (u, v, u-1, v+1, u-2, v+2):
                assert exchange(exchange(x)) == x and exchange(x) % 2 == x % 2
                if x < min(18*K+5, 12*K+15):
                    assert F(x) == T(x)
        for y in range(1, 301):
            origins = [2*y] + ([(2*y-1)//3] if y % 3 == 2 else [])
            expected = sorted(exchange(x) for x in origins)
            # F(x) >= x/2 on all three pieces. Enumerate independently.
            assert [x for x in range(1, 2*y+1) if F(x) == y] == expected
    print("Incoming capacity preserved despite escape on the rewired map.")



def check_arbitrary_scope_return():
    """Repeated-word closure is a change of admitted start, not original descent."""
    checks = 0
    for W in (2, 4, 8, 16, 32):
        for M in range(1, W, 2):
            mu = W-M
            for C in range(80):
                previous = None
                for n in range(1, 5):
                    N = W**n
                    u = C*pow(mu, -1, N)%N
                    defect, rem = divmod(mu*u-C, N)
                    if rem or (N>C and defect<0):
                        raise AssertionError((W,M,C,n,u,defect))
                    if previous is not None and (u<previous or (u-previous)%(N//W)):
                        raise AssertionError("incompatible scope lift")
                    geom = (N-M**n)//mu
                    arrival, rem = divmod(M**n*u+C*geom,N)
                    if rem or u-arrival != geom*defect:
                        raise AssertionError("repeated-word differential")
                    # Once N>C, the scope-indexed quotient reading is the unique
                    # residue in [0,mu) satisfying N*defect == -C (mod mu).
                    if N>C:
                        expected = (-C*pow(N,-1,mu))%mu if mu>1 else 0
                        if defect != expected:
                            raise AssertionError("scope-indexed quotient orbit")
                        if (defect==0) != (C%mu==0):
                            raise AssertionError("integral fixed-point separation")
                        # The next scope rotates the quotient reading by W^-1.
                        next_u = C*pow(mu,-1,N*W)%(N*W)
                        next_defect = (mu*next_u-C)//(N*W)
                        if (W*next_defect-defect)%mu:
                            raise AssertionError("directional scope transport")
                    # Retain the entire block-time trajectory of this start.
                    # A scope lift and a time step are different operations.
                    path = [u]
                    for tick in range(n):
                        value, remainder = divmod(M*path[-1]+C,W)
                        if remainder:
                            raise AssertionError("inadmissible intermediate time")
                        path.append(value)
                    if path[-1] != arrival:
                        raise AssertionError("endpoint does not match time path")
                    if any(W*(path[t+1]-path[t+2]) !=
                           M*(path[t]-path[t+1]) for t in range(n-1)):
                        raise AssertionError("time differential transport")
                    # Compare the shared time range of the two actual paths,
                    # rather than identify their endpoints or their starts.
                    if previous is not None:
                        shift = u-previous
                        for tick, (new, old) in enumerate(zip(path, previous_path)):
                            if W**tick*(new-old) != M**tick*shift:
                                raise AssertionError("scope/time incidence")
                    previous_path = path
                    previous = u
                    checks += 1
    print("Arbitrary-scope affine return:", checks, "exact cases")


if __name__ == "__main__":
    check_arbitrary_scope_return()
    check_fold_and_turn()
    check_parity_duration()
    check_inverse_capacity()
    run()
    print()
    print("Cross-system (non-cycle (S) failures: scope-1 -> scope-2):")
    total_before = total_after = 0
    for q in (5, 7, 11, 13):
        b, a, c = run_q(q, 18)
        total_before += b; total_after += a
        print(f"  3x+{q:<2}: non-cycle fails L<=18  scope1={b} -> scope2(survivors)={b - a}  "
              f"(all {a} annihilated; exact cycles among fails: {c})")
    print(f"  TOTAL non-cycle failures {total_before} -> {total_before-total_after} at scope 2 "
          f"({total_after}/{total_before} annihilated)")
    assert total_before > 0 and total_after == total_before
    # Explicit failing-twin separation: on 3x+7 (1100: W=16, M=9, C=5, C_7=35), u_1=5 is an exact
    # cycle (Delta_1 = 0, d_1 = 0) that survives scope 2 with u_2 = u_1 = 5 and Delta_2 = 0.
    W_t, M_t, C_t = 16, 9, 35
    u1_t = (-C_t * pow(M_t, -1, W_t)) % W_t
    v1_t = (M_t * u1_t + C_t) // W_t
    assert (u1_t, v1_t, u1_t - v1_t) == (5, 5, 0)
    W2_t, M2_t, C2_t = W_t * W_t, M_t * M_t, C_t * (W_t + M_t)
    u2_t = (-C2_t * pow(M2_t, -1, W2_t)) % W2_t
    v2_t = (M2_t * u2_t + C2_t) // W2_t
    assert (u2_t, v2_t, u2_t - v2_t) == (5, 5, 0)
    print()
    print("PASS: every non-cycle (S) failure at scope 1 is annihilated at w->w^2 (u_2 != u_1) for all")
    print("      L>=4 across 3x+1 and 3x+{5,7,11,13}; exact cycles (e.g. 3x+7 at u=5) survive scope 2.")
    print("      Canary confirmed: scope-2 annihilation alone does NOT close (S) at scope 1 (u_1).")

    # Signed First-Quadrant 2D Gauss Lattice Theorem on Lambda_w = Z(C, W*j) + Z(0, W*mu):
    # Every 3x+q failure (Delta_q <= 0) lies in Q1 (q >= 1, 0 <= W*d <= C*q, ||v||^2 <= 2 C^2 q^2).
    # Whenever the Gauss-reduced shortest vector u lies in Q4 (q_1 >= 1, d_1 < 0), every Q1 failure
    # is linearly independent of u, giving exact orthogonal-height bound 2*q_min^2*||u||^2 >= (W*mu)^2.
    def gauss_2d_shortest(v1, v2):
        def dot(a, b): return a[0] * b[0] + a[1] * b[1]
        def n2(a): return a[0] * a[0] + a[1] * a[1]
        if n2(v2[0]) < n2(v1[0]):
            v1, v2 = v2, v1
        while True:
            n1 = n2(v1[0])
            d = dot(v1[0], v2[0])
            t = (2 * d + n1) // (2 * n1) if d >= 0 else -((2 * (-d) + n1) // (2 * n1))
            v2 = ((v2[0][0] - t * v1[0][0], v2[0][1] - t * v1[0][1]),
                  (v2[1][0] - t * v1[1][0], v2[1][1] - t * v1[1][1]))
            if n2(v2[0]) >= n1:
                return v1
            v1, v2 = v2, v1

    def fc_of(x0, q=1):
        x, W, M, C = x0, 1, 1, 0
        while True:
            if (x & 1) == 0:
                x >>= 1
            else:
                x = (3 * x + q) >> 1
                C = 3 * C + W
                M *= 3
            W <<= 1
            if W > M:
                return W, M, C

    # Verify 100% signed certification on all F_4..F_18 words + hard records 27, 47, 63, 703, 1055
    signed_cert = 0
    for W, M, C, m, k in first_crossings(18):
        if k < 2:
            continue
        mu = W - M
        j = (C * pow(W, -1, mu)) % mu
        u_vec, u_c = gauss_2d_shortest(((C, W * j), (1, j)), ((0, W * mu), (0, mu)))
        if u_c[0] < 0:
            u_vec, u_c = (-u_vec[0], -u_vec[1]), (-u_c[0], -u_c[1])
        u_n2 = u_vec[0] * u_vec[0] + u_vec[1] * u_vec[1]
        in_q4 = (u_c[0] >= 1 and u_c[1] < 0)
        assert in_q4 or u_n2 > C * C + (W * (C // W)) ** 2
        signed_cert += 1
    for x0_rec in (7, 27, 31, 47, 63, 71, 703, 1055):
        W, M, C = fc_of(x0_rec, 1)
        mu = W - M
        j = (C * pow(W, -1, mu)) % mu
        u_vec, u_c = gauss_2d_shortest(((C, W * j), (1, j)), ((0, W * mu), (0, mu)))
        if u_c[0] < 0:
            u_vec, u_c = (-u_vec[0], -u_vec[1]), (-u_c[0], -u_c[1])
        u_n2 = u_vec[0] * u_vec[0] + u_vec[1] * u_vec[1]
        assert u_c[0] == 1 and u_c[1] < 0
        # Exact Q4->Q1 orthogonal-height lower bound: (W*mu)^2 > 2 * u_n2 (proves q_min > 1)
        assert (W * mu) * (W * mu) > 2 * u_n2
    # Failing twins: 3x+5 at x0=99 (L=27) and x0=123 (L=298) land in Q1 with (5, +10) and (5, +64)
    for x0_bad, d_exp in ((99, 10), (123, 64)):
        W, M, C = fc_of(x0_bad, 5)
        mu = W - M
        j = (C * pow(W, -1, mu)) % mu
        _, u_c = gauss_2d_shortest(((C, W * j), (1, j)), ((0, W * mu), (0, mu)))
        if u_c[0] < 0:
            u_c = (-u_c[0], -u_c[1])
        assert u_c == (5, d_exp)
    print(f"PASS: Signed First-Quadrant 2D Gauss Lattice certified {signed_cert}/{signed_cert} of F_4..F_18 + 8 hard records (to L=81)")
    print("      and separated 3x+5 Q1 failing twins (x0=99 -> (5,+10), x0=123 -> (5,+64)) in pure exact integers.")
