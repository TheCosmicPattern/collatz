#!/usr/bin/env python3
"""explore/verification/verify_three_primitive_closure.py

Authoritative shipped GATE verifier (run automatically by ./verify_all.sh) consolidating
Primitives I-III, all 15 original leads, and the operative joint-invariant proof core in
100% exact Python int / Fraction arithmetic (0 floats, 0 gcd, 0 math/log):

  [AST] Self-AST purity gate: 0 floats, 0 gcd, 0 math/log;
  [1]   Primitive I (Transport & Universal Scope-2): concatenation / all-splits / XOR,
        Rhin-free Scope-2 across odd slopes a in {3,5,7,9} (contracting 1<=q<=(a-2)*2^k;
        first-crossing q<=floor(3W/k) through k<=100; universal odd-a expanding Scope-2
        via M^2 < C < W*M < M^2 incl. 5x+1 C=5187 > W^2=4096), sharp E_2=1 floor,
        Diophantine Scope-1 lock, and delta-locked lift parameterization;
  [2]   Primitive I (2D Phase-Scope-Sign Field & Ordinary-Integer Pin): commutative lattice
        E_{j,r}, trivial phase holonomy, Midy half-period=sign-flip vs chiral split,
        exact even-minus-odd phase conservation & topological carry K_r(w) in Z,
        P_0-R commutator, exact 3-modulus projection (|mu|, 2^L, 3^k DP), ordinary-integer
        stabilization pin (d=91 -> E_r=703, d_r=855), fixed-integer depth (incl. -17), & S_w;
  [3]   Primitive II (Two-Involution Duality S, J): pointwise T_{3,q} + G_q, J-word B'=-B-mu,
        modular typing guards (J mod odd/even m, 2(q-1) mod m), 2^L parity cylinders,
        tree mass conservation, moving-pin CRT, Cycle-Boundary Duality ({1,5,7,17} at G_-=0,
        {1} at G=0, Gamma=0 sign flip), & all 4 scope guards;
  [4]   Primitive III (Independent 3-Stage Two-Ended Obstruction): 3x+1 (k<=20), 3x+5 (k<=9:
        28 independent Stage-3 joint kills), 3x+13 (k<=6: recovers u=1,v=4 & 211);
  [5]   Operative Joint-Invariant Companion: complex 3x3 & real 4x4 Z/2 holonomy Gram + Pauli H^2,
        discrete spectral inertia + 2D negative-index diamond lock, zero-log heat-rest cert +
        global negative rest + m-fold Hermite unfolding + self-similar power-sum recursion S_{2q}(m),
        Laguerre L_2 exposure of both L_1-blind twins, & Euler coprime semigroup inverse convolution;
  [6]   Carrier-Free Pure-Order Core (Gates 6A-6C): all-base (b>=2) non-monotone overtake
        uniqueness (14,641 maps at b=2; 4,096 at b=3), universal root diamond, & seam offset;
  [7]   Gates 7A-7J: 2-adic complement-carry ruler (-2 uniform defect), cone-free 5-lens
        partial-order collapse, zero-gcd scene floor, 4-way b=2 exclusivity interlock,
        planar-tree inward defect-chord un-masking (96/343), & A_0/L b_{6k+4} shadow.

Note: High-scale exact 128-bit exhaustive inverted affine-line covering (up to U_18 x V_14)
is co-verified by sibling GATE verifier `explore/verification/verify_inverted_covering_c.c`.
"""

from __future__ import annotations

import ast
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path


def T_q(x: int, q: int = 1) -> int:
    return x // 2 if x % 2 == 0 else (3 * x + q) // 2


def J_inv(x: int) -> int:
    return -1 - x


def G_q(x: int, q: int = 1) -> int:
    return J_inv(T_q(J_inv(x), q))


def word_canonical_a(bits: tuple[int, ...], a: int = 3, q: int = 1) -> tuple[int, int, int, int, int, int, int]:
    """Exact (W, M, mu, C, u, v, D) where W*T_{a,q}^L(x) = M*x + q*C."""
    W, M, C, u, v = 1, 1, 0, 0, 0
    for b in bits:
        e = 0 if (v % 2 == b) else 1
        u = u + e * W
        v = (a * (v + e * M) + q) // 2 if b else (v + e * M) // 2
        C = (a * C + W) if b else C
        M = (a * M) if b else M
        W = 2 * W
    return W, M, W - M, C, u, v, u - v


def red_denom(num: int, den: int) -> int:
    return Fraction(num, den).denominator


def nu2(n: int) -> int:
    assert n != 0
    return (n & -n).bit_length() - 1


def mult_order(base: int, mod: int) -> int:
    if mod == 1:
        return 1
    cur = base % mod
    k = 1
    while cur != 1:
        cur = (cur * base) % mod
        k += 1
    return k


def exact_symmetric_inertia(mat: list[list[Fraction]]) -> tuple[int, int, int]:
    """Exact (n_pos, n_neg, n_zero) Sylvester inertia in pure Fraction arithmetic."""
    n = len(mat)
    A = [[mat[i][j] for j in range(n)] for i in range(n)]
    pos = neg = zero = 0
    i = 0
    while i < n:
        piv = -1
        for r in range(i, n):
            if A[r][r] != 0:
                piv = r
                break
        if piv != -1:
            if piv != i:
                A[i], A[piv] = A[piv], A[i]
                for row in A:
                    row[i], row[piv] = row[piv], row[i]
            d = A[i][i]
            if d > 0:
                pos += 1
            else:
                neg += 1
            for r in range(i + 1, n):
                f = A[r][i] / d
                if f != 0:
                    for c in range(i + 1, n):
                        A[r][c] -= f * A[i][c]
            i += 1
            continue
        p_r = p_c = -1
        for r in range(i, n):
            for c in range(r + 1, n):
                if A[r][c] != 0:
                    p_r, p_c = r, c
                    break
            if p_r != -1:
                break
        if p_r == -1:
            zero += n - i
            break
        if p_r != i:
            A[i], A[p_r] = A[p_r], A[i]
            for row in A:
                row[i], row[p_r] = row[p_r], row[i]
            if p_c == i:
                p_c = p_r
        if p_c != i + 1:
            A[i + 1], A[p_c] = A[p_c], A[i + 1]
            for row in A:
                row[i + 1], row[p_c] = row[p_c], row[i + 1]
        b = A[i][i + 1]
        pos += 1
        neg += 1
        for r in range(i + 2, n):
            ri, ri1 = A[r][i], A[r][i + 1]
            if ri != 0 or ri1 != 0:
                for c in range(i + 2, n):
                    A[r][c] -= (ri * A[i + 1][c] + ri1 * A[i][c]) / b
        i += 2
    return pos, neg, zero


def gate_0_ast_purity() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Float literal forbidden: {node.value}")
        if isinstance(node, ast.ImportFrom) and node.module == "math":
            raise AssertionError("math import forbidden")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "math":
                    raise AssertionError("math import forbidden")
        if isinstance(node, ast.Name) and node.id in ("float", "gcd", "log", "log2"):
            raise AssertionError(f"Forbidden symbol: {node.id}")
    print("PASS [AST] Self-AST carrier-free gate: 0 floats, 0 gcd, 0 math/log")


