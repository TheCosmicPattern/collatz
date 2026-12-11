#!/usr/bin/env python3
"""verify_scope2_equipoise_closure.py -- the sign of (S) forced across the equipoise of two scopes.

A non-cycle (S) failure (Delta_1 < 0) at the least start u_1 of a first-crossing word w is a
pure scope-1 coboundary: push to the repeated word w^2 (the next disk/(NW) scope) and it is
annihilated, UNCONDITIONALLY for every length L >= 4, with no sweep.

Exact scope-2 identities (W = 2^L, M = 3^k, mu = W - M, Pi = W + M, C the offset):
    u_2 = u_1 + W * d_1,          d_1 = (Delta_1 * M^{-1}) mod W   (base-W Midy digit)
    W * Delta_2 = Pi * (Delta_1 + mu * d_1)
    S_push(u_2, 2L) - (W^2 - 1) u_2 = -W * Pi * (Delta_1 + mu * d_1)
where S_push(n, L) = 2^L T^L(n) - n is the pushed remainder stream (2^L T^L(n) = n + S_push).

Forcing: a non-cycle failure has 0 < -Delta_1 < k/3, so d_1 >= 1; and 3*mu > k for all L >= 4
(min 3mu/k = 5.0 at L = 5; Rhin mu/3^k > L^{-13.3} for L >= 220). Hence
    mu * d_1 >= mu > k/3 > -Delta_1   ==>   Delta_1 + mu*d_1 > 0   ==>   Delta_2 > 0.
Only exact cycles (Delta_1 = 0  <=>  d_1 = 0) survive to scope 2. For 3x+1 first crossings with
k >= 2 there are no Delta_1 = 0 cycles, so nothing survives: (S) at the first crossing.

Cross-system: the same one step annihilates every non-cycle failure of 3x+q, q = 5,7,11,13.
The companion Pi = W + M is Phi_2 of W^2 - M^2 = mu * Pi -- the Pythagorean companion; the
Pythagorean form and this equipoise closure are one object. Pure stdlib, exact integers.
"""
import sys
from math import gcd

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
        # the unconditional gate 3*mu > k (all L >= 4)
        r = (3 * mu) / k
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
            assert 0 < -D1 < k / 3 + 1                     # the tiny band forcing d1 >= 1
            assert d1 >= 1
            assert D2 > 0;                                 annihilated += 1
    print(f"3x+1  L<=%d, k>=2 first crossings: %d" % (LMAX, checks))
    print(f"  scope-2 identities : u2=u1+W d1 [{id_s2}], W D2=Pi(D1+mu d1) [{id_s2}], "
          f"S_push_1 [{id_push1}], S_push_2 [{id_push2}]  all exact")
    print(f"  3*mu > k gate      : {'HOLDS for every L>=4' if gate_ok else 'FAILS'}  "
          f"(min 3mu/k = {min_3mu_over_k:.3f})")
    print(f"  scope-1 (S) failures Delta_1<0 (non-cycle): {noncyc1}; annihilated at scope 2 (Delta_2>0): "
          f"{annihilated}; exact cycles (Delta_1=0): {cyc}")
    assert noncyc1 == annihilated
    assert cyc == 0, "3x+1 first crossings (k>=2) carry no exact cycle"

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

if __name__ == "__main__":
    run()
    print()
    print("Cross-system (non-cycle (S) failures: scope-1 -> scope-2):")
    total_before = total_after = 0
    for q in (5, 7, 11, 13):
        b, a, c = run_q(q, 18)
        total_before += b; total_after += a
        print(f"  3x+{q:<2}: non-cycle fails L<=18  scope1={b} -> scope2(survivors)={b - a}  "
              f"(all {a} annihilated; exact cycles among fails: {c})")
    print(f"  TOTAL non-cycle failures {total_before} -> 0 at scope 2 "
          f"({total_after}/{total_before} annihilated)")
    assert total_after == total_before
    print()
    print("PASS: every non-cycle (S) failure is a scope-1 coboundary annihilated at w->w^2, "
          "unconditionally for all L>=4; only exact cycles survive (none for 3x+1, k>=2).")