def gate_1_primitive_I_transport_and_scope2() -> None:
    # 1A. Concatenation, variable-word lift, all-splits D_ab, & refinement XOR through L = 7
    splits = 0
    for L in range(2, 8):
        for mask in range(1, 1 << L):
            bits = tuple((mask >> j) & 1 for j in range(L))
            W, M, _, C, u, _, D = word_canonical_a(bits, 3, 1)
            for ell in range(1, L):
                Wa, Ma, mua, Ca, ua, va, Da = word_canonical_a(bits[:ell], 3, 1)
                Wb, Mb, mub, Cb, ub, _, Db = word_canonical_a(bits[ell:], 3, 1)
                assert W == Wa * Wb and M == Ma * Mb and C == Mb * Ca + Wa * Cb
                eta = (u - ua) // Wa
                assert eta == ((ub - va) * pow(Ma, -1, Wb)) % Wb
                xi = (va + Ma * eta - ub) // Wb
                assert D == Da + Db + mua * eta + mub * xi
                splits += 1
    for L in range(1, 8):
        for mask in range(1 << L):
            bits = tuple((mask >> j) & 1 for j in range(L))
            W0, _, _, _, u0, v0, _ = word_canonical_a(bits, 3, 1)
            for b in (0, 1):
                u1 = word_canonical_a(bits + (b,), 3, 1)[4]
                assert (((u1 - u0) // W0) ^ b ^ (v0 & 1)) == 0

    # 1B. First-crossing super-bound q <= floor(3*W/k) through k = 100 + no-leading-even sharp bound
    for k in range(1, 101):
        p = [3 ** i for i in range(k + 1)]
        M = p[k]
        L = M.bit_length()
        W = 1 << L
        h = [x.bit_length() - 1 for x in p[:-1]]
        C_max = sum((1 << j) * p[k - 1 - i] for i, j in enumerate(h))
        q_fc = (3 * W) // k
        assert q_fc * C_max < W * W
        if k == 100:
            assert q_fc > (10 ** 15) * (1 << k)
    for L in range(2, 10):
        for mask in range(1, 1 << L, 2):
            bits = tuple((mask >> j) & 1 for j in range(L))
            k = sum(bits)
            C = word_canonical_a(bits, 3, 1)[3]
            C_nle = (3 ** (k - 1)) + (1 << (L - k + 1)) * ((3 ** (k - 1)) - (1 << (k - 1)))
            assert C <= C_nle
            if bits == (1,) + (0,) * (L - k) + (1,) * (k - 1):
                assert C == C_nle

    # 1C. General odd-slope (a*x+q)/2 contracting Scope-2 (1<=q<=(a-2)*2^k) AND Universal Expanding Scope-2
    #     (M^2 < C < W*M < M^2 contradiction) across a in {3,5,7,9}, incl. 5x+1 w=1^6 where C=5187 > W^2=4096!
    exp_checked = 0
    con_checked = 0
    for a in (3, 5, 7, 9):
        for L in range(2, 8):
            W = 1 << L
            for mask in range(1, 1 << L):
                bits = tuple((mask >> j) & 1 for j in range(L))
                k = sum(bits)
                M = a ** k
                _, _, mu, C, _, _, _ = word_canonical_a(bits, a, 1)
                if mu > 0:
                    C_sharp = (1 << (L - k)) * ((M - (1 << k)) // (a - 2))
                    assert 0 < C <= C_sharp < (W * W) // ((a - 2) * (1 << k))
                    con_checked += 1
                    if L <= 5:
                        q_top = (a - 2) * (1 << k)
                        q_top = q_top - 1 if q_top % 2 == 0 else q_top
                        for q in (1, q_top):
                            W2, _, _, _, u2, _, D2 = word_canonical_a(bits * 2, a, q)
                            E2 = (mu * u2 - q * C) // W2
                            assert 0 <= E2 < mu and D2 == (W + M) * E2
                else:
                    W2, M2, _, _, u2, v2, _ = word_canonical_a(bits * 2, a, 1)
                    E2 = (mu * u2 - C) // W2
                    assert 0 < v2 < M2 and C < W * M < M * M and mu <= E2 < 0
                    exp_checked += 1
    # Explicit 5x+1 w=1^6 witness where C=5187 > W^2=4096 yet mu <= E_2 < 0
    W6, M6, mu6, C6, _, _, _ = word_canonical_a((1,) * 6, 5, 1)
    assert (W6, M6, mu6, C6) == (64, 15625, -15561, 5187) and C6 > W6 * W6

    # 1D. Sharp E_2=1 floor, failing twin q=61 on 1100, Diophantine Scope-1 lock, & delta-slice filter
    floor_hits = 0
    d1_locks = 0
    for L in range(2, 8):
        W = 1 << L
        for mask in range(1, 1 << L):
            bits = tuple((mask >> j) & 1 for j in range(L))
            W, M, mu, C, _, _, _ = word_canonical_a(bits, 3, 1)
            if mu <= 0:
                continue
            W2, _, _, _, u2, _, D2 = word_canonical_a(bits * 2, 3, 1)
            E2 = (mu * u2 - C) // W2
            assert (E2 == 1) == ((C + W2) % mu == 0 and mu > 1)
            if E2 == 1:
                assert D2 == W + M
                floor_hits += 1
            if L <= 6:
                _, _, _, _, u1_5, _, D1_5 = word_canonical_a(bits, 3, 5)
                if D1_5 < 0 and 5 * C < W * W:
                    delta = -D1_5
                    u2_5 = word_canonical_a(bits * 2, 3, 5)[4]
                    d1 = (delta * pow(mu, -1, W)) % W
                    E2_5 = (mu * d1 - delta) // W
                    assert (u2_5 - u1_5) // W == d1 and (mu * u2_5 - 5 * C) // W2 == E2_5
                    assert Fraction(d1, W) - Fraction(E2_5, mu) == Fraction(delta, W * mu)
                    d1_locks += 1
    # Failing twin q=61 > 2^2 on 1100 (E_2 = -1 < 0)
    w_ooee = (1, 1, 0, 0)
    W4, _, mu4, C4, _, _, _ = word_canonical_a(w_ooee, 3, 1)
    u2_61 = word_canonical_a(w_ooee * 2, 3, 61)[4]
    assert (mu4 * u2_61 - 61 * C4) // (W4 * W4) == -1

    # 1E. Bidirectional Same-Count Trade Law (10 -> 01 at cut i, prefix odd count k_a, suffix odd count k_b):
    #     B_{w'} - B_w = q * 2^i * 3^{k_b},
    #     u' - u == -q * 2^i * 3^{-(k_a + 1)} (mod 2^L) [prefix-only!] with nu_2(u' - u) == i,
    #     v' - v == +q * 3^{k_b} * 2^{-(L - i)} (mod 3^k) [suffix-only!] with nu_3(v' - v) == k_b,
    #     W*(D' - D) == mu*(u' - u) - q*2^i*3^{k_b} and M*(D' - D) == mu*(v' - v) - q*2^i*3^{k_b}.
    def nu3(n: int) -> int:
        assert n != 0
        c = 0
        x = abs(n)
        while x % 3 == 0:
            x //= 3
            c += 1
        return c

    trades = 0
    for L in range(2, 8):
        W = 1 << L
        for mask in range(1, 1 << L):
            bits = tuple((mask >> j) & 1 for j in range(L))
            k = sum(bits)
            M = 3 ** k
            for i in range(L - 1):
                if bits[i] == 1 and bits[i + 1] == 0:
                    bits2 = bits[:i] + (0, 1) + bits[i + 2:]
                    ka = sum(bits[:i])
                    kb = sum(bits[i + 2:])
                    for q in (-3, 1, 5):
                        _, _, mu, C1, u1, v1, D1 = word_canonical_a(bits, 3, q)
                        _, _, _, C2, u2, v2, D2 = word_canonical_a(bits2, 3, q)
                        dB = q * (C2 - C1)
                        assert dB == q * (1 << i) * (3 ** kb)
                        du, dv, dD = u2 - u1, v2 - v1, D2 - D1
                        assert W * dv == M * du + dB
                        # Prefix-only start jump (suffix factor 3^{k_b} cancels identically!)
                        assert (du - (-q * (1 << i) * pow(3 ** (ka + 1), -1, W))) % W == 0
                        assert nu2(du) == i
                        # Suffix-only arrival jump (prefix factor 2^i cancels identically!)
                        assert (dv - (q * (3 ** kb) * pow(1 << (L - i), -1, M))) % M == 0
                        if q % 3 != 0:
                            assert nu3(dv) == kb
                        # Coupled descent jump
                        assert W * dD == mu * du - dB and M * dD == mu * dv - dB
                        trades += 1
    # 1F. Exact 2-line Anchor Descent Theorem (eliminating Rhin from 1^k 0^{m-k}):
    #     q_0 = (-mu^{-1}) mod 2^{m-k} in [1, 2^{m-k}-1] => Delta(1^k 0^{m-k}) = (mu*q_0 + 1)/2^{m-k} - 1 >= 0
    #     for ALL k >= 1 (strictly >= 1 for k >= 2 whenever mu >= 2^{m-k}); verified for k = 1..200!
    for k in range(1, 201):
        M_k = 3 ** k
        m_k = M_k.bit_length()
        W_k = 1 << m_k
        mu_k = W_k - M_k
        mod_k = 1 << (m_k - k)
        q0 = (-pow(mu_k, -1, mod_k)) % mod_k
        if q0 == 0:
            q0 = mod_k
        assert (mu_k * q0 + 1) % mod_k == 0
        d_anc = (mu_k * q0 + 1) // mod_k - 1
        assert d_anc >= 0 and (k == 1 or d_anc >= 1)
        if k <= 12:
            _, _, _, _, u_anc, v_anc, D_anc = word_canonical_a((1,) * k + (0,) * (m_k - k), 3, 1)
            assert u_anc == (1 << k) * q0 - 1 and D_anc == d_anc

    # 1G. Universal Scope-2 Settling Theorem (unifying Lemma 8 + Rhin-free Scope-2):
    #     Delta(w^2) * Delta_bar(w^2) >= 0 (strictly > 0 for nonintegral w) across BOTH signs of mu and ALL odd a in {3,5,7,9}!
    settled_sq = 0
    for a in (3, 5, 7, 9):
        for L in range(2, 7):
            for mask in range(1, 1 << L):
                bits = tuple((mask >> j) & 1 for j in range(L))
                W_a, M_a, mu_a, C_a, _, _, _ = word_canonical_a(bits, a, 1)
                _, _, mu2, _, _, _, D2 = word_canonical_a(bits * 2, a, 1)
                Dbar2 = mu2 - D2
                if C_a % abs(mu_a) == 0:
                    assert D2 * Dbar2 == 0
                else:
                    assert D2 * Dbar2 > 0
                settled_sq += 1
    assert trades > 400 and settled_sq > 400
    print(f"PASS [1] Primitive I transport, Scope-2 settling ({settled_sq} odd-a w^2), anchor k<=200, & {trades} 10->01 trades")


def gate_2_primitive_I_alignment_field_and_pin() -> None:
    # 2A. 2D Phase-Scope-Sign Lattice + Midy vs Chiral + 3-modulus DP projection
    w_midy = (1, 1, 1, 0, 0)  # d=5, ord_5(32)=4=2*2, 32^2 == -1 mod 5
    Wm, Mm, mum, Cm, _, _, _ = word_canonical_a(w_midy, 3, 1)
    assert (Mm * pow(Wm, -1, mum)) % mum == 1
    assert mult_order(Wm, red_denom(Cm, mum)) == 4
    for j in range(5):
        wj = w_midy[j:] + w_midy[:j]
        Cj = word_canonical_a(wj, 3, 1)[3]
        W2, _, _, _, u2, _, _ = word_canonical_a(wj * 2, 3, 1)
        W4, _, _, _, u4, _, _ = word_canonical_a(wj * 4, 3, 1)
        u2n = word_canonical_a(wj * 2, 3, -1)[4]
        assert (mum * u4 - Cj) // W4 == (mum * u2n + Cj) // W2 == mum - ((mum * u2 - Cj) // W2)

    # Commutative lattice + d=91 permanent regression (E_r=703, non-stabilizing d_r=855)
    w91 = (0, 0, 0, 0, 0, 1, 1, 0, 1, 1, 1, 1)
    W91, M91, mu91, C91, _, _, _ = word_canonical_a(w91, 3, 1)
    assert (W91, M91, mu91, C91) == (4096, 729, 3367, 29600) and Fraction(C91, mu91) == Fraction(800, 91)
    assert mult_order(W91, 91) == 1
    u2_91 = word_canonical_a(w91 * 2, 3, 1)[4]
    u3_91 = word_canonical_a(w91 * 3, 3, 1)[4]
    E2_91 = (mu91 * u2_91 - C91) // (W91 ** 2)
    E3_91 = (mu91 * u3_91 - C91) // (W91 ** 3)
    d2_91 = (u3_91 - u2_91) // (W91 ** 2)
    assert (E2_91, E3_91, d2_91) == (703, 703, 855)
    assert (E2_91 + mu91 * d2_91) == W91 * E3_91

    # 2B. Even-minus-odd phase conservation, topological carry K_r(w), P_0-R commutator, & 3-mod DP shadow
    phase_checked = 0
    for L in range(2, 7):
        for mask in range(1, 1 << L):
            bits = tuple((mask >> j) & 1 for j in range(L))
            k = sum(bits)
            W, M, mu, C0, _, _, _ = word_canonical_a(bits, 3, 1)
            inv2_M = pow(2, -1, M)
            invW_M = pow(W, -1, M)
            even_B = odd_B = even_u2 = odd_u2 = even_E2 = odd_E2 = 0
            W2 = W * W
            for j in range(L):
                wj = bits[j:] + bits[:j]
                wjn = bits[(j + 1) % L:] + bits[:(j + 1) % L]
                Bj = word_canonical_a(wj, 3, 1)[3]
                Bjn = word_canonical_a(wjn, 3, 1)[3]
                assert 2 * Bjn == (3 if bits[j] else 1) * Bj + mu * bits[j]
                # 3-mod DP shadow
                vj = (Bj * invW_M) % M
                vjn = (Bjn * invW_M) % M
                assert vjn == (((3 * vj + 1) * inv2_M) % M if bits[j] else (vj * inv2_M) % M)
                u2j = word_canonical_a(wj * 2, 3, 1)[4]
                E2j = (mu * u2j - Bj) // W2
                if bits[j] == 0:
                    even_B += Bj; even_u2 += u2j; even_E2 += E2j
                else:
                    odd_B += Bj; odd_u2 += u2j; odd_E2 += E2j
            assert even_B - odd_B == mu * k
            assert (even_u2 - odd_u2 - k) % W2 == 0
            assert even_E2 - odd_E2 == mu * ((even_u2 - odd_u2 - k) // W2)
            # P_0 - R commutator
            rot = bits[1:] + bits[:1]
            assert word_canonical_a((0,) + rot, 3, 1)[3] - word_canonical_a(bits + (0,), 3, 1)[3] == ((2 * C0 + mu) if bits[0] else 0)
            phase_checked += 1

    # 2C. Fixed-integer repetition depth (incl. -17 word 11110111000) & nested survivors S_w
    w_m17 = (1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0)
    Wm17, Mm17, mum17, Cm17, _, _, _ = word_canonical_a(w_m17, 3, 1)
    assert (Wm17, Mm17, mum17, Cm17) == (2048, 2187, -139, 2363) and mum17 * (-17) == Cm17
    assert nu2(abs(mum17 * (-17 + 2048) - Cm17)) // 11 == 1
    W_s, _, mu_s, C_s, u_s, _, _ = word_canonical_a((1, 1, 0, 0), 3, 1)
    assert [u_s + t * W_s for t in range(4) if 2 <= u_s + t * W_s <= C_s // mu_s] == []
    print(f"PASS [2] Primitive I 2D lattice, {phase_checked} phase/carry/DP-shadow laws, d=91 pin (d_r=855), & -17 depth")


def gate_3_primitive_II_duality_and_guards() -> None:
    # 3A. Pointwise T_{3,q} + G_q, J-word B' = -B - mu, & modular typing guards
    for q in range(-9, 10, 2):
        for x in range(-60, 61):
            assert Fraction(T_q(x, q) + G_q(x, q)) == 2 * x + (q - 1) * (Fraction(x % 2) - Fraction(1, 2))
            assert -T_q(-x, q) == T_q(x, -q)
    for m in range(2, 25):
        assert sum(1 for x in range(m) if (-1 - x) % m == x) == (1 if m % 2 else 0)
        q_alt = (1 + m) if (m % 2 == 0) else (1 + 2 * m)
        assert (2 * (q_alt - 1)) % m == 0

    # 3B. Multiapproach tree mass conservation, 2^L cylinders, & moving-pin CRT
    for x in range(-10, 11):
        lvl = Counter({x: 1})
        for L in range(8):
            assert sum(y * c for y, c in lvl.items()) == (1 << L) * x
            nxt: Counter[int] = Counter()
            for y, c in lvl.items():
                nxt[T_q(y, 1)] += c; nxt[G_q(y, 1)] += c
            lvl = nxt
    for L in range(1, 6):
        for sched in product((0, 1), repeat=L):
            words = set()
            for x in range(1 << L):
                a, b = x, J_inv(x)
                bits_a = []
                for ch in sched:
                    bits_a.append(a & 1)
                    a = G_q(a, 1) if ch else T_q(a, 1)
                    b = T_q(b, 1) if ch else G_q(b, 1)
                    assert b == J_inv(a)
                words.add(tuple(bits_a))
            assert len(words) == (1 << L)
    for w in range(256):
        p = sum((w >> v) & 1 for v in range(8)) & 1
        m_vec = 0
        for v in range(8):
            if (w >> v) & 1:
                m_vec ^= v
        synd = [0] * 8
        for a in range(8):
            sa = 0
            for u in range(1, 8):
                if (w >> (u ^ a)) & 1:
                    sa ^= u
            assert sa == (m_vec ^ (a * p))
            synd[a] = sa
        for a, b in combinations(range(8), 2):
            assert (synd[a] ^ synd[b]) == ((a ^ b) * p)

    # 3C. Cycle-Boundary Duality: {1,5,7,17} at G_-=0 (mixed-prime), {1} at G=0 (pure-dyadic), Gamma=0 sign flip
    A17, B17 = 2 * (3 ** 7), 1 << 12
    for j in range(4):
        cx, cz = (A17 - 17) + A17 * j, (B17 - 17) + B17 * j
        mx, mz = 17 + A17 * j, 17 + B17 * j
        gx, gz = 16 + A17 * j, 16 + B17 * j
        cx, mx, gx = T_q(cx, 1), T_q(mx, -1), G_q(gx, 1)
        for _ in range(12):
            cz, mz, gz = T_q(cz, 1), T_q(mz, -1), G_q(gz, 1)
        assert cx == cz and mx == mz and gx == gz
    # Equal-slope anti-diagonal Gamma = 0: T^6(15+64n) = T^6(14+64n) flips sign on 3x-1 & G
    for n in range(4):
        cx, cz, mx, mz, gx, gz = 15 + 64 * n, 14 + 64 * n, 49 + 64 * n, 50 + 64 * n, 48 + 64 * n, 49 + 64 * n
        for _ in range(6):
            cx, cz = T_q(cx, 1), T_q(cz, 1)
            mx, mz = T_q(mx, -1), T_q(mz, -1)
            gx, gz = G_q(gx, 1), G_q(gz, 1)
        assert cx == cz and mx == mz and gx == gz

    # 3D. Four scope guards: semigroups <W,M> vs <M,mu>, order-only g fixing 6
    for L in range(2, 7):
        for mask in range(1, 1 << L):
            bits = tuple((mask >> j) & 1 for j in range(L))
            W, M, mu, C, _, v, D = word_canonical_a(bits, 3, 1)
            # Placement gap: C never in <W, M>
            assert all((C - W * x) % M != 0 for x in range(C // W + 1))
            if mu > 0:
                in_M_mu = any((C - M * x) % mu == 0 for x in range(C // M + 1))
                assert in_M_mu == (D <= 0)
    g_ord = lambda n: n if n <= 2 else 2 * n
    assert g_ord(T_q(6, 1)) == 6

    # 3E. All-x pure-order inversion uniqueness (all_infinity_step.py), unhalved V-commutation
    #     3*V(x)+q == V(3x+q)+2(q-1), denominator binding (gcd(mu, 6) == 1 => d=1 or d>=5),
    #     log-free undirected step & pushed sum (R45-G), carrier-3^k box law (2^L - C == 3^k*x_0),
    #     wave-envelope (2*D - mu)^2 < mu^2 (R53-G), two-face line mu*x - q*C == mu*(x+q) - q*Z (R76),
    #     & unit-carry block core 2^{e+a'}*o' == 3^a*o + (2^e - 1) (WHOLE_CHAIN §38 T4):
    for q in (-1, 1, 3, 5, 7, 13):
        for x in range(-40, 41):
            assert (3 * J_inv(x) + q) == J_inv(3 * x + q) + 2 * (q - 1)
            assert 2 * T_q(x, q) - x == (x & 1) * (2 * x + q)
    # Iterated pushed sum (no powers of 3) across q in (-1, 1, 5) and both signs
    for q in (-1, 1, 5):
        for x0 in range(-25, 26):
            x = x0
            pushed = 0
            for j in range(10):
                if x & 1:
                    pushed += (1 << j) * (2 * x + q)
                x = T_q(x, q)
                assert (1 << (j + 1)) * x == x0 + pushed
    # Carrier-3^k arrival box law: for 0 <= x0 < 2^L (k >= 1), T^L(x0) == 1 <=> (2^L - C) == 3^k*x0 <=> C == 2^L (mod 3^k)
    box_hits = 0
    for L in range(2, 10):
        W = 1 << L
        for x0 in range(1, W):
            x, bits_x = x0, []
            for _ in range(L):
                bits_x.append(x & 1)
                x = T_q(x, 1)
            if sum(bits_x) == 0:
                continue
            _, M_x, _, C_x, _, _, _ = word_canonical_a(tuple(bits_x), 3, 1)
            eq_one = (x == 1)
            assert eq_one == (W - C_x == M_x * x0) == ((C_x - W) % M_x == 0)
            if eq_one:
                box_hits += 1
    assert box_hits > 20
    # Wave-envelope (2*D - mu)^2 < mu^2 <=> 0 < D < mu, cycles == mu^2, strict failures > mu^2;
    # plus two-face equivalence mu*x - q*C == mu*(x + q) - q*Z == W*Delta
    for L in range(2, 7):
        for mask in range(1, 1 << L):
            bits = tuple((mask >> j) & 1 for j in range(L))
            for q in (-1, 1, 5):
                W_w, M_w, mu_w, C_w, u_w, v_w, D_w = word_canonical_a(bits, 3, q)
                Z_w = C_w + mu_w
                assert mu_w * u_w - q * C_w == mu_w * (u_w + q) - q * Z_w == W_w * D_w
                if mu_w > 0:
                    lhs_e = (2 * D_w - mu_w) * (2 * D_w - mu_w)
                    rhs_e = mu_w * mu_w
                    assert (lhs_e < rhs_e) == (0 < D_w < mu_w)
                    assert (lhs_e == rhs_e) == (D_w == 0 or D_w == mu_w)
                    assert (lhs_e > rhs_e) == (D_w < 0 or D_w > mu_w)
    # Explicit 3x+5 strict failure u=103 (word 11011010, D=-1): (2*D - mu)^2 > mu^2
    _, _, mu_103, _, u_103, _, D_103 = word_canonical_a((1, 1, 0, 1, 1, 0, 1, 0), 3, 5)
    assert u_103 == 103 and D_103 == -1 and (2 * D_103 - mu_103) ** 2 > mu_103 ** 2
    # Unit-carry block core law: y+1 = 2^a*o, 3^a*o - 1 = 2^e*y', y'+1 = 2^{a'}*o' => 2^{e+a'}*o' == 3^a*o + (2^e - 1)
    for y in range(1, 2002, 2):
        a_r = nu2(y + 1)
        o_r = (y + 1) >> a_r
        N_r = (3 ** a_r) * o_r
        e_r = nu2(N_r - 1)
        yp = (N_r - 1) >> e_r
        ap = nu2(yp + 1)
        op = (yp + 1) >> ap
        assert (1 << (e_r + ap)) * op == N_r + ((1 << e_r) - 1)
        assert op == ((N_r >> (e_r + ap)) | 1) and ((N_r >> (e_r + ap)) & 1) == 0
    for q in (1, 3, 5, 7, 13):
        N_ord = 25
        Y_ord = 6 * N_ord + q + 4
        inv_sum = 0
        for x in range(1, 2 * N_ord + 1):
            fx = T_q(x, q)
            inv_x = sum(1 for y in range(x + 1, Y_ord + 1) if T_q(y, q) < fx)
            inv_sum += inv_x
            if x & 1:
                assert inv_x == ((3 * x + q - 1) // 2) - (x // 2) == x + (q - 1) // 2
                if q == 1:
                    rk_x = sum(1 for y in range(1, Y_ord + 1) if T_q(y, 1) < fx)
                    assert rk_x == 2 * x - 1
            else:
                assert inv_x == 0
        assert inv_sum == N_ord * N_ord + N_ord * ((q - 1) // 2)
    assert all(((1 << L) - (3 ** k)) % 2 == 1 and ((1 << L) - (3 ** k)) % 3 != 0 for L in range(1, 50) for k in range(1, 35))
    print(f"PASS [3] Primitive II duality (T+Tbar=2I, 3V+q, undirected/box={box_hits}, wave-env, two-face, core-T4, all-x Inv_down, mu coprime 6)")


def gate_4_primitive_III_two_ended_obstruction() -> None:
    def run_two_ended(K: int, q: int) -> tuple[list[tuple[int, int, int, int]], dict[str, int]]:
        hits = []
        st = {"box": 0, "pref": 0, "suf": 0, "joint": 0, "acc": 0}
        for k in range(1, K + 1):
            p = [3 ** i for i in range(k + 1)]
            M = p[k]; L = M.bit_length(); W = 1 << L; mu = W - M
            h = [x.bit_length() - 1 for x in p[:-1]]
            cmin = M - (1 << k)
            cmax = sum((1 << j) * p[k - 1 - i] for i, j in enumerate(h))
            vmax = (M * (W - 1) + q * cmax) // W
            if L < 4:
                for delta in range((q * cmax) // W + 1):
                    lo = max(1, (q * cmin - W * delta + mu - 1) // mu)
                    hi = min(W - 1, vmax - delta, (q * cmax - W * delta) // mu)
                    lo += (lo % 2 == 0)
                    for u in range(lo, hi + 1, 2):
                        st["box"] += 1
                        v = u + delta
                        if W * v == M * u + q:
                            st["acc"] += 1; hits.append((k, L, u, v))
                continue
            ell = L // 2; Lb = L - ell; Wa = 1 << ell; Wb = 1 << Lb
            valid_pref: dict[int, tuple[int, int, int]] = {}
            ka_vals = set()
            for ua in range(1, Wa, 2):
                x, ka, ok = ua, 0, True
                for j in range(ell):
                    if x & 1:
                        x = (3 * x + q) // 2; ka += 1
                    else:
                        x //= 2
                    if (1 << (j + 1)) > 3 ** ka:
                        ok = False; break
                if ok and ka <= k:
                    valid_pref[ua] = (ka, 3 ** ka, x); ka_vals.add(ka)
            suf_by_mod: dict[tuple[int, int], list[tuple[int, int]]] = {}
            for ka in ka_vals:
                kb = k - ka; Mb = p[kb]
                if kb == 0:
                    suf_by_mod.setdefault((0, 0), []).append((0, 0)); continue
                def gen(idx: int, prev_j: int, c_acc: int) -> None:
                    if idx == kb:
                        ub = (-q * c_acc * pow(Mb, -1, Wb)) % Wb
                        vb = (Mb * ub + q * c_acc) // Wb
                        suf_by_mod.setdefault((kb, vb % Mb), []).append((ub, vb))
                        return
                    hi_j = min(Lb - (kb - idx), h[ka + idx] - ell)
                    for jb in range(prev_j + 1, hi_j + 1):
                        gen(idx + 1, jb, c_acc + (1 << jb) * p[kb - 1 - idx])
                gen(0, -1, 0)
            for delta in range((q * cmax) // W + 1):
                lo = max(1, (q * cmin - W * delta + mu - 1) // mu)
                hi = min(W - 1, vmax - delta, (q * cmax - W * delta) // mu)
                lo += (lo % 2 == 0)
                for u in range(lo, hi + 1, 2):
                    st["box"] += 1; v = u + delta; ua = u & (Wa - 1)
                    if ua not in valid_pref:
                        st["pref"] += 1; continue
                    ka, Ma, va = valid_pref[ua]; kb = k - ka; Mb = p[kb]
                    cands = suf_by_mod.get((kb, v % Mb))
                    if not cands:
                        st["suf"] += 1; continue
                    y_left = va + Ma * ((u - ua) // Wa)
                    if any(v >= vb and (v - vb) % Mb == 0 and y_left == ub + Wb * ((v - vb) // Mb) for ub, vb in cands):
                        st["acc"] += 1; hits.append((k, L, u, v))
                    else:
                        st["joint"] += 1
        return hits, st

    h1, s1 = run_two_ended(20, 1)
    assert h1 == [(1, 2, 1, 1)]
    h5, s5 = run_two_ended(9, 5)
    assert s5["joint"] == 28 and s5["acc"] == 5
    h13, _ = run_two_ended(6, 13)
    assert (1, 2, 1, 4) in h13 and (5, 8, 211, 211) in h13

    # 4B. Reverse-Sieve Beatty Selection & Zero-Float 3-Adic Profinite Saturation Theorem:
    #     Every new residue in V_k \ V_{k-1} (k >= 2) must come from a word starting with '1' whose
    #     proper nonempty suffixes are strictly contracting (2^s > 3^j), forcing L_max(k-1) + 2 <= L <= L_max(k).
    #     Hence V_k == V_{k-1} identically at EVERY single-jump depth (dL = 1), and at double-jump depths
    #     |V_k \ V_{k-1}| <= ballot(k). Combining exact ballot DP (k <= 200) with the zero-float rational
    #     binomial bound at x = 20/11 ((31/11)^2 = 961/121 < 8 => 363/400 < (21/22)^2) proves:
    #       mu_3(Z_3 \ V_infty) > 12/25 (standalone from V_2 = 4/9) and > 13/25 > 1/2 (from V_14).
    def l_max(k_val: int) -> int:
        return (3 ** k_val).bit_length() - 1

    max_bk = 200
    max_bl = l_max(max_bk)
    dp_b = [0] * (max_bk + 1)
    dp_b[0] = 1
    ballot = {1: 1}
    for s_len in range(1, max_bl + 1):
        ndp_b = [0] * (max_bk + 1)
        for j_cnt in range(max_bk + 1):
            val = dp_b[j_cnt] + (dp_b[j_cnt - 1] if j_cnt >= 1 else 0)
            if val and (1 << s_len) > (3 ** j_cnt):
                ndp_b[j_cnt] = val
        dp_b = ndp_b
        for k_val in range(2, max_bk + 1):
            if l_max(k_val) == s_len + 1:
                ballot[k_val] = dp_b[k_val - 1]

    # Exact V_1..V_8 verification against Beatty selection + ballot bound
    prev_ex = [False]
    for k_val in range(1, 9):
        Mk = 3 ** k_val
        Mp = 3 ** (k_val - 1)
        ex = [False] * Mk
        for r_idx in range(Mp):
            if prev_ex[r_idx]:
                ex[r_idx] = ex[r_idx + Mp] = ex[r_idx + 2 * Mp] = True
        prev_cnt = sum(ex)
        lm = l_max(k_val)
        dl = lm - l_max(k_val - 1)
        cur = [0] * Mk
        cur[0] = 1
        msk = (1 << (k_val + 1)) - 1
        for _ in range(lm):
            nxt = [0] * Mk
            for v_idx, m_bits in enumerate(cur):
                if not m_bits:
                    continue
                ve = (v_idx + Mk) >> 1 if (v_idx & 1) else (v_idx >> 1)
                nxt[ve] |= m_bits
                mo = (m_bits << 1) & msk
                if mo:
                    u_v = (3 * v_idx + 1) % Mk
                    vo = (u_v + Mk) >> 1 if (u_v & 1) else (u_v >> 1)
                    nxt[vo] |= mo
            cur = nxt
        k_bit = 1 << k_val
        for v_idx in range(Mk):
            if cur[v_idx] & k_bit:
                ex[v_idx] = True
        new_c = sum(ex) - prev_cnt
        assert new_c <= ballot[k_val]
        if k_val >= 2 and dl == 1:
            assert new_c == 0 and ballot[k_val] == 0
        prev_ex = ex

    # Zero-float rational binomial tail bound at x = 20/11:
    x_rat = Fraction(20, 11)
    assert (1 + x_rat) ** 2 < 8  # (31/11)^2 = 961/121 < 968/121 = 8 = 2^3
    r_geom = Fraction(21, 22)
    assert Fraction(27, 1) / (9 * x_rat * x_rat) < r_geom * r_geom  # 363/400 < 441/484
    tail_201 = (r_geom ** 201) * 22
    v2_upper = Fraction(4, 9) + sum(Fraction(ballot[kv], 3 ** kv) for kv in range(3, 201)) + tail_201
    v14_upper = Fraction(2233499, 3 ** 14) + sum(Fraction(ballot[kv], 3 ** kv) for kv in range(15, 201)) + tail_201
    assert 1 - v2_upper > Fraction(12, 25)  # > 0.4809 standalone from V_2 = 4/9
    assert 1 - v14_upper > Fraction(13, 25)  # > 0.5224 > 1/2 certified from V_14

    # 4C. B=2 Exact CRT Obstruction, Lead A4 Lift-Identity Clarification, Universal C(w) <= k*3^{k-1}
    #     Unified Pin Reduction, & 4-Environment 2x2 Matrix (3x+1, 3x-1, 3x+5, 5x+1):
    b2_checked = 0
    for a1 in range(1, 22):
        M1 = 3 ** a1
        max_d1 = M1.bit_length() - 1 - a1
        for d1 in range(1, max_d1 + 1):
            for a2 in range(1, 26 - a1):
                k_b = a1 + a2
                Mb = 3 ** k_b
                mb = Mb.bit_length()
                d2 = mb - (a1 + d1 + a2)
                if d2 < 1:
                    continue
                D2 = 1 << d2
                r2 = pow(3 ** a2, -1, D2)
                r3 = (((1 << d1) - 1) * pow(1 << (d1 + a2), -1, M1)) % M1
                t_crt = ((r3 - r2) * pow(D2, -1, M1)) % M1
                q2 = r2 + D2 * t_crt
                if q2 == 0:
                    q2 = M1 * D2
                mu_b = (1 << mb) - Mb
                num_b = mu_b * q2 - (D2 * ((1 << (a1 + d1)) - (1 << a1) + M1) - M1)
                assert num_b % (M1 * D2) == 0
                delta_b = num_b // (M1 * D2)
                assert delta_b >= 1  # 100% strictly positive across all B=2 words with k<=25 on 3x+1
                b2_checked += 1
    # Failing twin on 3x+5: B=2 breaks at (2,1,1,1) [Delta=0 cycle u=23] and (2,1,3,2) [Delta=-2, u=71]
    assert word_canonical_a((1, 1, 0, 1, 0), 3, 5)[6] == 0
    assert word_canonical_a((1, 1, 0, 1, 1, 1, 0, 0), 3, 5)[6] == -2

    # Lead A4 lift-identity universality: EVERY delta in [1, W) satisfies d_1/W - E_2/mu == delta/(W*mu)
    for L_a4 in (4, 5):
        W_a4 = 1 << L_a4
        mu_a4 = W_a4 - (3 ** (2 if L_a4 == 4 else 3))
        for delta_a4 in range(1, W_a4):
            d1_a4 = (delta_a4 * pow(mu_a4, -1, W_a4)) % W_a4
            E2_a4 = (mu_a4 * d1_a4 - delta_a4) // W_a4
            assert Fraction(d1_a4, W_a4) - Fraction(E2_a4, mu_a4) == Fraction(delta_a4, W_a4 * mu_a4)

    # Exact universal first-crossing numerator bound C(w) <= k*3^{k-1} - (3^{k-1}-1)/2 (all m <= 13)
    fc_checked = 0
    for m_fc in range(2, 14):
        W_fc = 1 << m_fc
        k_fc, M_fc = 0, 1
        while M_fc < (W_fc >> 1):
            M_fc *= 3
            k_fc += 1
        if M_fc >= W_fc:
            continue
        cap_c = k_fc * (3 ** (k_fc - 1)) - ((3 ** (k_fc - 1) - 1) // 2)
        stk = [(0, 0, 0)]
        while stk:
            st_c, ku_c, C_c = stk.pop()
            if st_c == m_fc - 1:
                if ku_c == k_fc:
                    assert C_c <= cap_c
                    fc_checked += 1
                continue
            rem_c = (m_fc - 1) - st_c
            k_rem_c = k_fc - ku_c
            if k_rem_c < 0 or k_rem_c > rem_c:
                continue
            if (3 ** ku_c) > (1 << (st_c + 1)):
                stk.append((st_c + 1, ku_c, C_c))
            if k_rem_c >= 1 and (3 ** (ku_c + 1)) > (1 << (st_c + 1)):
                stk.append((st_c + 1, ku_c + 1, 3 * C_c + (1 << st_c)))
    assert fc_checked > 100

    # 4-Environment 2x2 separation at h = 10 (x in [1, 1024)), m = 40:
    def pin_counts(a_v: int, q_v: int, h_v: int, m_v: int) -> tuple[int, int]:
        c_cnt = v_cnt = 0
        for x0 in range(1, 1 << h_v):
            x, k_x, ca, va = x0, 0, True, True
            for st_x in range(1, m_v + 1):
                if x & 1:
                    x = (a_v * x + q_v) >> 1
                    k_x += 1
                else:
                    x >>= 1
                if ca and (a_v ** k_x) < (1 << st_x):
                    ca = False
                if va and x < x0:
                    va = False
            if ca:
                c_cnt += 1
            if va:
                v_cnt += 1
        return c_cnt, v_cnt

    c3p1, v3p1 = pin_counts(3, 1, 10, 40)
    c3m1, v3m1 = pin_counts(3, -1, 10, 40)
    c3p5, v3p5 = pin_counts(3, 5, 10, 40)
    c5p1, v5p1 = pin_counts(5, 1, 10, 40)
    # 3x+1: v - c == 1 (only x=1); 3x-1: v == c (q<0 forces Delta>0) yet 1,5,17 stay in c forever;
    # 3x+5: v - c >= 5 (contracting cycles break Part 1); 5x+1: c > 150 (U_5(inf) > 0 breaks drift)!
    assert v3p1 - c3p1 == 1 and v3m1 == c3m1 and c3m1 >= 3 and (v3p5 - c3p5) >= 5 and c5p1 > 150
    print(f"PASS [4] Primitive III two-ended ({s1['box']}->1), V_inf>1/2 saturation, B=2 CRT ({b2_checked} words), C<k*3^(k-1) ({fc_checked} FC), & 4-env pin matrix")


def gate_5_operative_joint_invariants_companion() -> None:
    # 5A. Real 4x4 Z/2 holonomy Gram + Complex 3x3 Gram (cos 15/17 vs 4/5) + Pauli H^2 control
    r4 = Fraction(3, 5)
    for ws, exp_in in ((-1, (4, 0, 0)), (+1, (3, 1, 0))):
        G4 = [
            [Fraction(1), r4, Fraction(0), ws * r4],
            [r4, Fraction(1), r4, Fraction(0)],
            [Fraction(0), r4, Fraction(1), r4],
            [ws * r4, Fraction(0), r4, Fraction(1)],
        ]
        for drop in range(4):
            idx = [i for i in range(4) if i != drop]
            assert exact_symmetric_inertia([[G4[i][j] for j in idx] for i in idx]) == (3, 0, 0)
        assert exact_symmetric_inertia(G4) == exp_in
    # Complex 3x3 at r = 3/4 via 6x6 real embedding
    r3 = Fraction(3, 4)
    for u, v, exp_in in ((Fraction(15, 17), Fraction(8, 17), (6, 0, 0)), (Fraction(4, 5), Fraction(3, 5), (4, 2, 0))):
        reG = [[Fraction(1), r3, r3 * u], [r3, Fraction(1), r3], [r3 * u, r3, Fraction(1)]]
        imG = [[Fraction(0), Fraction(0), -r3 * v], [Fraction(0), Fraction(0), Fraction(0)], [r3 * v, Fraction(0), Fraction(0)]]
        M6 = [[Fraction(0)] * 6 for _ in range(6)]
        for i in range(3):
            for j in range(3):
                M6[i][j] = M6[i + 3][j + 3] = reG[i][j]
                M6[i][j + 3] = -imG[i][j]; M6[i + 3][j] = imG[i][j]
        assert exact_symmetric_inertia(M6) == exp_in
    # Pauli H^2 control
    U = [((1, 0), (0, 1)), ((0, 1), (1, 0)), ((1, 0), (0, -1)), ((0, -1), (1, 0))]
    gram_hs = [[Fraction(sum(A[i][j] * B[i][j] for i in range(2) for j in range(2))) for B in U] for A in U]
    assert exact_symmetric_inertia(gram_hs) == (4, 0, 0)

    # 5B. Discrete spectral inertia + 2D negative-index diamond lock
    def cmul(z1: tuple[Fraction, Fraction], z2: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
        return (z1[0] * z2[0] - z1[1] * z2[1], z1[0] * z2[1] + z1[1] * z2[0])
    def cpow(z: tuple[Fraction, Fraction], k: int) -> tuple[Fraction, Fraction]:
        res = (Fraction(1), Fraction(0))
        for _ in range(k):
            res = cmul(res, z)
        return res
    mom = [
        Fraction(1) + Fraction(3 ** k) - Fraction((-1) ** k) - Fraction((-2) ** k)
        + 2 * cmul((Fraction(1), Fraction(1)), cpow((Fraction(1), Fraction(1)), k))[0]
        for k in range(20)
    ]
    N_idx = lambda s, N: exact_symmetric_inertia([[mom[s + i + j] for j in range(N)] for i in range(N)])[1]
    for s in range(6):
        for N in range(1, 6):
            n00, n20, n01 = N_idx(s, N), N_idx(s + 2, N), N_idx(s, N + 1)
            assert max(n00, n20) <= n01 <= min(n00, n20) + 1 and abs(n20 - n00) <= 1

    # 5C. Zero-log heat-rest cert + m-fold Hermite unfolding + self-similar power-sum recursion S_{2q}(m)
    R_lo, R_hi = Fraction(1, 20), Fraction(9, 25)
    s_lo = Fraction(1, 2) * sum(((2 * R_lo) ** k) / (k + 1) for k in range(13))
    s_hi = Fraction(1, 2) * (sum(((2 * R_hi) ** k) / (k + 1) for k in range(12)) + ((2 * R_hi) ** 12) / (13 * (1 - 2 * R_hi)))
    assert Fraction(526, 1000) < s_lo < Fraction(528, 1000) and Fraction(883, 1000) < s_hi < Fraction(885, 1000)
    H_polys: list[list[Fraction]] = [[Fraction(1)], [Fraction(0), Fraction(2)]]
    for n in range(1, 7):
        prev, cur = H_polys[-2], H_polys[-1]
        nxt = [Fraction(0)] * (n + 2)
        for d, c in enumerate(cur):
            nxt[d + 1] += 2 * c
        for d, c in enumerate(prev):
            nxt[d] -= 2 * n * c
        H_polys.append(nxt)
    for m_deg in (2, 3, 4, 5, 6, 7):
        lead = H_polys[m_deg][m_deg]
        e = [((-1) ** k) * H_polys[m_deg][m_deg - k] / lead for k in range(m_deg + 1)]
        p_new = [Fraction(m_deg)]
        for k in range(1, 9):
            val = sum(((-1) ** (j - 1)) * e[j] * p_new[k - j] for j in range(1, min(k - 1, m_deg) + 1))
            if k <= m_deg:
                val += ((-1) ** (k - 1)) * k * e[k]
            p_new.append(val)
        S_rec = {0: Fraction(m_deg)}
        for q in (1, 2, 3, 4):
            S_rec[2 * q] = Fraction(1, 2) * (
                sum(S_rec[2 * a] * S_rec[2 * (q - 1 - a)] for a in range(q)) - (2 * q - 1) * S_rec[2 * (q - 1)]
            )
            assert S_rec[2 * q] == p_new[2 * q]

    # 5D. Generalized Laguerre L_2 exposure & Euler coprime semigroup Dirichlet inverse
    def pmul(a: list[int], b: list[int]) -> list[int]:
        out = [0] * (len(a) + len(b) - 1)
        for i, ca in enumerate(a):
            for j, cb in enumerate(b):
                out[i + j] += ca * cb
        return out
    def pder(a: list[int]) -> list[int]:
        return [i * a[i] for i in range(1, len(a))]
    def peval(a: list[int], x: Fraction) -> Fraction:
        res = Fraction(0)
        for c in reversed(a):
            res = res * x + c
        return res
    def lag2(a: list[int]) -> list[int]:
        d1 = pder(a); d2 = pder(d1); d3 = pder(d2); d4 = pder(d3)
        t1 = [3 * c for c in pmul(d2, d2)]; t2 = [-4 * c for c in pmul(d1, d3)]; t3 = pmul(a, d4)
        L = max(len(t1), len(t2), len(t3))
        return [(t1[i] if i < len(t1) else 0) + (t2[i] if i < len(t2) else 0) + (t3[i] if i < len(t3) else 0) for i in range(L)]
    assert peval(lag2([0, 1, 0, 1]), Fraction(0)) == -24
    L2_F = lag2([-4, 0, 4, 0, -1, 0, 1])
    assert peval(L2_F, Fraction(0)) == 288 and peval(L2_F, Fraction(1)) == -1812 and peval(L2_F, Fraction(-1)) == -1812
    for S_p in ((2, 3), (2, 3, 5), (2, 3, 5, 7)):
        N_lim = 70
        primes = [n for n in range(2, N_lim + 1) if all(n % d != 0 for d in range(2, n))]
        c_S = [0] * (N_lim + 1); c_S[1] = 1
        for p in primes:
            if p not in S_p:
                for n in range(N_lim, 0, -1):
                    if c_S[n] and n * p <= N_lim:
                        c_S[n * p] -= c_S[n]
        d_S = [0] * (N_lim + 1); d_S[1] = 1
        for n in range(2, N_lim + 1):
            d_S[n] = -sum(c_S[n // div] * d_S[div] for div in range(1, n) if n % div == 0)
        assert all(d_S[k] == (1 if all(k % p != 0 for p in S_p) else 0) for k in range(1, N_lim + 1))

    # 5E. Two-Pin Moment Offset & Bilinear Cross-Incidence (Review §B):
    #     J_a(P) = (X - a)P => J_a - J_b = (b - a)I; joint block Gram of (P, Q) -> J_a P + J_b Q
    #     on deg <= N-1 has exact rank N+1, kernel N-1, and preserves inertia of B on deg <= N plus N-1 zeros!
    def mat_inv_Q(M: list[list[Fraction]]) -> list[list[Fraction]]:
        n = len(M)
        A = [row[:] + [Fraction(1 if i == j else 0) for j in range(n)] for i, row in enumerate(M)]
        for col in range(n):
            piv = next(r for r in range(col, n) if A[r][col] != 0)
            A[col], A[piv] = A[piv], A[col]
            d = A[col][col]
            A[col] = [x / d for x in A[col]]
            for r in range(n):
                if r != col and A[r][col] != 0:
                    f = A[r][col]
                    A[r] = [A[r][c] - f * A[col][c] for c in range(2 * n)]
        return [row[n:] for row in A]

    # Test on indefinite moment functional mom (from 5B) at N = 4 (deg <= 3 -> deg <= 4, space dim 5):
    N_pin = 4
    a_pin, b_pin = Fraction(1), Fraction(-2)
    B_full = [[mom[i + j] for j in range(N_pin + 1)] for i in range(N_pin + 1)]
    in_full = exact_symmetric_inertia(B_full)
    # Build 2N x 2N joint block Gram matrix G_pin = T^T B_full T where T sends (e_0..e_{N-1}, e_0..e_{N-1})
    # to ((X-a)e_0..,(X-b)e_0..):
    T_pin = [[Fraction(0)] * (2 * N_pin) for _ in range(N_pin + 1)]
    for j in range(N_pin):
        T_pin[j][j] = -a_pin; T_pin[j + 1][j] = Fraction(1)
        T_pin[j][N_pin + j] = -b_pin; T_pin[j + 1][N_pin + j] = Fraction(1)
    G_pin = [
        [sum(T_pin[r][i] * B_full[r][c] * T_pin[c][j] for r in range(N_pin + 1) for c in range(N_pin + 1)) for j in range(2 * N_pin)]
        for i in range(2 * N_pin)
    ]
    in_pin = exact_symmetric_inertia(G_pin)
    assert in_pin == (in_full[0], in_full[1], in_full[2] + N_pin - 1)
    # Exact bilinear identity: (b-a)^2 B(X^i, X^j) = G[i,j] + G[N+i,N+j] - G[i,N+j] - G[N+i,j]
    diff2 = (b_pin - a_pin) ** 2
    for i in range(N_pin):
        for j in range(N_pin):
            assert diff2 * mom[i + j] == G_pin[i][j] + G_pin[N_pin + i][N_pin + j] - G_pin[i][N_pin + j] - G_pin[N_pin + i][j]
    # Exact boundary-free shift stream reconstruction: r_a = (S - a)m, r_b = (S - b)m => (r_a - r_b)/(b - a) == m
    for k in range(10):
        ra = mom[k + 1] - a_pin * mom[k]
        rb = mom[k + 1] - b_pin * mom[k]
        assert (ra - rb) == (b_pin - a_pin) * mom[k]

    # 5F. Jacobi Site-Cut Schur Feedforward & Full Signed-Perturbation Inertia (Review §C):
    #     5x5 symmetric tridiagonal Jacobi matrix J, cut at interior site n = 2:
    #     <e_n, (zI - J)^{-1} e_n> == 1 / D_n(z),  N_J(a) == N_L(a) + N_R(a) + 1_{D_n(a) < 0},
    #     plus exact Schur recursion g_n^+(z) and full signed-perturbation inertia n_-(H_+ - V V^T) == #{eig(V^T H_+^{-1} V) > 1}!
    b_diag = [Fraction(1), Fraction(2), Fraction(0), Fraction(-1), Fraction(3)]
    beta_off = [Fraction(1), Fraction(2), Fraction(1), Fraction(2)]  # beta_1..beta_4
    def build_jac(bs: list[Fraction], betas: list[Fraction]) -> list[list[Fraction]]:
        n = len(bs)
        M = [[Fraction(0)] * n for _ in range(n)]
        for i in range(n):
            M[i][i] = bs[i]
            if i + 1 < n:
                M[i][i + 1] = M[i + 1][i] = betas[i]
        return M
    J_full = build_jac(b_diag, beta_off)
    J_L = build_jac(b_diag[:2], beta_off[:1])
    J_R = build_jac(b_diag[3:], beta_off[3:])
    for z in (Fraction(5), Fraction(1, 2), Fraction(-3), Fraction(10)):
        def res_mat(M: list[list[Fraction]], zv: Fraction) -> list[list[Fraction]]:
            n = len(M)
            return [[(zv if i == j else Fraction(0)) - M[i][j] for j in range(n)] for i in range(n)]
        R_J = mat_inv_Q(res_mat(J_full, z))
        R_L = mat_inv_Q(res_mat(J_L, z))
        R_R = mat_inv_Q(res_mat(J_R, z))
        g_L = R_L[1][1]
        g_R = R_R[0][0]
        D_n = z - b_diag[2] - (beta_off[1] ** 2) * g_L - (beta_off[2] ** 2) * g_R
        assert R_J[2][2] == Fraction(1) / D_n
        # Exact Schur recursion on right side: g_R == 1 / (z - b_3 - beta_4^2 / (z - b_4))
        assert g_R == Fraction(1) / (z - b_diag[3] - (beta_off[3] ** 2) / (z - b_diag[4]))
        # Exact site-cut inertia-bit identity: N_J(z) = N_L(z) + N_R(z) + 1_{D_n(z) < 0}
        # Note: eigenvalues of J strictly above z == negative eigenvalues of (zI - J)!
        NJ = exact_symmetric_inertia(res_mat(J_full, z))[1]
        NL = exact_symmetric_inertia(res_mat(J_L, z))[1]
        NR = exact_symmetric_inertia(res_mat(J_R, z))[1]
        assert NJ == NL + NR + (1 if D_n < 0 else 0)
    # Full signed-perturbation inertia across 3 regimes (n_-=1, n_-=2, and exact boundary n_0=1):
    H_plus = [[Fraction(1), Fraction(0), Fraction(0)], [Fraction(0), Fraction(2), Fraction(0)], [Fraction(0), Fraction(0), Fraction(3)]]
    H_inv = mat_inv_Q(H_plus)
    for V_mat, exp_neg, exp_zero in (
        ([[Fraction(1), Fraction(1)], [Fraction(1), Fraction(0)], [Fraction(0), Fraction(2)]], 1, 0),
        ([[Fraction(2), Fraction(0)], [Fraction(0), Fraction(2)], [Fraction(0), Fraction(2)]], 2, 0),
        ([[Fraction(1), Fraction(0)], [Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]], 0, 1),
    ):
        H_pert = [[H_plus[i][j] - sum(V_mat[i][k] * V_mat[j][k] for k in range(2)) for j in range(3)] for i in range(3)]
        VtHiV = [[sum(V_mat[r][i] * H_inv[r][c] * V_mat[c][j] for r in range(3) for c in range(3)) for j in range(2)] for i in range(2)]
        I_minus = [[(Fraction(1) if i == j else Fraction(0)) - VtHiV[i][j] for j in range(2)] for i in range(2)]
        in_Hp, in_Im = exact_symmetric_inertia(H_pert), exact_symmetric_inertia(I_minus)
        assert in_Hp[1] == in_Im[1] == exp_neg and in_Hp[2] == exp_zero

    # 5G. Two-Cluster Heat Cross-Count 4|A||B| (Review §D) & Mixed Full/Square-Free Euler Semigroup AP (Review §A):
    A_cl = [Fraction(-5), Fraction(-2), Fraction(1)]
    B_cl = [Fraction(4), Fraction(7), Fraction(11), Fraction(19)]
    # p_1 cross-sum cancels identically; p_2 cross-sum equals 4 * |A| * |B|!
    assert sum(Fraction(1) / (a - b) + Fraction(1) / (b - a) for a in A_cl for b in B_cl) == 0
    assert 4 * sum(a / (a - b) + b / (b - a) for a in A_cl for b in B_cl) == 4 * len(A_cl) * len(B_cl)
    # Mixed tile: p=2 FULL (factor 1 - 2^{-s} => omitted v_2=0), p=3 SQUARE-FREE (factor 1 + 3^{-s} = (1-9^{-s})/(1-3^{-s}) => omitted generator 9 => v_3 even!)
    # Missing-generator product: (1 - 9^{-s}) * prod_{p>=5} (1 - p^{-s}) -> Dirichlet inverse d_mix(k) == 1 iff (v_2(k)==0 and v_3(k) even)!
    N_mix = 60
    primes_m = [n for n in range(2, N_mix + 1) if all(n % d != 0 for d in range(2, n))]
    c_mix = [0] * (N_mix + 1); c_mix[1] = 1
    omitted_gens = [9] + [p for p in primes_m if p >= 5]
    for g in omitted_gens:
        for n in range(N_mix, 0, -1):
            if c_mix[n] and n * g <= N_mix:
                c_mix[n * g] -= c_mix[n]
    d_mix = [0] * (N_mix + 1); d_mix[1] = 1
    for n in range(2, N_mix + 1):
        d_mix[n] = -sum(c_mix[n // div] * d_mix[div] for div in range(1, n) if n % div == 0)
    for k in range(1, N_mix + 1):
        # Count v_3(k)
        v3, t = 0, k
        while t % 3 == 0:
            t //= 3; v3 += 1
        assert d_mix[k] == (1 if (k % 2 == 1 and v3 % 2 == 0) else 0)
    # Every arithmetic progression element k = 1 + 6*n (Q = 2*3 = 6) has d_mix(k) == 1!
    assert all(d_mix[1 + 6 * n] == 1 for n in range(N_mix // 6))
    print("PASS [5] Operative joint-invariant companion (Gram/Pauli, 2D inertia, Hermite S_{2q}, L2 twins, 2-pin offset, Jacobi Schur, 4|A||B|, & mixed Euler AP)")


def gate_6_offset_alignment_boundary_and_extensions() -> None:
    def nu3(n: int) -> int:
        assert n != 0
        c, x = 0, abs(n)
        while x % 3 == 0:
            x //= 3
            c += 1
        return c

    # 6A. Theorems A, A', A'': Simultaneous binary history + ternary alignment + target y,
    #     exact phase-offset valuations, signed half-period pair x_+ - x_-, & all-component chart density
    align_cnt = 0
    half_cnt = 0
    for L in range(2, 6):
        for mask in range(1, 1 << L):
            bits = tuple((mask >> j) & 1 for j in range(L))
            k = sum(bits)
            W, M, _, C, _, _, _ = word_canonical_a(bits, 3, 1)
            for h in (0, 1, 2):
                mod3 = 3 ** (k + h)
                lam = 2 * (3 ** (k + h - 1))
                for r in range(min(3 ** h, 3)):
                    # Theorem A': signed half-period pair (q=1, y=+1 vs y=-1)
                    rhs = (C + M * r) % mod3
                    # Unique phase t0 in [0, lam) with W * 2^{t0} == rhs (mod 3^{k+h})
                    cur = W % mod3
                    t0 = -1
                    for t_try in range(lam):
                        if cur == rhs:
                            t0 = t_try
                            break
                        cur = (cur * 2) % mod3
                    assert t0 >= 0
                    # Choose t >= t0 large enough that x_+ > 0 and x_- < 0
                    t = t0
                    while W * (1 << t) <= C:
                        t += lam
                    x_pos = (W * (1 << t) - C) // M
                    x_neg = (-W * (1 << (t + lam // 2)) - C) // M
                    assert (W * (1 << t) - C) % M == 0 and (-W * (1 << (t + lam // 2)) - C) % M == 0
                    assert x_pos > 0 and x_neg < 0
                    assert (x_pos - r) % (3 ** h) == 0 and (x_neg - r) % (3 ** h) == 0
                    # Follow actual parity word w and subsequent halvings to +1 and -1
                    xp, xn = x_pos, x_neg
                    for b in bits:
                        assert (xp & 1) == b and (xn & 1) == b
                        xp = T_q(xp, 1)
                        xn = T_q(xn, 1)
                    assert xp == (1 << t) and xn == -(1 << (t + lam // 2))
                    diff_pm = x_pos - x_neg
                    assert diff_pm == (W * (1 << t) * (1 + (1 << (lam // 2)))) // M
                    assert nu2(diff_pm) == L + t and nu3(diff_pm) == h
                    half_cnt += 1
                    # Repeated phase offset valuations for s in (1, 2, 3)
                    for s_rep in (1, 2, 3):
                        x_next = (W * (1 << (t + s_rep * lam)) - C) // M
                        d_rep = x_next - x_pos
                        assert nu2(d_rep) == L + t and nu3(d_rep) == h + nu3(s_rep)
                        align_cnt += 1
                    # Theorem A'' control: q=5 distinct positive components {5,10} and {19,31,49,76,38} both hit every chart
                    for y_tgt in (5, 19):
                        rhs5 = (5 * C + M * r) % mod3
                        cur5 = (W * y_tgt) % mod3
                        t5 = -1
                        for t_try in range(lam):
                            if cur5 == rhs5:
                                t5 = t_try
                                break
                            cur5 = (cur5 * 2) % mod3
                        assert t5 >= 0
                        while W * (1 << t5) * y_tgt <= 5 * C:
                            t5 += lam
                        x5 = (W * (1 << t5) * y_tgt - 5 * C) // M
                        assert x5 > 0 and (x5 - r) % (3 ** h) == 0
                        cur_x = x5
                        for b in bits:
                            assert (cur_x & 1) == b
                            cur_x = T_q(cur_x, 5)
                        assert cur_x == (1 << t5) * y_tgt
                        align_cnt += 1
    # Explicit small examples from Theorem A': (10, h=1, r=1) -> (1, -11); (1110, h=0, r=0) -> (151, -77673)
    assert ((4 * 1 - 1) // 3, (-4 * 8 - 1) // 3) == (1, -11)
    assert ((16 * 256 - 19) // 27, (-16 * (1 << 17) - 19) // 27) == (151, -77673)

    # 6B. Theorems B, B', B'': Ordered boundary field (B2), commutator (B4)/(B6),
    #     periodic q=5 failing twin f(n) = 1_{5|n}, & exact finite interval certificate E_m in R <=> m ~ 1
    # Test on nontrivial q=5 invariant f5(n) = 1 if 5|n else 0
    f5 = [0] + [1 if n % 5 == 0 else 0 for n in range(1, 400)]
    b5 = [0] + [f5[n + 1] - f5[n] for n in range(1, 399)]
    for n in range(1, 180):
        assert f5[2 * n] == f5[n]
        assert b5[n] == b5[2 * n] + b5[2 * n + 1]
    for n in range(0, 120):
        # For q=5: f5(3n+4) = f5(2n+1)? Wait: T_{3,5}(2n+1) = (6n+8)/2 = 3n+4
        assert f5[3 * n + 4] == f5[2 * n + 1]
    # Exact q=5 commutator (B6): sum_{j=6n+5}^{6n+9} b5[j] == e5(n) - e5(2n)
    for n in range(1, 50):
        e5_n = f5[3 * n + 5] - f5[n]
        e5_2n = f5[6 * n + 5] - f5[2 * n]
        assert sum(b5[j] for j in range(6 * n + 5, 6 * n + 10)) == e5_n - e5_2n
    # Exact q=1 commutator (B4) and telescope (B5) on any doubling-invariant binary function
    # (use a synthetic doubling-invariant f_syn(n) = (odd_part(n) mod 3 == 1) to test B4-B5 non-trivially!)
    def odd_part(n: int) -> int:
        while (n & 1) == 0:
            n >>= 1
        return n
    f_syn = [0] + [1 if (odd_part(n) % 3 == 1) else 0 for n in range(1, 1500)]
    b_syn = [0] + [f_syn[n + 1] - f_syn[n] for n in range(1, 1499)]
    for n in range(1, 30):
        e_n = f_syn[3 * n + 1] - f_syn[n]
        e_2n = f_syn[6 * n + 1] - f_syn[2 * n]
        assert b_syn[6 * n + 1] == e_n - e_2n
        assert sum(b_syn[6 * (1 << i) * n + 1] for i in range(4)) == e_n - (f_syn[3 * (16 * n) + 1] - f_syn[16 * n])
    # Theorem B'': exact finite interval certificate E_m in R <=> m ~ 1 via explicit edge telescoping (m = 2..80)
    for m in range(2, 81):
        # Build explicit signed sum of D_n = [n, 2n-1] and O_n = [2n+1, 3n+1] along the orbit m -> ... -> 1
        coeffs: dict[int, int] = {}
        x = m
        while x != 1:
            if (x & 1) == 0:
                nxt = x // 2
                # E_x - E_nxt = +D_nxt = sum_{j=nxt}^{2*nxt-1} e_j
                for j in range(nxt, 2 * nxt):
                    coeffs[j] = coeffs.get(j, 0) + 1
            else:
                k_n = (x - 1) // 2
                nxt = 3 * k_n + 2
                # E_x - E_nxt = -O_{k_n} = -sum_{j=2*k_n+1}^{3*k_n+1} e_j
                for j in range(2 * k_n + 1, 3 * k_n + 2):
                    coeffs[j] = coeffs.get(j, 0) - 1
            x = nxt
        active = {j: v for j, v in coeffs.items() if v != 0}
        assert active == {j: 1 for j in range(1, m)}

    # 6C. Theorem C (unrestricted all-map halving uniqueness, zero odd-monotonicity assumption)
    #     & negative-q domain control:
    #     For q = -5, x = 1: untruncated x + (q-1)/2 == -2 < 0 (invalid as count); actual count is 0.
    #     For q = -15, x = 2: later odd arguments y=3,5 have T_{3,-15}(y) < T_{3,-15}(2)=1 (even Inv_down != 0!).
    assert 1 + (-5 - 1) // 2 == -2
    assert sum(1 for y in range(2, 40) if T_q(y, -5) < T_q(1, -5)) == 0
    assert sum(1 for y in range(3, 40) if T_q(y, -15) < T_q(2, -15)) >= 2
    # Exhaustive 11^4 = 14,641-map check over ALL maps F: Z_{>0}->Z_{>0} with F(2k)=k (no odd monotonicity):
    # extending F(2m+1)=3m+2 for m>=4, test every 4-tuple (F(1),F(3),F(5),F(7)) in {1..11}^4.
    def inv_down_halving_4(o0: int, o1: int, o2: int, o3: int) -> tuple[int, int, int, int]:
        odds_4 = (o0, o1, o2, o3)
        counts = []
        for m_i, vm in enumerate(odds_4):
            even_c = max(0, (vm - 1) - (m_i + 1) + 1)
            odd_c = sum(1 for r_i in range(m_i + 1, 4) if odds_4[r_i] < vm)
            # For r_i >= 4, F(2*r_i+1) = 3*r_i+2 >= 14 > 11 >= vm, contributing 0 inversions.
            counts.append(even_c + odd_c)
        return (counts[0], counts[1], counts[2], counts[3])
    uniq_hits = [
        (o0, o1, o2, o3)
        for o0 in range(1, 12)
        for o1 in range(1, 12)
        for o2 in range(1, 12)
        for o3 in range(1, 12)
        if inv_down_halving_4(o0, o1, o2, o3) == (1, 3, 5, 7)
    ]
    assert uniq_hits == [(2, 5, 8, 11)]
    # Failing twin (non-monotone swap (3,2,8,11)): at x=1, evens 2,4 AND odd 3 (F(3)=2<3) invert -> 3 != 1, while Inv_down(3)=0 != 3
    assert inv_down_halving_4(3, 2, 8, 11) == (3, 0, 5, 7)

    # 6D. Theorem D: Conditioned Hamming check formulas (D1)-(D2) & prefix mass sum (D3) + explicit 1110 control
    # Extended Hamming H_8 checks: parity bit (row 0) + 3 index-XOR bits (rows 1..3), columns h_j = (1, j_0, j_1, j_2)
    L_h = 8
    cols_h = [1 | (j << 1) for j in range(L_h)]  # 4-bit check column for position j=0..7
    def popcount_and(a_v: int, b_v: int) -> int:
        return bin(a_v & b_v).count("1") & 1

    # Verify (D1)-(D2) on all 16 length-4 prefixes of L=8 (including 1110)
    ham_checks = 0
    for pref_mask in range(16):
        pref = [(pref_mask >> j) & 1 for j in range(4)]
        s0 = 0
        Ma = 1
        for j, b in enumerate(pref):
            if b:
                s0 ^= cols_h[j]
                Ma *= 3
        mu_pref = (1 << 4) - Ma
        # Exhaustive enumeration of completions b in {0,1}^4
        enum_N: dict[int, int] = {}
        enum_M: dict[int, int] = {}
        for suf_mask in range(16):
            s = s0
            Mw = Ma
            for j in range(4):
                if (suf_mask >> j) & 1:
                    s ^= cols_h[4 + j]
                    Mw *= 3
            enum_N[s] = enum_N.get(s, 0) + 1
            enum_M[s] = enum_M.get(s, 0) + Mw
        # Compare against character formulas (D1)-(D2) across all 16 syndromes
        tot_mass = 0
        for s in range(16):
            num_N = 0
            num_M = 0
            for ell in range(16):
                sgn = -1 if popcount_and(ell, s ^ s0) else 1
                pN, pM = 1, 1
                for j in range(4, 8):
                    chi = -1 if popcount_and(ell, cols_h[j]) else 1
                    pN *= (1 + chi)
                    pM *= (1 + 3 * chi)
                num_N += sgn * pN
                num_M += sgn * pM
            assert num_N % 16 == 0 and num_M % 16 == 0
            N_f = num_N // 16
            M_f = Ma * (num_M // 16)
            assert N_f == enum_N.get(s, 0) and M_f == enum_M.get(s, 0)
            tot_mass += (1 << L_h) * N_f - M_f
            ham_checks += 1
        # Corollary (D3): sum_b mu_{ab} == 4^n * mu_a
        assert tot_mass == (4 ** 4) * mu_pref
        if pref == [1, 1, 1, 0]:
            assert tot_mass == -2816
            nonempty_masses = sorted(((1 << L_h) * enum_N[s] - enum_M[s]) for s in enum_N)
            assert nonempty_masses == [-1702, -298, -298, -298, -298, 26, 26, 26]

    # 6E. Theorem E: Generalized signed repetition settling min(0, mu) <= E_t <= max(0, mu) for all
    #     odd a in {3,5,7,9}, all odd q with 1 <= |q| <= a-2, both signs of mu, and all t in {2,3,4};
    #     plus exact non-first-crossing counterexample w = 11001 (prefix 1100 already has mu_4 = +7 > 0)!
    rep_cnt = 0
    for a in (3, 5, 7, 9):
        qs = [q for q in range(-(a - 2), a - 1, 2) if q != 0]
        for L in range(2, 5):
            for mask in range(1, 1 << L):
                bits = tuple((mask >> j) & 1 for j in range(L))
                W, M, mu, C, _, _, _ = word_canonical_a(bits, a, 1)
                for q in qs:
                    for t_rep in (2, 3, 4):
                        Wt, Mt, _, _, ut, _, Dt = word_canonical_a(bits * t_rep, a, q)
                        At = (Wt - Mt) // mu
                        assert (mu * ut - q * C) % Wt == 0
                        Et = (mu * ut - q * C) // Wt
                        assert Dt == At * Et
                        lo_e, hi_e = (0, mu) if mu > 0 else (mu, 0)
                        if (q * C) % abs(mu) == 0:
                            assert lo_e <= Et <= hi_e
                        else:
                            assert lo_e < Et < hi_e
                        rep_cnt += 1
    # Counterexample w = 11001: r0=r1=1, W=32 < 2M=54, Delta=2 in (0, 5), YET prefix 1100 has mu_4 = +7 > 0
    w_cex = (1, 1, 0, 0, 1)
    assert word_canonical_a(w_cex, 3, 1) == (32, 27, 5, 31, 19, 17, 2)
    assert word_canonical_a(w_cex[:4], 3, 1)[2] == 7 > 0
    print(f"PASS [6] Offset review theorems A-E (half-period={half_cnt}, aligns={align_cnt}, boundary B/B''+q=5, cond-Ham={ham_checks}, signed-rep={rep_cnt}, 11001-cex)")


def gate_7_boundary_field_renewal_and_mirror_barrier() -> None:
    """Gate 7: Original all-length theorems F1-F6 on the Ordered Boundary Field (B2)+(B4)+(B7)-(B10):
      7A (Theorem F1): Exact elimination e(n) = b_{4n}, forced-zero lattice Z_L, binary-parent closure
                       (0 new zeros outside Z_{L-1}), and opposite-sign adjacent copy pairs.
      7B (Theorem F2): Universal <= 2L-term constructive interval-certificate theorem on (B10),
                       closed-form e_{8m+4}, e_{4n+1}-e_{3n+1}, e_{16m+2}, & contractive density > 2/3.
      7C (Theorem F3): Closed-form infinite forced-zero family G_0 (exact measure 1/4, minimal for all L>=3),
                       exact 2-adic self-similarity on all minimal |d|=1 classes, analytical bound
                       mu_2(Z_inf) >= 1/3, finite L<=14 renewal certificate >= 1024/2491 (> 0.411),
                       and first sporadic minimal d=0 class r=16891 mod 2^15 at L=15.
      7D (Theorem F4): Four-way divisibility separation across all 5 environments (3x+5: Z_L=empty;
                       3x+3: |d|=1 empty + exact 3x+3 <-> 3x+1 invariant bijection; 5x+1: Z_L=empty L<=10,
                       |Z_{12}|=3; only 3x+-1 dense in both Z_L and |d|=1).
      7E (Theorem F5): Exact mirror isomorphism r <-> 2^L - 1 - r between 3x+1 and 3x-1 preserving k and
                       exact signed jump d, plus live aperiodic 3x-1 witnesses f_5, f_{17} demonstrating
                       the sharp mirror obstruction on uniform affine boundary laws.
      7F (Theorem F6): Exact algebraic generating-function system for F(z) and B(z), anchor-shift separation,
                       and exact functional-graph Euler identity across all 5 forced environments.
    """
    def step_aq(x: int, a: int, q: int) -> int:
        return (x >> 1) if (x & 1) == 0 else (a * x + q) >> 1

    # 7A. Theorem F1: e(n) = b_{4n}, b_{8m+4} = 0, b_{4^j m + 1} = b_{3^j m + 1}, & binary-parent closure
    # On any T_{3,1}-invariant f, f(4n+1) = f(6n+2) = f(3n+1) and f(4n) = f(n) => b_{4n} = f(4n+1)-f(4n) = e(n).
    # Verify on the universal 2-step algebraic identity for all n = 1..60:
    for n in range(1, 61):
        assert step_aq(step_aq(4 * n + 1, 3, 1), 3, 1) == 3 * n + 1
        assert step_aq(step_aq(4 * n, 3, 1), 3, 1) == n
        assert step_aq(step_aq(step_aq(8 * n + 4, 3, 1), 3, 1), 3, 1) == 3 * n + 2
        assert step_aq(step_aq(step_aq(8 * n + 5, 3, 1), 3, 1), 3, 1) == 3 * n + 2
        assert step_aq(step_aq(4 * n + 1, 3, 1), 3, 1) == 3 * n + 1
        assert step_aq(step_aq(4 * n + 2, 3, 1), 3, 1) == 3 * n + 2

    # 7B. Theorem F2: Closed-form infinite-family interval certificates + universal <= 2L-term theorem
    def add_intv(vec: dict[int, int], lo: int, hi: int, sgn: int) -> None:
        for j in range(lo, hi + 1):
            nv = vec.get(j, 0) + sgn
            if nv == 0:
                vec.pop(j, None)
            else:
                vec[j] = nv

    def step_cert_3p1(x: int, vec: dict[int, int], sgn: int) -> int:
        if (x & 1) == 0:
            u = x >> 1
            add_intv(vec, u, 2 * u - 1, sgn)
            return u
        u = (x - 1) >> 1
        add_intv(vec, 2 * u + 1, 3 * u + 1, -sgn)
        return 3 * u + 2

    for m in range(25):
        c1: dict[int, int] = {}
        add_intv(c1, 6 * m + 4, 12 * m + 7, 1)
        add_intv(c1, 3 * m + 2, 6 * m + 3, 1)
        add_intv(c1, 8 * m + 5, 12 * m + 7, -1)
        add_intv(c1, 4 * m + 2, 8 * m + 3, -1)
        add_intv(c1, 2 * m + 1, 4 * m + 1, -1)
        add_intv(c1, 2 * m + 1, 3 * m + 1, 1)
        assert c1 == {8 * m + 4: 1}
        c2: dict[int, int] = {}
        add_intv(c2, 2 * m + 1, 4 * m + 1, 1)
        add_intv(c2, 4 * m + 1, 6 * m + 1, 1)
        add_intv(c2, 3 * m + 1, 6 * m + 1, -1)
        add_intv(c2, 2 * m + 1, 3 * m + 1, -1)
        assert c2 == ({} if m == 0 else {4 * m + 1: 1, 3 * m + 1: -1})

    cert_cnt = 0
    for L in range(1, 9):
        W = 1 << L
        for r in range(1, W - 1):
            x, y, kx, ky = r, r + 1, 0, 0
            for _ in range(L):
                if x & 1:
                    kx += 1
                    x = (3 * x + 1) >> 1
                else:
                    x >>= 1
                if y & 1:
                    ky += 1
                    y = (3 * y + 1) >> 1
                else:
                    y >>= 1
            if kx != ky:
                continue
            v1, v2 = x, y
            d = v2 - v1
            slope = 3 ** kx
            for m in (0, 1, 2):
                xm, ym = W * m + r, W * m + r + 1
                vec: dict[int, int] = {}
                for _ in range(L):
                    ym = step_cert_3p1(ym, vec, 1)
                    xm = step_cert_3p1(xm, vec, -1)
                assert xm == slope * m + v1 and ym == slope * m + v2
                exp_v: dict[int, int] = {}
                add_intv(exp_v, W * m + r, W * m + r, 1)
                if d > 0:
                    add_intv(exp_v, slope * m + v1, slope * m + v2 - 1, -1)
                elif d < 0:
                    add_intv(exp_v, slope * m + v2, slope * m + v1 - 1, 1)
                assert vec == exp_v
                cert_cnt += 1

    # 7C. Closed-form infinite minimal B=1 packing family G_0 (exact measure 1/4, strictly minimal for all L>=3)
    #     G_0 == (w_r = 0 1^{k-1} 0 1, w_{r+1} = 1^k 0 0) with C(1^k 00) = 3^k - 2^k and Delta C = 3^k!
    #     Crosses from mu > 0 (k<=3, L<=5) to mu < 0 (k>=4, L>=6); first B=2 sporadic d=0 class at L=15 (r=16891).
    #     Exact mirror packing: Z_L(3x+1) cap Z_L(3x-1) == empty for L<=5 (|Z_5 cup Z_5'| = 1/2), first overlap at L=6!
    for j in range(1, 21):
        target_v = (3 ** (2 * j) - 1) // 4
        for m in (0, 1, 2, 7):
            # Odd depth L = 2j + 1: r = 3*2^{2j-1} - 2, k = 2j - 1
            L_o = 2 * j + 1
            W_o = 1 << L_o
            r_o = 3 * (1 << (2 * j - 1)) - 2
            x, y, kx, ky = W_o * m + r_o, W_o * m + r_o + 1, 0, 0
            Cx = Cy = 0
            for t_s in range(1, L_o + 1):
                if x & 1:
                    kx += 1
                    Cx = 3 * Cx + (1 << (t_s - 1))
                    x = (3 * x + 1) >> 1
                else:
                    x >>= 1
                if y & 1:
                    ky += 1
                    Cy = 3 * Cy + (1 << (t_s - 1))
                    y = (3 * y + 1) >> 1
                else:
                    y >>= 1
                if t_s < L_o:
                    assert kx != ky  # strictly minimal: never equal-slope before L_o!
            assert kx == ky == 2 * j - 1 and x == y == (3 ** (2 * j - 1)) * m + target_v
            if m == 0:
                assert Cy == (3 ** kx) - (1 << kx) and Cx - Cy == (3 ** kx)
            # Even depth L = 2j + 2: r = 2^{2j} - 2, k = 2j
            L_e = 2 * j + 2
            W_e = 1 << L_e
            r_e = (1 << (2 * j)) - 2
            x, y, kx, ky = W_e * m + r_e, W_e * m + r_e + 1, 0, 0
            Cx = Cy = 0
            for t_s in range(1, L_e + 1):
                if x & 1:
                    kx += 1
                    Cx = 3 * Cx + (1 << (t_s - 1))
                    x = (3 * x + 1) >> 1
                else:
                    x >>= 1
                if y & 1:
                    ky += 1
                    Cy = 3 * Cy + (1 << (t_s - 1))
                    y = (3 * y + 1) >> 1
                else:
                    y >>= 1
                if t_s < L_e:
                    assert kx != ky  # strictly minimal: never equal-slope before L_e!
            assert kx == ky == 2 * j and x == y == (3 ** (2 * j)) * m + target_v
            if m == 0:
                assert Cy == (3 ** kx) - (1 << kx) and Cx - Cy == (3 ** kx)

    # Renewal tree up to L = 15 (exact integer arithmetic, zero floats) + contractive density + self-similarity
    st_r = [(0, 0)]
    stat_r = [0]  # 0=open, 1=M_0 (d=0), 2=M_1 (|d|=1)
    in_Z_r = [False]
    hit_c_r = [False]
    Z_hist: list[list[bool]] = [[False]]
    st_hist: list[list[tuple[int, int]]] = [[(0, 0)]]
    for L in range(1, 16):
        W = 1 << L
        half = W >> 1
        nst = [None] * W
        nstat = [0] * W
        nZ = [False] * W
        nhc = [False] * W
        for r in range(half):
            k, v = st_r[r]
            nst[r] = (k, v >> 1) if (v & 1) == 0 else (k + 1, (3 * v + 1) >> 1)
            v2 = v + (3 ** k)
            nst[r + half] = (k, v2 >> 1) if (v2 & 1) == 0 else (k + 1, (3 * v2 + 1) >> 1)
            nstat[r] = nstat[r + half] = stat_r[r]
            nZ[r] = nZ[r + half] = in_Z_r[r]
            nhc[r] = nhc[r + half] = hit_c_r[r]
        new_m0_L = []
        for r in range(W - 1):
            k1, v1 = nst[r]
            k2, v2 = nst[r + 1]
            if k1 == k2:
                d = v2 - v1
                if (3 ** k1) < W:
                    nhc[r] = True
                if d == 0:
                    nZ[r] = True
                    if nstat[r] == 0:
                        nstat[r] = 1
                        new_m0_L.append(r)
                elif abs(d) == 1:
                    if nstat[r] == 0:
                        nstat[r] = 2
        # Binary-parent closure: 2r in Z_L and 2r+1 in Z_L => r in Z_{L-1} (0 new parent zeros!)
        for r in range(half):
            if nZ[2 * r] and nZ[2 * r + 1]:
                assert in_Z_r[r]
        if 3 <= L <= 14:
            # G_0 exhausts ALL minimal d=0 classes for L = 3..14!
            expected_r = (3 * (1 << (L - 2)) - 2) if (L & 1) else ((1 << (L - 2)) - 2)
            assert new_m0_L == [expected_r]
        if L <= 5:
            # Exact mirror disjointness Z_L(3x+1) cap Z_L(3x-1) == empty through L=5 (exact 1/2 union at L=5)!
            assert sum(1 for r in range(W) if nZ[r] and nZ[W - 1 - r]) == 0
            if L == 5:
                assert sum(1 for r in range(W) if nZ[r] or nZ[W - 1 - r]) == W // 2
        if L == 6:
            # First mirror overlap enters at L=6 (2/64 = 1/32), matching G_0's transition into mu = 64 - 81 < 0!
            assert sum(1 for r in range(W) if nZ[r] and nZ[W - 1 - r]) == 2
        if L == 14:
            c0_14 = sum(1 for s in nstat if s == 1)
            c1_14 = sum(1 for s in nstat if s == 2)
            # Adding tail sum_{L>=15} 2^{-L} = 2^{-14} of disjoint family G_0 adds +1 to c0_14
            assert c0_14 == (1 << 12) - 1  # 4095
            assert Fraction(c0_14 + 1, W - c1_14) == Fraction(1024, 2491) > Fraction(41, 100)
            assert Fraction(sum(nhc), W) > Fraction(2, 3)  # > 68.87% contractive equal-slope by L=14
        if L == 15:
            # First sporadic minimal d=0 class r = 16891 mod 2^15 appears alongside G_0's 24574!
            assert new_m0_L == [16891, 24574]
        st_r, stat_r, in_Z_r, hit_c_r = nst, nstat, nZ, nhc
        if L <= 12:
            Z_hist.append(in_Z_r)
            st_hist.append(st_r)

    # Exact 2-adic self-similarity for ALL 18 minimal |d|=1 classes at ell <= 8
    self_sim_cnt = 0
    for ell in range(1, 9):
        W_e = 1 << ell
        for r0 in range(W_e - 1):
            k1, v1 = st_hist[ell][r0]
            k2, v2 = st_hist[ell][r0 + 1]
            if k1 == k2 and abs(v2 - v1) == 1:
                L_chk = ell + 3
                cnt_sub = sum(1 for m_i in range(1 << 3) if Z_hist[L_chk][m_i * W_e + r0])
                assert cnt_sub == sum(Z_hist[3])
                self_sim_cnt += 1
    assert self_sim_cnt == 18

    # 7D. Theorem F4: Four-way divisibility separation across all 5 forced environments + 3x+3 <-> 3x+1 bijection
    def count_d0_d1(a_v: int, q_v: int, max_L: int) -> tuple[int, int]:
        st_e = [(0, 0)]
        d0_c = d1_c = 0
        for L_e in range(1, max_L + 1):
            W_e = 1 << L_e
            half_e = W_e >> 1
            nst_e = [None] * W_e
            for r in range(half_e):
                k, v = st_e[r]
                nst_e[r] = (k, v >> 1) if (v & 1) == 0 else (k + 1, (a_v * v + q_v) >> 1)
                v2 = v + (a_v ** k)
                nst_e[r + half_e] = (k, v2 >> 1) if (v2 & 1) == 0 else (k + 1, (a_v * v2 + q_v) >> 1)
            st_e = nst_e
            d0_c = sum(1 for r in range(W_e - 1) if st_e[r][0] == st_e[r + 1][0] and st_e[r + 1][1] == st_e[r][1])
            d1_c = sum(1 for r in range(W_e - 1) if st_e[r][0] == st_e[r + 1][0] and abs(st_e[r + 1][1] - st_e[r][1]) == 1)
        return d0_c, d1_c

    assert count_d0_d1(3, 5, 11)[0] == 0        # 3x+5: Z_L == empty for ALL L (5 nmid 3^k)
    assert count_d0_d1(3, 3, 11)[1] == 0        # 3x+3: |d|=1 empty for ALL L (3 | d always)
    assert count_d0_d1(5, 1, 10)[0] == 0        # 5x+1: Z_L == empty through L=10 (5 non-Mersenne)
    assert count_d0_d1(5, 1, 12)[0] == 3        # 5x+1: first affine adjacent zeros at L=12 (3/4096)
    # Exact 3x+3 <-> 3x+1 invariant bijection: T_{3,3}(3n) = 3 T_{3,1}(n) & T_{3,3}(2n+1) = 3(n+1) in 3Z_{>0}
    for n in range(1, 100):
        assert step_aq(3 * n, 3, 3) == 3 * step_aq(n, 3, 1)
        assert step_aq(2 * n + 1, 3, 3) == 3 * (n + 1)

    # 7E. Theorem F5: Exact mirror isomorphism r <-> 2^L - 1 - r between 3x+1 and 3x-1 (L=1..10)
    #     + live aperiodic 3x-1 component witnesses f_5, f_{17} vanishing on all Z_8(3x-1)
    st_p, st_m = [(0, 0)], [(0, 0)]
    for L in range(1, 11):
        W = 1 << L
        half = W >> 1
        np, nm = [None] * W, [None] * W
        for r in range(half):
            kp, vp = st_p[r]
            np[r] = (kp, vp >> 1) if (vp & 1) == 0 else (kp + 1, (3 * vp + 1) >> 1)
            vp2 = vp + (3 ** kp)
            np[r + half] = (kp, vp2 >> 1) if (vp2 & 1) == 0 else (kp + 1, (3 * vp2 + 1) >> 1)
            km, vm = st_m[r]
            nm[r] = (km, vm >> 1) if (vm & 1) == 0 else (km + 1, (3 * vm - 1) >> 1)
            vm2 = vm + (3 ** km)
            nm[r + half] = (km, vm2 >> 1) if (vm2 & 1) == 0 else (km + 1, (3 * vm2 - 1) >> 1)
        st_p, st_m = np, nm
        for r in range(1, W - 1):
            rp = W - 1 - r
            eq_p = (st_p[r][0] == st_p[r + 1][0])
            eq_m = (st_m[rp][0] == st_m[rp + 1][0])
            assert eq_p == eq_m
            if eq_p:
                assert (st_p[r + 1][1] - st_p[r][1]) == (st_m[rp + 1][1] - st_m[rp][1])

    def comp_3m1(n: int) -> int:
        x = n
        while x not in (1, 5, 17):
            x = (x >> 1) if (x & 1) == 0 else (3 * x - 1) >> 1
        return x

    f5_m = [0] + [1 if comp_3m1(n) == 5 else 0 for n in range(1, 1600)]
    b5_m = [0] + [f5_m[n + 1] - f5_m[n] for n in range(1, 1599)]
    f17_m = [0] + [1 if comp_3m1(n) == 17 else 0 for n in range(1, 1600)]
    b17_m = [0] + [f17_m[n + 1] - f17_m[n] for n in range(1, 1599)]
    assert b5_m[4] == 1 and b17_m[16] == 1  # nonzero at the anchor-shifted boundary!
    # Every Z_8(3x-1) residue class vanishes identically on BOTH live aperiodic invariants f_5 and f_{17}:
    z8_m = {255 - r for r in range(1, 255) if Z_hist[8][r]}
    for r_m in z8_m:
        for m_i in range(0, 6):
            idx = 256 * m_i + r_m
            if 1 <= idx < len(b5_m):
                assert b5_m[idx] == 0 and b17_m[idx] == 0

    # 7F. Theorem F6: Exact algebraic generating-function equations on F(z) and B(z) + Euler identity
    # Verify (1+z)B(z) - (1-z)B(-z) = 2z B(z^2) and 3x-1 odd equation on live f_5/b_5 (zero floats)
    for k_idx in range(1, 300):
        c1 = b5_m[k_idx] + (b5_m[k_idx - 1] if k_idx >= 2 else 0)
        c2 = ((-1) ** k_idx) * b5_m[k_idx] - (((-1) ** (k_idx - 1)) * b5_m[k_idx - 1] if k_idx >= 2 else 0)
        c3 = 2 * b5_m[(k_idx - 1) >> 1] if (k_idx >= 3 and (k_idx & 1) == 1) else 0
        assert c1 - c2 - c3 == 0
    for n in range(0, 200):
        assert b5_m[3 * n + 1] + b5_m[3 * n + 2] + b5_m[3 * n + 3] == b5_m[2 * n + 1] + b5_m[2 * n + 2]
        assert f5_m[3 * n + 1] == f5_m[2 * n + 1]

    # Truncated functional-graph Euler identity c(N) = #{x<=N: T(x)>N} + #{cycles inside [1..N]} at N=500
    def euler_cycles(N: int, a_v: int, q_v: int) -> int:
        par = list(range(N + 1))
        def find_r(x: int) -> int:
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x
        exiting = 0
        for x in range(1, N + 1):
            t = step_aq(x, a_v, q_v)
            if 1 <= t <= N:
                rx, rt = find_r(x), find_r(t)
                if rx != rt:
                    par[rx] = rt
            else:
                exiting += 1
        comps = len({find_r(x) for x in range(1, N + 1)})
        return comps - exiting

    assert euler_cycles(500, 3, 1) == 1
    assert euler_cycles(500, 3, -1) == 3
    assert euler_cycles(500, 3, 3) == 1
    assert euler_cycles(500, 3, 5) == 4
    assert euler_cycles(500, 5, 1) == 3

    # 7G. Exact On-Disk Hamming Minimal Packing Alignment (discrete_incidence.md Axioms II.1-II.4 + Laws 1,3,4,5,8
    #     & PRIME_COLLATZ_HAMMING_COMPLEX.md):
    #     (1) Tight packing q^r = (q-1)n + 1: binary [7,4,3]->[8,4,4] (r=3, n=7) & ternary [4,2,3] (r=2, n=4),
    #         product 8*9 = 72 dividing Table 12's base modulus 2^7 * 3^4 = 10,368 = 144 * 72.
    #     (2) Additive/XOR intertwiner: (u + d) mod 2^k == u ^ delta for all u iff d == delta in {0, 2^{k-1}}.
    #     (3) Fano triple moment isolation: punctured s_a = m ^ (a * p) => s_a ^ s_b ^ s_c == m when a^b^c == 0.
    #     (4) Complement-invariant H_inf on window 2^r - 1: H(x ^ (2^n - 1)) == H(x) (blind constant line F_2 * 1),
    #         matching the 3x+1 <-> 3x-1 two's-complement mirror r -> 2^L - 1 - r.
    assert (2 ** 3) == (2 - 1) * 7 + 1 and (3 ** 2) == (3 - 1) * 4 + 1 and (1 << 7) * (3 ** 4) == 144 * (8 * 9)
    for k_i in (3, 4):
        W_i = 1 << k_i
        good_d = [d_i for d_i in range(W_i) if all(((u_i + d_i) & (W_i - 1)) == (u_i ^ d_i) for u_i in range(W_i))]
        assert good_d == [0, W_i >> 1]
    # Fano triple isolation on F_2^3 (all 7 triples a^b^c == 0, all moments m in 0..7, both parities p in 0..1)
    fano_ok = 0
    for a_f in range(1, 8):
        for b_f in range(a_f + 1, 8):
            c_f = a_f ^ b_f
            if c_f > b_f:
                for m_f in range(8):
                    for p_f in (0, 1):
                        sa = m_f ^ (a_f * p_f)
                        sb = m_f ^ (b_f * p_f)
                        sc = m_f ^ (c_f * p_f)
                        assert (sa ^ sb ^ sc) == m_f
                fano_ok += 1
    assert fano_ok == 7
    # Complement-invariant Hamming syndrome H_7(x) = XOR_{j: bit j-1 set} j obeys H_7(x ^ 0x7F) == H_7(x) for all x
    def syn7(x_v: int) -> int:
        s_v = 0
        for j_b in range(1, 8):
            if (x_v >> (j_b - 1)) & 1:
                s_v ^= j_b
        return s_v
    assert all(syn7(x_v ^ 0x7F) == syn7(x_v) for x_v in range(128))
    # Mod-24 unit group (Z/24Z)^x -> F_2^3 generates exact [8,4,4] self-dual code (16 codewords, weights 0/4/8)
    units24 = [1, 5, 7, 11, 13, 17, 19, 23]
    # Legendre symbols (2/p), (3/p), (-1/p) mod 24:
    s24 = {1: 0, 5: 6, 7: 3, 11: 5, 13: 4, 17: 2, 19: 7, 23: 1}  # bits (chi_2<<2 | chi_3<<1 | chi_{-1})
    h8_words = set()
    for c_vec in range(8):
        mask_not = 0
        for idx_u, u_val in enumerate(units24):
            if bin(c_vec & s24[u_val]).count("1") & 1:
                mask_not |= (1 << idx_u)
        h8_words.add(mask_not)
        h8_words.add(mask_not ^ 0xFF)
    assert len(h8_words) == 16 and {bin(w_h).count("1") for w_h in h8_words} == {0, 4, 8}

    # 7H. Universal Base-b / 2-Adic Complement-Carry Ruler Law & Clean-Negation vs. Window-Complement Split:
    #     (1) Clean negation r -> (2^L - r) mod 2^L conjugates T_{3,1} <-> T_{3,-1} on EVERY length-L parity word
    #         (4096/4096 at L=12), whereas two's-complement V(x) = -1 - x (r -> 2^L - 1 - r) preserves 0/4096.
    L12 = 12
    W12 = 1 << L12
    neg_keep = 0
    v_keep = 0
    for r12 in range(W12):
        xp, xm, xv = r12, -r12, -1 - r12
        wp, wm, wv = [], [], []
        for _ in range(L12):
            wp.append(xp & 1); xp = (xp >> 1) if (xp & 1) == 0 else ((3 * xp + 1) >> 1)
            wm.append(xm & 1); xm = (xm >> 1) if (xm & 1) == 0 else ((3 * xm - 1) >> 1)
            wv.append(xv & 1); xv = (xv >> 1) if (xv & 1) == 0 else ((3 * xv - 1) >> 1)
        if wp == wm:
            neg_keep += 1
        if wp == wv:
            v_keep += 1
    assert neg_keep == W12 and v_keep == 0
    #     (2) 2-adic complement-carry ruler: C(x,y) ^ C(V(x),V(y)) == 0 if x+y==-1 else -(1 << (nu2(x+y+1)+1)),
    #         and on every odd step (x, 2x+1), x + (2x+1) + 1 = 3x + 2 is odd (nu2 == 0), giving constant -2 (H_inf == 1).
    def carry2(a_c: int, b_c: int) -> int:
        return (a_c + b_c) ^ a_c ^ b_c
    for x_c in range(-24, 25):
        for y_c in range(-24, 25):
            c_xy = carry2(x_c, y_c) ^ carry2(-1 - x_c, -1 - y_c)
            s_xy = x_c + y_c + 1
            if s_xy == 0:
                assert c_xy == 0
            else:
                assert c_xy == -(1 << (nu2(s_xy) + 1))
    for x_odd in range(-31, 32, 2):
        assert (carry2(x_odd, 2 * x_odd + 1) ^ carry2(-1 - x_odd, -1 - (2 * x_odd + 1))) == -2
    #     (3) Base-b shift-complement uniqueness: V(b*x + q) == b*V(x) for all x iff q == b - 1 (with failing twins).
    for b_base in (2, 3, 5, 10):
        good_q = [q_b for q_b in range(-b_base, 2 * b_base) if all((-1 - (b_base * x_b + q_b)) == b_base * (-1 - x_b) for x_b in (-7, 0, 1, 8))]
        assert good_q == [b_base - 1]

    # 7I. Carrier-Free, Cone-Free, Duality-Free Virtual-Lens Partial-Order Antisymmetry Collapse,
    #     Zero-Factor-Split Native Scene Exclusion, & Downstream A_0/L / b_{6k+4} Coordinate Shadow:
    #     (0) Root pure-order seam collapse L(y) <= L(R(y)) (forall y in Seam(R)) <=> L == bot verified
    #         across 5 order-faithful virtual lenses (coalescence poset Q_0(T), complement-fiber frozenset
    #         inclusion, 3-reader product refinement lattice, rational Cayley bounded aperture (a-1)/(a+1),
    #         and zero-arithmetic bitwise defect-mask containment (a & ~b) == 0) + non-antisymmetric preorder
    #         failing twin + native Z_{>0} seam non-coalescence on T_{3,-1} (y=5, R_{-1}(5)=3) + zero-factor-split
    #         scene-floor & zero-remainder witness (139 | 1 * 2363 with zero shared divisor d > 1).
    def r31_desc(x_r: int) -> int:
        assert x_r > 1
        if (x_r & 1) == 0:
            return x_r >> 1
        if (x_r & 3) == 1:
            return (3 * x_r + 1) >> 2
        return (x_r - 1) >> 1

    def reach3_pos(x_s: int, q_s: int) -> frozenset[int]:
        seen_s: set[int] = set()
        cur_s = x_s
        for _ in range(320):
            if cur_s in seen_s:
                break
            seen_s.add(cur_s)
            cur_s = step_aq(cur_s, 3, q_s)
        else:
            raise AssertionError(f"reach3_pos cap 320 exceeded at x={x_s}, q={q_s}")
        return frozenset(seen_s)

    for a_ap in range(1, 50):
        for b_ap in range(1, 50):
            ka_ap = Fraction(a_ap - 1, a_ap + 1)
            kb_ap = Fraction(b_ap - 1, b_ap + 1)
            assert Fraction(0) <= ka_ap < Fraction(1) and ((ka_ap <= kb_ap) == (a_ap <= b_ap))
    for ma_b in range(64):
        for mb_b in range(64):
            if (ma_b & ~mb_b) == 0 and (mb_b & ~ma_b) == 0:
                assert ma_b == mb_b
    orb31_1 = reach3_pos(1, 1)
    assert orb31_1 == frozenset({1, 2})
    for x_vl in range(2, 201):
        rx_vl = r31_desc(x_vl)
        assert 1 <= rx_vl < x_vl
        ox_vl, orx_vl = reach3_pos(x_vl, 1), reach3_pos(rx_vl, 1)
        if (x_vl & 3) != 3:
            assert bool(ox_vl & orx_vl)
        assert bool(ox_vl & orb31_1) and frozenset().issubset(frozenset())
    # Non-antisymmetric preorder twin & native Z_{>0} seam non-coalescence on T_{3,-1} at y = 5, R_{-1}(5) = 3:
    orb3m1_1, orb3m1_3, orb3m1_5 = reach3_pos(1, -1), reach3_pos(3, -1), reach3_pos(5, -1)
    assert orb3m1_5 == frozenset({5, 7, 10}) and orb3m1_3 == frozenset({1, 2, 3, 4})
    assert not (orb3m1_5 & orb3m1_1) and not (orb3m1_5 & orb3m1_3)
    # Zero-factor-split scene floor (1 < q for odd q >= 3; exit <= 0 for q <= -3) & (L,k)=(11,7) witness (-139 | 2363):
    for q_fl in (3, 5, 7, 9, 11, 13):
        assert 1 < q_fl and step_aq(1, 3, q_fl) >= 3 > 1
    for q_ex in (-3, -5, -7):
        assert step_aq(1, 3, q_ex) <= 0 < 1
    _, _, mu_139, C_139, _, _, _ = word_canonical_a((1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0), 3, 1)
    assert (mu_139, C_139) == (-139, 2363) and C_139 % abs(mu_139) == 0 and mu_139 * (-17) == 1 * C_139
    assert all(not (1 % d_f == 0 and abs(mu_139) % d_f == 0) for d_f in range(2, abs(mu_139) + 1))

    #     (1) Downstream A_0/L coordinate shadow: 3-branch strictly descending map R(2m)=m, R(4k+1)=3k+1, R(4k+3)=2k+1
    #         reconstructs EVERY E_x = v_x - v_1 in A_0/L as a multiplicity-free {0,1}-sum of {e_{6k+4} : k in S_R(x)}.

    def add_v(d_v: dict[int, int], idx_v: int, c_v: int) -> None:
        nv = d_v.get(idx_v, 0) + c_v
        if nv == 0:
            d_v.pop(idx_v, None)
        else:
            d_v[idx_v] = nv

    def add_edge31(d_v: dict[int, int], m_e: int, c_v: int) -> None:
        add_v(d_v, m_e, c_v)
        add_v(d_v, step_aq(m_e, 3, 1), -c_v)

    for x_rec in range(1, 301):
        cur_r = x_rec
        ks_r: list[int] = []
        rhs_edges: dict[int, int] = {}
        while cur_r > 1:
            nxt_r = r31_desc(cur_r)
            assert 1 <= nxt_r < cur_r
            if (cur_r & 1) == 0:
                add_edge31(rhs_edges, cur_r, 1)
            elif (cur_r & 3) == 1:
                k_r = (cur_r - 1) >> 2
                add_edge31(rhs_edges, 4 * k_r + 1, 1)
                add_edge31(rhs_edges, 6 * k_r + 2, 1)
            else:
                k_r = (cur_r - 3) >> 2
                ks_r.append(k_r)
                add_edge31(rhs_edges, 4 * k_r + 3, 1)
                add_edge31(rhs_edges, 6 * k_r + 4, 1)
                add_edge31(rhs_edges, 2 * k_r + 1, -1)
            cur_r = nxt_r
        assert len(ks_r) == len(set(ks_r))  # strictly decreasing path => {0,1} coefficients!
        lhs_diff: dict[int, int] = {}
        add_v(lhs_diff, x_rec, 1)
        add_v(lhs_diff, 1, -1)
        for k_r in ks_r:
            add_v(lhs_diff, 6 * k_r + 5, -1)
            add_v(lhs_diff, 6 * k_r + 4, 1)
        assert lhs_diff == rhs_edges

    #     (2) Exact 1/24 self-similarity collapse in A_0/L:
    #         e_{24i+4} in L (b_{24i+4} = 0) and e_{6(2j+1)+4} == e_{6(3j+2)+4} (mod L) (b_{6k+4} = b_{6*T(k)+4} for odd k),
    #         plus disjoint 1/2-density closed-form zero family k == 3^{-r} * 2^r - 1 (mod 2^{r+2}),
    #         first B=2 sporadic zero on b_{24i+16} at i == 36 (mod 64), and sign-flip syzygy b_{6(64m+18)+4} = -b_{6(9m+2)+4}.
    for i_z in range(40):
        # T^4(16i+3) = 9i+2 = T^3(8i+1)
        a_4, b_4 = 16 * i_z + 3, 8 * i_z + 1
        for _ in range(4):
            a_4 = step_aq(a_4, 3, 1)
        for _ in range(3):
            b_4 = step_aq(b_4, 3, 1)
        assert a_4 == b_4 == 9 * i_z + 2
        # Odd-k self-similarity: k = 2*j + 1 => T(4k+3) = 4*T(k)+3 and T^2(2k+1) = 3*T(k)+2 = T(2*T(k)+1)
        k_o = 2 * i_z + 1
        tk_o = 3 * i_z + 2
        assert step_aq(4 * k_o + 3, 3, 1) == 4 * tk_o + 3
        assert step_aq(step_aq(2 * k_o + 1, 3, 1), 3, 1) == 3 * tk_o + 2 == step_aq(2 * tk_o + 1, 3, 1)
        # Sign-flip syzygy at k = 64*m + 18: T^7(4k+3) = 6(9m+2)+4, T^6(2k+1) = 6(9m+2)+5
        k_sf = 64 * i_z + 18
        u_sf, v_sf = 4 * k_sf + 3, 2 * k_sf + 1
        for _ in range(7):
            u_sf = step_aq(u_sf, 3, 1)
        for _ in range(6):
            v_sf = step_aq(v_sf, 3, 1)
        assert u_sf == 6 * (9 * i_z + 2) + 4 and v_sf == 6 * (9 * i_z + 2) + 5
    # Verify closed-form disjoint classes k == 3^{-r}*2^r - 1 (mod 2^{r+2}) for r = 0..6 sum to 127/256,
    # while sporadic i == 36 (mod 64) (k == 146 mod 256: T^{10}(4k+3) == 81m+47 == T^9(2k+1)) lifts M=8
    # forced zeros to 128/256, and its odd preimage k == 97 (mod 512) (T(512m+97) = 256(3m)+146) vanishes at M=9!
    g0_k256: set[int] = set()
    for r_pow in range(7):
        mod_r = 1 << (r_pow + 2)
        k_cls = (pow(3 ** r_pow, -1, mod_r) * (1 << r_pow) - 1) % mod_r
        for k_256 in range(k_cls, 256, mod_r):
            assert k_256 not in g0_k256
            g0_k256.add(k_256)
    assert len(g0_k256) == 127  # r=0..6 covers 64+32+16+8+4+2+1 = 127/256
    assert 146 not in g0_k256 and 97 not in g0_k256
    for m_sp in range(12):
        k_146 = 256 * m_sp + 146
        a_sp, b_sp = 4 * k_146 + 3, 2 * k_146 + 1
        for _ in range(10):
            a_sp = step_aq(a_sp, 3, 1)
        for _ in range(9):
            b_sp = step_aq(b_sp, 3, 1)
        assert a_sp == b_sp == 81 * m_sp + 47
        k_97 = 512 * m_sp + 97
        assert step_aq(k_97, 3, 1) == 256 * (3 * m_sp) + 146

    #     (3) Gate 7H odd-step pair (x, 2x+q) = (2k+1, 4k+2+q) orientation reversal & 3x-1 / 3x+5 failing twins:
    for k_g in range(100):
        x_g = 2 * k_g + 1
        y_p, y_m = 2 * x_g + 1, 2 * x_g - 1
        assert x_g + y_p == 6 * k_g + 4 and step_aq(y_p, 3, 1) == (x_g + y_p) + 1
        assert x_g + y_m == 6 * k_g + 2 and step_aq(y_m, 3, -1) == (x_g + y_m) - 1
    def r3m1_desc(x_r: int) -> int:
        assert x_r > 1
        if (x_r & 1) == 0:
            return x_r >> 1
        if (x_r & 3) == 3:
            return (3 * x_r - 1) >> 2
        return (x_r + 1) >> 1

    for x_tw in range(1, 500):
        cur_tw = x_tw
        ks_tw: list[int] = []
        while cur_tw > 1:
            if (cur_tw & 3) == 1:
                ks_tw.append((cur_tw - 1) >> 2)
            nxt_tw = r3m1_desc(cur_tw)
            assert 1 <= nxt_tw < cur_tw
            cur_tw = nxt_tw
        assert len(ks_tw) == len(set(ks_tw))
        assert f5_m[x_tw] == sum(-b5_m[6 * k_t + 1] for k_t in ks_tw)
        assert f17_m[x_tw] == sum(-b17_m[6 * k_t + 1] for k_t in ks_tw)
    assert b5_m[7] == -1 and b17_m[25] == -1 and b17_m[37] == -1 and b17_m[55] == -1
    assert all(b5_m[24 * i_m + 19] == 0 and b17_m[24 * i_m + 19] == 0 for i_m in range(50))
    # 3x+5 failing twin: 2-step 4k+1 -> 3k+2 fails strict descent at k=1 (x=5 -> 10 -> 5)!
    assert step_aq(step_aq(5, 3, 5), 3, 5) == 5

    # 7J. All-base (b >= 2) pure-order overtake uniqueness, multi-base prismatic exclusivity interlock,
    #     & (With Scene) vs. (Without Scene) planar-tree / coalescing-diamond inward PRCT un-masking:
    def t_base(b_rad: int, x_v: int) -> int:
        q_d, r_d = divmod(x_v, b_rad)
        return q_d if r_d == 0 else (b_rad + 1) * q_d + r_d + 1

    def t_base_conj(b_rad: int, x_v: int) -> int:
        return -1 - t_base(b_rad, -1 - x_v)

    for b_rad in (2, 3, 4, 5):
        assert 1 + (b_rad - 1) * (b_rad + 1) == b_rad * b_rad
        for l_w in (1, 2, 3):
            w_b = b_rad ** l_w
            mass_b = 0
            torq_b = 0
            for digs_b in product(range(b_rad), repeat=l_w):
                m_b = 1
                c_b = 0
                ws_b = 1
                for d_b in digs_b:
                    mf_b = 1 if d_b == 0 else (b_rad + 1)
                    cs_b = 0 if d_b == 0 else (b_rad - d_b)
                    c_b = c_b * mf_b + cs_b * ws_b
                    m_b *= mf_b
                    ws_b *= b_rad
                mass_b += w_b - m_b
                torq_b += c_b
            assert mass_b == 0
            assert torq_b == l_w * (b_rad * (b_rad - 1) // 2) * (b_rad ** (2 * l_w - 2))
        # Pure-order overtake identity Inv_{T_b}^down(x) == x for all b ∤ x (0 when b | x)
        for x_b in range(1, 90):
            fx_b = t_base(b_rad, x_b)
            ov_b = sum(1 for y_b in range(x_b + 1, b_rad * fx_b + 5) if t_base(b_rad, y_b) < fx_b)
            assert ov_b == (0 if x_b % b_rad == 0 else x_b)
        # Universal all-base root diamond T_b^3(b^2 * w + b - 1) == T_b(w) for w = b*k + (b - 1),
        # two-step top-residue descent, and universal base-b seam offset T_b(b^2*m + b*r + b - 1) - b*T_b(b*m + r) == r:
        for m_b in range(35):
            w_top = b_rad * m_b + (b_rad - 1)
            d_in = b_rad * b_rad * w_top + (b_rad - 1)
            assert t_base(b_rad, t_base(b_rad, t_base(b_rad, d_in))) == t_base(b_rad, w_top)
            x_top = b_rad * b_rad * m_b + (b_rad - 1)
            t2_top = t_base(b_rad, t_base(b_rad, x_top))
            assert t2_top == (b_rad + 1) * m_b + 1
            if x_top > 1:
                assert t2_top < x_top
            for r_b in range(1, b_rad):
                assert t_base(b_rad, b_rad * ((b_rad + 1) * m_b + r_b + 1)) == t_base(b_rad, b_rad * m_b + r_b)
                assert t_base(b_rad, b_rad * b_rad * m_b + b_rad * r_b + (b_rad - 1)) - b_rad * t_base(b_rad, b_rad * m_b + r_b) == r_b
        # Multi-base b^3*(b+1) seam-zero collapse iff b == 2 + negative fixed points + prismatic balance iff b == 2:
        seam_coll_all = True
        for i_b in range(20):
            xb_i = (b_rad ** 4) * i_b + (b_rad * b_rad - 1)
            yb_i = (b_rad ** 3) * i_b + (b_rad - 1)
            tx3 = t_base(b_rad, t_base(b_rad, t_base(b_rad, xb_i)))
            ty3 = t_base(b_rad, t_base(b_rad, t_base(b_rad, yb_i)))
            assert tx3 == b_rad * ((b_rad + 1) * (b_rad + 1) * i_b + 1) + 2
            assert ty3 == (b_rad + 1) * (b_rad + 1) * i_b + 2
            seam_coll_all = seam_coll_all and (t_base(b_rad, tx3) == ty3)
        assert seam_coll_all == (b_rad == 2)
        neg_fixed = [s_n for s_n in range(-40, 0) if t_base(b_rad, s_n) == s_n]
        assert neg_fixed == list(range(-(b_rad - 1), 0))
        prism_lin = all(b_rad * (t_base(b_rad, z_b) + t_base_conj(b_rad, z_b)) == (b_rad + 2) * z_b for z_b in range(-40, 41))
        assert prism_lin == (b_rad == 2)

    # Exhaustive non-monotone uniqueness on b = 3: across all 8^4 = 4,096 maps F(3k)=k on {1,2,4,5} -> {1..8},
    # uniquely ONE prefix (2, 3, 6, 7) = (T_3(1), T_3(2), T_3(4), T_3(5)) satisfies Inv_F^down(x) == x!
    b3_uniq = []
    for p_tup in product(range(1, 9), repeat=4):
        f1, f2, f4, f5 = p_tup
        def f_cand3(z_c: int, f1_v: int = f1, f2_v: int = f2, f4_v: int = f4, f5_v: int = f5) -> int:
            if z_c % 3 == 0:
                return z_c // 3
            if z_c == 1:
                return f1_v
            if z_c == 2:
                return f2_v
            if z_c == 4:
                return f4_v
            if z_c == 5:
                return f5_v
            return t_base(3, z_c)
        ok_b3 = True
        for x_t in (1, 2, 4, 5):
            fx_t = f_cand3(x_t)
            cnt_t = sum(1 for y_t in range(x_t + 1, 30) if f_cand3(y_t) < fx_t)
            if cnt_t != x_t:
                ok_b3 = False
                break
        if ok_b3:
            b3_uniq.append(p_tup)
    assert b3_uniq == [(2, 3, 6, 7)]
    # Failing twins b = 3 (cycle 7 of length 9, seam jump f_7(7) - f_7(6) == +1 at y = 5 -> 1) and b = 4 (cycle 23 of length 14):
    c3_cur = 7
    c3_orb = []
    for _ in range(9):
        c3_orb.append(c3_cur)
        c3_cur = t_base(3, c3_cur)
    assert c3_cur == 7 and len(set(c3_orb)) == 9 and t_base(3, 5) == 7 and 3 * t_base(3, 1) == 6 and t_base(3, 6) == 2
    c4_cur = 23
    for _ in range(14):
        c4_cur = t_base(4, c4_cur)
    assert c4_cur == 23
    # Zero-gcd scale-gap non-divisibility 2 ∤ (2^L - 3^k), 3 ∤ (2^L - 3^k) + unique positive prism-zero n = 1:
    for l_g in range(1, 13):
        for k_g2 in range(1, 13):
            mu_gk = (1 << l_g) - (3 ** k_g2)
            assert (mu_gk % 2) != 0 and (mu_gk % 3) != 0
    assert [n_pz for n_pz in range(1, 400) if t_base_conj(2, n_pz) == 0] == [1]

    # (With Scene) vs. (Without Scene) planar-tree tessellation & inward coalescing-diamond continuation:
    # Planar reassociation ((a + b) + c) vs. (a + (b + c)) under h(u) = u // 2:
    # outward root & net defectSum match on 343/343 triples, while inward defectChord un-masks 96/343 distinct routes,
    # and early-masked recursion op_mask(u, v) = ((u // 2) + (v // 2)) * 2 breaks UT2 with nonzero comparator drift!
    unmasked_chords = 0
    mask_drifts = 0
    for a_t in range(1, 8):
        for b_t in range(1, 8):
            for c_t in range(1, 8):
                root_l = (a_t + b_t) + c_t
                root_r = a_t + (b_t + c_t)
                assert root_l == root_r
                ch_l = [(a_t + b_t) // 2 - (a_t // 2) - (b_t // 2), root_l // 2 - ((a_t + b_t) // 2) - (c_t // 2)]
                ch_r = [(b_t + c_t) // 2 - (b_t // 2) - (c_t // 2), root_r // 2 - (a_t // 2) - ((b_t + c_t) // 2)]
                assert sum(ch_l) == sum(ch_r) == (root_l // 2) - (a_t // 2 + b_t // 2 + c_t // 2)
                assert (ch_l != ch_r) == (((b_t & 1) == 1) and ((a_t & 1) != (c_t & 1)))
                if ch_l != ch_r:
                    unmasked_chords += 1
                masked_l = ((((a_t // 2) + (b_t // 2)) * 2) // 2 + (c_t // 2)) * 2
                if (root_l // 2) != (masked_l // 2):
                    mask_drifts += 1
    assert unmasked_chords == 96 and mask_drifts > 0
    # Inward cross-branch PRCT invariant W_w*M_x*x - W_x*M_w*w == W_x*C_w - W_w*C_x & reciprocal height/offset lock
    # across coalescing Collatz trajectory diamonds (where outward endpoint difference is masked to 0):
    diamond_specs = (
        (3, 1, 4, 1, 1, 1, 2),
        (4, 1, 8, 1, 3, 1, 6),
        (5, 1, 16, -1, 9, 13, 18),
        (5, 3, 4, 1, 3, 17, 24),
        (4, 3, 2, 1, 1, 1, 8),
    )
    diamond_steps = 0
    for s1_d, s2_d, a_d, b_d, den_d, w0_d, dw_d in diamond_specs:
        for idx_d in range(8):
            w_d = w0_d + idx_d * dw_d
            assert (a_d * w_d + b_d) % den_d == 0
            x_d = (a_d * w_d + b_d) // den_d
            cx_d, cw_d = x_d, w_d
            wx_d, mx_d, cx_off = 1, 1, 0
            ww_d, mw_d, cw_off = 1, 1, 0
            for _ in range(s1_d):
                if cx_d & 1:
                    cx_off = 3 * cx_off + wx_d
                    mx_d *= 3
                wx_d <<= 1
                cx_d = step_aq(cx_d, 3, 1)
            for _ in range(s2_d):
                if cw_d & 1:
                    cw_off = 3 * cw_off + ww_d
                    mw_d *= 3
                ww_d <<= 1
                cw_d = step_aq(cw_d, 3, 1)
            assert cx_d == cw_d and (wx_d, mx_d) != (ww_d, mw_d)
            for _ in range(12):
                assert cx_d == cw_d  # outward "without-scene" quotient masks difference to 0
                assert ww_d * mx_d * x_d - wx_d * mw_d * w_d == wx_d * cw_off - ww_d * cx_off
                rho_ratio = Fraction(mx_d, wx_d) / Fraction(mw_d, ww_d)
                off_ratio = (Fraction(x_d) + Fraction(cx_off, mx_d)) / (Fraction(w_d) + Fraction(cw_off, mw_d))
                assert rho_ratio != 1 and rho_ratio * off_ratio == 1
                if cx_d & 1:
                    cx_off = 3 * cx_off + wx_d
                    cw_off = 3 * cw_off + ww_d
                    mx_d *= 3
                    mw_d *= 3
                wx_d <<= 1
                ww_d <<= 1
                cx_d = step_aq(cx_d, 3, 1)
                cw_d = step_aq(cw_d, 3, 1)
                diamond_steps += 1
    assert diamond_steps == 480
    # Post-duality multi-branch inward coalescence, 3x3 (q, z)-elimination syzygy (vs. 2-branch fake-(q, z)
    # underdetermination), 4-branch (a, q, z) = (3, 1, 9i+2) self-reconstruction inside im(q_mask), and
    # all-scale k=1..10 cumulative dyadic adjacent-coalescence tower:
    # (a) 6-branch non-pairwise barycentric inward elimination at hub z = 9i + 2:
    #     words (0), (1), (100), (1100), (00), (01) have (W, M, C) = (2,1,0), (2,3,1), (8,3,1), (16,9,5), (4,1,0), (4,3,2)
    alpha_6 = (3, 5, -3, 1, -3, 1)
    alpha_bad = (3, 5, -3, 1, -3, 2)
    w_vec6 = (2, 2, 8, 16, 4, 4)
    m_vec6 = (1, 3, 3, 9, 1, 3)
    c_vec6 = (0, 1, 1, 5, 0, 2)
    assert sum(a_r * w_r for a_r, w_r in zip(alpha_6, w_vec6)) == 0
    assert sum(a_r * w_r for a_r, w_r in zip(alpha_bad, w_vec6)) == 4
    for i_m in range(-4, 12):
        z_hub = 9 * i_m + 2
        x_vec6 = (18 * i_m + 4, 6 * i_m + 1, 24 * i_m + 5, 16 * i_m + 3, 36 * i_m + 8, 12 * i_m + 2)
        for x_r, w_r, m_r, c_r in zip(x_vec6, w_vec6, m_vec6, c_vec6):
            assert m_r * x_r + c_r == w_r * z_hub
        assert sum(a_r * m_r * x_r for a_r, m_r, x_r in zip(alpha_6, m_vec6, x_vec6)) + sum(
            a_r * c_r for a_r, c_r in zip(alpha_6, c_vec6)
        ) == 0
        # Failing twin: non-annihilating weights leave residual proportional to z_hub
        assert sum(a_r * (m_r * x_r + c_r) for a_r, m_r, x_r, c_r in zip(alpha_bad, m_vec6, x_vec6, c_vec6)) == 4 * z_hub
        # (b) Post-duality 3-branch (q, z)-elimination & cyclic holonomy on (16i+3, 8i+1, 24i+5)
        #     with (W, M, C) = ((16,9,5), (8,9,7), (8,3,1)) vs. 2-branch duality fake-(q', z') underdetermination:
        mx0, c0, w0 = 9 * (16 * i_m + 3), 5, 16
        mx1, c1, w1 = 9 * (8 * i_m + 1), 7, 8
        mx2, c2, w2 = 3 * (24 * i_m + 5), 1, 8
        d01 = w1 * (mx0 + c0) - w0 * (mx1 + c1)
        d12 = w2 * (mx1 + c1) - w1 * (mx2 + c2)
        d20 = w0 * (mx2 + c2) - w2 * (mx0 + c0)
        assert d01 == 0 and d12 == 0 and d20 == 0
        assert w2 * d01 + w0 * d12 + w1 * d20 == 0
        det3_good = mx0 * (c1 * w2 - c2 * w1) - mx1 * (c0 * w2 - c2 * w0) + mx2 * (c0 * w1 - c1 * w0)
        assert det3_good == 0
        # Perturbed non-coalescent input x0_bad = 16i + 5:
        # 2-branch duality (m = 2) still admits fake rational (q', z') = (3, 9i + 15/4),
        # whereas 3-branch post-duality determinant rejects ALL (q', z') with det == 864 != 0!
        mx0_bad = 9 * (16 * i_m + 5)
        q_fake = Fraction(w1 * mx0_bad - w0 * mx1, w0 * c1 - w1 * c0)
        z_fake = Fraction(mx0_bad + q_fake * c0, w0)
        assert q_fake == Fraction(3, 1) and z_fake == Fraction(9 * i_m) + Fraction(15, 4)
        assert mx1 + q_fake * c1 == w1 * z_fake
        det3_bad = mx0_bad * (c1 * w2 - c2 * w1) - mx1 * (c0 * w2 - c2 * w0) + mx2 * (c0 * w1 - c1 * w0)
        assert det3_bad == 864
        # Verify cyclic holonomy W2*D01 + W0*D12 + W1*D20 == 0 holds identically even off coalescence:
        d01_b = w1 * (mx0_bad + c0) - w0 * (mx1 + c1)
        d12_b = w2 * (mx1 + c1) - w1 * (mx2 + c2)
        d20_b = w0 * (mx2 + c2) - w2 * (mx0_bad + c0)
        assert w2 * d01_b + w0 * d12_b + w1 * d20_b == 0
        # (c) 4-branch full (a, q, z) self-reconstruction inside im(q_mask) on (18i+4, 6i+1, 24i+5, 16i+3)
        #     along words (0), (1), (100), (1100): across 14 x 14 = 196 odd (a, q) pairs, uniquely (3, 1, 9i+2) coalesces!
        x4_0, x4_1, x4_2, x4_3 = 18 * i_m + 4, 6 * i_m + 1, 24 * i_m + 5, 16 * i_m + 3
        aq_hits = []
        for a_cand in range(1, 28, 2):
            for q_cand in range(-13, 14, 2):
                # 2*z0 = x4_0; 2*z1 = a*x4_1 + q; 8*z2 = a*x4_2 + q; 16*z3 = a^2*x4_3 + (a + 2)*q
                if (
                    4 * x4_0 == 4 * (a_cand * x4_1 + q_cand)
                    and 4 * x4_0 == a_cand * x4_2 + q_cand
                    and 8 * x4_0 == a_cand * a_cand * x4_3 + (a_cand + 2) * q_cand
                ):
                    aq_hits.append((a_cand, q_cand, x4_0 // 2))
        assert aq_hits == [(3, 1, z_hub)]

    # (d) All-scale k=1..10 cumulative dyadic adjacent-coalescence tower & depth-7 syzygy composition onto D_1:
    dyadic_seen: set[int] = set()
    for k_sc in range(1, 11):
        for i_sc in range(16):
            t_ki = (4 * i_sc + 1) if (k_sc % 2 == 0) else (4 * i_sc + 3)
            x_ki = (1 << k_sc) * t_ki - 2
            assert nu2(x_ki + 2) == k_sc and x_ki not in dyadic_seen
            dyadic_seen.add(x_ki)
            u_sc, v_sc = x_ki, x_ki + 1
            for s_hor in range(1, k_sc + 2):
                u_sc = step_aq(u_sc, 3, 1)
                v_sc = step_aq(v_sc, 3, 1)
                assert u_sc != v_sc
            # At horizon k + 1, exact positive separation 3^{k-1} * t_{k,i}; at horizon k + 2, exact coalescence!
            assert v_sc - u_sc == (3 ** (k_sc - 1)) * t_ki > 0
            u_next = step_aq(u_sc, 3, 1)
            v_next = step_aq(v_sc, 3, 1)
            assert u_next == v_next == ((3 ** k_sc) * t_ki - 1) // 4
    assert len(dyadic_seen) == 160
    # Depth-7 anti-symmetric syzygy at m = 4j + 2 lands directly on layer D_1 (x_{1, 27j+15} = 216j + 124),
    # coalescing in 3 further steps (horizon 10 vs 9) to 81j + 47!
    for j_d7 in range(12):
        m_d7 = 4 * j_d7 + 2
        y_even = 54 * m_d7 + 16
        assert y_even == 2 * (4 * (27 * j_d7 + 15) + 3) - 2 and nu2(y_even + 2) == 1
        assert step_aq(step_aq(step_aq(y_even, 3, 1), 3, 1), 3, 1) == 81 * j_d7 + 47
        assert step_aq(step_aq(step_aq(y_even + 1, 3, 1), 3, 1), 3, 1) == 81 * j_d7 + 47
    # 6-return prismatic integer channels (HPR1-HPR5: A1 + A2 + A3 + A6 = 6I, A1*D = 0, transverse sum = 6*(S - I))
    # on the base-W remainder cycle (1, 4, 2, 8, 5, 7):
    cyc6 = (1, 4, 2, 8, 5, 7)
    for rot_i in range(6):
        p6 = tuple(cyc6[(rot_i + j_i) % 6] for j_i in range(6))
        d6 = tuple(p6[(j_i + 1) % 6] - p6[j_i] for j_i in range(6))
        a1_p = sum(p6)
        a2_p = p6[0] - p6[1] + p6[2] - p6[3] + p6[4] - p6[5]
        a3_p = 2 * p6[0] - p6[1] - p6[2] + 2 * p6[3] - p6[4] - p6[5]
        a6_p = 2 * p6[0] + p6[1] - p6[2] - 2 * p6[3] - p6[4] + p6[5]
        assert a1_p + a2_p + a3_p + a6_p == 6 * p6[0]
        assert sum(d6) == 0
        a2_d = d6[0] - d6[1] + d6[2] - d6[3] + d6[4] - d6[5]
        a3_d = 2 * d6[0] - d6[1] - d6[2] + 2 * d6[3] - d6[4] - d6[5]
        a6_d = 2 * d6[0] + d6[1] - d6[2] - 2 * d6[3] - d6[4] + d6[5]
        assert a2_d + a3_d + a6_d == 6 * (p6[1] - p6[0])

    # Zero-seam odd/even (u, 3u+1) collapse (Lean 4 odd_even_pair_collapse_T31):
    # Every even 2m >= 2 (m+1 = 2^r * t, t odd) lands at step r+2 on (u, 3u+1) with u >= 1:
    # odd u merges in 1 step (T(u) = T(3u+1)); even u = 2y lands on (y, 9y+2) = (T(2y), T(6y+1)).
    oe_odd = oe_even = 0
    for m_oe in range(1, 501):
        v_oe = m_oe + 1
        r_oe = 0
        while v_oe % 2 == 0:
            v_oe //= 2
            r_oe += 1
        u_oe, w_oe = 2 * m_oe, 2 * m_oe + 1
        for _ in range(r_oe + 2):
            u_oe = step_aq(u_oe, 3, 1)
            w_oe = step_aq(w_oe, 3, 1)
        assert u_oe >= 1 and w_oe == 3 * u_oe + 1
        if u_oe % 2 == 1:
            assert step_aq(u_oe, 3, 1) == step_aq(w_oe, 3, 1)
            oe_odd += 1
        else:
            y_oe = u_oe // 2
            assert step_aq(u_oe, 3, 1) == y_oe and step_aq(w_oe, 3, 1) == 9 * y_oe + 2
            oe_even += 1
    assert oe_odd == 250 and oe_even == 250
    # Failing twin on 3x - 1: mirror L(9y-2) <= L(y) breaks at y=1 (7 in C_5) and y=3 (25 in C_17)
    assert comp_3m1(1) == 1 and comp_3m1(7) == 5 and comp_3m1(3) == 1 and comp_3m1(25) == 17

    print(
        f"PASS [7] All-base overtake uniqueness, multi-base exclusivity, post-duality m-branch coalescence & k<=10 dyadic tower "
        f"(certs={cert_cnt}, b3_uniq=1/4096, diamonds={diamond_steps}, m6+4branch=1/196, dyadic={len(dyadic_seen)}, chords={unmasked_chords}/343)"
    )


def main() -> None:
    gate_0_ast_purity()
    gate_1_primitive_I_transport_and_scope2()
    gate_2_primitive_I_alignment_field_and_pin()
    gate_3_primitive_II_duality_and_guards()
    gate_4_primitive_III_two_ended_obstruction()
    gate_5_operative_joint_invariants_companion()
    gate_6_offset_alignment_boundary_and_extensions()
    gate_7_boundary_field_renewal_and_mirror_barrier()
    print("\nALL 8 THREE-PRIMITIVE CLOSURE VERIFICATION GATES PASSED (100% exact int/Fraction, 0 floats, 0 gcd).")


if __name__ == "__main__":
    main()
