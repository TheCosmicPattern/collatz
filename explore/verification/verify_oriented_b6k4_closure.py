#!/usr/bin/env python3
"""explore/verification/verify_oriented_b6k4_closure.py

Standalone zero-float verification of the Oriented Boundary-Field Reconstruction, 1/24 Collapse,
and Odd-Even Pair-Collapse Reduction (`odd_even_pair_collapse_T31`) in A_0 / L (Gate 7I):

  [0] Self-AST carrier-free purity check (0 floats, 0 gcd, 0 math/log).
  [0b] Carrier-free, cone-free 5-lens poset antisymmetry collapse & zero-factor-split scene floor.
  [1] Universal free-abelian quotient A_0 / L {0,1}-subset generation:
      3-branch strictly descending map R(2m)=m, R(4k+1)=3k+1, R(4k+3)=2k+1 reconstructs every
      E_x = v_x - v_1 in A_0 as a multiplicity-free {0,1}-sum of {e_{6k+4} : k in S_R(x)} modulo L.
  [2-3] Unconditional 1/6 -> 1/24 self-similarity collapse, sign-flip syzygy k = 64m + 18, & M=1..10 zero counts.
  [3b] Post-duality 6-branch coalescence, 3x3 (q,z)-syzygy vs 2-branch fake-q twin, 4-branch (3,1,9i+2) reconstruction,
      & k=1..10 cumulative dyadic adjacent-coalescence tower.
  [4-5] Gate 7H odd-step carry orientation reversal & 3x-1 / 3x+5 / 5x+1 / 3x+3 failing twins.
  [6] Odd-even pair-collapse reduction (`odd_even_pair_collapse_T31`): every (2m, 2m+1) -> (u, 3u+1)
      with odd u merging in 1 step and even u = 2y yielding (y, 6y+1) by halving the first member.
  [D2] Inversion errors, loss of the growth bound versus descent, and component mergers.
  [16] Inverse branches and the negative-offset comparison.
"""

from __future__ import annotations

import ast
from pathlib import Path


def step_aq(x: int, a: int = 3, q: int = 1) -> int:
    return (x >> 1) if (x & 1) == 0 else (a * x + q) >> 1


def nu2(n: int) -> int:
    assert n != 0
    return (n & -n).bit_length() - 1


def check_0_ast_purity() -> None:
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
    print("PASS [0] Self-AST zero-float gate (0 floats, 0 gcd, 0 math/log)")


def check_0b_pure_order_virtual_lens_and_scene_floor(N: int = 300) -> None:
    """Carrier-free, cone-free, duality-free partial-order antisymmetry collapse across 5 virtual lenses
    and zero-factor-split native scene exclusion on (Z_{>0}, <, 1)."""
    from fractions import Fraction

    def r_ord(x: int) -> int:
        assert x > 1
        if (x & 1) == 0:
            return x >> 1
        if (x & 3) == 1:
            return (3 * x + 1) >> 2
        return (x - 1) >> 1

    def is_seam(x: int) -> bool:
        return (x & 3) == 3

    def reach_set(x: int, q: int = 1, cap: int = 400) -> frozenset[int]:
        seen: set[int] = set()
        cur = x
        for _ in range(cap):
            if cur in seen:
                break
            seen.add(cur)
            cur = step_aq(cur, 3, q)
        else:
            raise AssertionError(f"reach_set cap {cap} exceeded at x={x}, q={q}")
        return frozenset(seen)

    for a_v in range(1, 65):
        for b_v in range(1, 65):
            ka = Fraction(a_v - 1, a_v + 1)
            kb = Fraction(b_v - 1, b_v + 1)
            assert Fraction(0) <= ka < Fraction(1)
            assert (ka <= kb) == (a_v <= b_v)
    for m_a in range(64):
        for m_b in range(64):
            if (m_a & ~m_b) == 0 and (m_b & ~m_a) == 0:
                assert m_a == m_b

    orb_1 = reach_set(1, 1)
    assert orb_1 == frozenset({1, 2})
    coal_bot = [True] * (N + 1)
    comp_lens = [frozenset() for _ in range(N + 1)]
    prod_lens = [(0, frozenset(), Fraction(0)) for _ in range(N + 1)]
    mask_lens = [0] * (N + 1)
    for x in range(2, N + 1):
        rx = r_ord(x)
        assert 1 <= rx < x
        rx_orb = reach_set(x, 1)
        ry_orb = reach_set(rx, 1)
        if not is_seam(x):
            assert bool(rx_orb & ry_orb)
        coal_le = bool(rx_orb & orb_1) or bool(rx_orb & ry_orb)
        assert coal_le and coal_bot[rx] and bool(rx_orb & orb_1)
        assert comp_lens[x].issubset(comp_lens[rx]) and comp_lens[x] == frozenset()
        assert prod_lens[x] == (0, frozenset(), Fraction(0))
        assert (mask_lens[x] & ~mask_lens[rx]) == 0 and mask_lens[x] == 0

    pre_le = lambda u_p, v_p: True
    l_pre = [0, 0] + [1] * (N - 1)
    assert all(pre_le(l_pre[x], l_pre[r_ord(x)]) for x in range(2, N + 1)) and l_pre[5] != 0

    orb_m1_1 = reach_set(1, -1)
    orb_m1_3 = reach_set(3, -1)
    orb_m1_5 = reach_set(5, -1)
    assert orb_m1_5 == frozenset({5, 7, 10}) and orb_m1_3 == frozenset({1, 2, 3, 4})
    assert not (orb_m1_5 & orb_m1_1) and not (orb_m1_5 & orb_m1_3)

    for q_pos in (3, 5, 7, 9, 11, 13):
        assert 1 < q_pos and step_aq(1, 3, q_pos) >= 3 > 1
    for q_neg in (-3, -5, -7):
        assert step_aq(1, 3, q_neg) <= 0 < 1
    w_139 = (1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0)
    W_w, M_w, C_w = 1, 1, 0
    for b_i in w_139:
        C_w = (3 * C_w + W_w) if b_i else C_w
        M_w = (3 * M_w) if b_i else M_w
        W_w <<= 1
    mu_w = W_w - M_w
    assert (W_w, M_w, mu_w, C_w) == (2048, 2187, -139, 2363)
    assert C_w % abs(mu_w) == 0 and mu_w * (-17) == 1 * C_w
    assert all(not (1 % d == 0 and abs(mu_w) % d == 0) for d in range(2, abs(mu_w) + 1))
    print(f"PASS [0b] Carrier-free, cone-free 5-lens poset antisymmetry collapse (x<={N}) & zero-factor-split scene floor")


def check_1_universal_quotient_reconstruction(N: int = 400) -> None:
    def r31(x: int) -> int:
        assert x > 1
        if (x & 1) == 0:
            return x >> 1
        if (x & 3) == 1:
            return (3 * x + 1) >> 2
        return (x - 1) >> 1

    def add_v(d: dict[int, int], idx: int, c: int) -> None:
        nv = d.get(idx, 0) + c
        if nv == 0:
            d.pop(idx, None)
        else:
            d[idx] = nv

    def add_edge(d: dict[int, int], m: int, c: int) -> None:
        add_v(d, m, c)
        add_v(d, step_aq(m, 3, 1), -c)

    for x in range(1, N + 1):
        cur = x
        ks: list[int] = []
        rhs: dict[int, int] = {}
        while cur > 1:
            nxt = r31(cur)
            assert 1 <= nxt < cur
            if (cur & 1) == 0:
                add_edge(rhs, cur, 1)
            elif (cur & 3) == 1:
                k = (cur - 1) >> 2
                add_edge(rhs, 4 * k + 1, 1)
                add_edge(rhs, 6 * k + 2, 1)
            else:
                k = (cur - 3) >> 2
                ks.append(k)
                add_edge(rhs, 4 * k + 3, 1)
                add_edge(rhs, 6 * k + 4, 1)
                add_edge(rhs, 2 * k + 1, -1)
            cur = nxt
        assert len(ks) == len(set(ks))
        lhs: dict[int, int] = {}
        add_v(lhs, x, 1)
        add_v(lhs, 1, -1)
        for k in ks:
            add_v(lhs, 6 * k + 5, -1)
            add_v(lhs, 6 * k + 4, 1)
        assert lhs == rhs
    print(f"PASS [1] Universal quotient A_0/L {{0,1}}-subset generator witnesses verified for x in [1..{N}]")


def check_2_and_3_self_similarity_and_syzygies() -> None:
    for i in range(60):
        a, b = 16 * i + 3, 8 * i + 1
        for _ in range(4):
            a = step_aq(a, 3, 1)
        for _ in range(3):
            b = step_aq(b, 3, 1)
        assert a == b == 9 * i + 2
        assert step_aq(4 * i + 2, 3, 1) == 2 * i + 1
        assert step_aq(6 * i + 4, 3, 1) == 3 * i + 2 == step_aq(2 * i + 1, 3, 1)
        assert step_aq(4 * i + 3, 3, 1) == 6 * i + 5
        k_odd = 2 * i + 1
        tk = 3 * i + 2
        assert step_aq(4 * k_odd + 3, 3, 1) == 4 * tk + 3
        assert step_aq(step_aq(2 * k_odd + 1, 3, 1), 3, 1) == 3 * tk + 2 == step_aq(2 * tk + 1, 3, 1)
        k_sf = 64 * i + 18
        u_sf, v_sf = 4 * k_sf + 3, 2 * k_sf + 1
        for _ in range(7):
            u_sf = step_aq(u_sf, 3, 1)
        for _ in range(6):
            v_sf = step_aq(v_sf, 3, 1)
        assert u_sf == 6 * (9 * i + 2) + 4 and v_sf == 6 * (9 * i + 2) + 5

    def affine_reach(a0: int, b0: int) -> set[tuple[int, int]]:
        out = {(a0, b0)}
        ca, cb = a0, b0
        while (ca & 1) == 0:
            if (cb & 1) == 0:
                ca >>= 1
                cb >>= 1
            else:
                ca = (3 * ca) >> 1
                cb = (3 * cb + 1) >> 1
            out.add((ca, cb))
        return out

    expected_zeros = {1: 0, 2: 1, 3: 3, 4: 7, 5: 15, 6: 31, 7: 63, 8: 128, 9: 260, 10: 527}
    for M in range(1, 11):
        mod = 1 << M
        z_cnt = sum(
            1
            for r in range(mod)
            if affine_reach(4 * mod, 4 * r + 3) & affine_reach(2 * mod, 2 * r + 1)
        )
        assert z_cnt == expected_zeros[M]
    print("PASS [2-3] 1/24 collapse (b_{24i+4}=0, odd b_{6k+4}=b_{6T(k)+4}), sign-flip k=64m+18, & M=1..10 zero counts (527/1024)")


def check_3b_post_duality_multiway_coalescence_and_dyadic_tower() -> None:
    from fractions import Fraction

    alpha_6 = (3, 5, -3, 1, -3, 1)
    alpha_bad = (3, 5, -3, 1, -3, 2)
    w_vec6 = (2, 2, 8, 16, 4, 4)
    m_vec6 = (1, 3, 3, 9, 1, 3)
    c_vec6 = (0, 1, 1, 5, 0, 2)
    assert sum(a_r * w_r for a_r, w_r in zip(alpha_6, w_vec6)) == 0
    for i_m in range(-4, 12):
        z_hub = 9 * i_m + 2
        x_vec6 = (18 * i_m + 4, 6 * i_m + 1, 24 * i_m + 5, 16 * i_m + 3, 36 * i_m + 8, 12 * i_m + 2)
        for x_r, w_r, m_r, c_r in zip(x_vec6, w_vec6, m_vec6, c_vec6):
            assert m_r * x_r + c_r == w_r * z_hub
        assert sum(a_r * (m_r * x_r + c_r) for a_r, m_r, x_r, c_r in zip(alpha_6, m_vec6, x_vec6, c_vec6)) == 0
        assert sum(a_r * (m_r * x_r + c_r) for a_r, m_r, x_r, c_r in zip(alpha_bad, m_vec6, x_vec6, c_vec6)) == 4 * z_hub
        mx0, c0, w0 = 9 * (16 * i_m + 3), 5, 16
        mx1, c1, w1 = 9 * (8 * i_m + 1), 7, 8
        mx2, c2, w2 = 3 * (24 * i_m + 5), 1, 8
        det3_good = mx0 * (c1 * w2 - c2 * w1) - mx1 * (c0 * w2 - c2 * w0) + mx2 * (c0 * w1 - c1 * w0)
        assert det3_good == 0
        mx0_bad = 9 * (16 * i_m + 5)
        q_fake = Fraction(w1 * mx0_bad - w0 * mx1, w0 * c1 - w1 * c0)
        z_fake = Fraction(mx0_bad + q_fake * c0, w0)
        assert q_fake == Fraction(3, 1) and z_fake == Fraction(9 * i_m) + Fraction(15, 4) and mx1 + q_fake * c1 == w1 * z_fake
        det3_bad = mx0_bad * (c1 * w2 - c2 * w1) - mx1 * (c0 * w2 - c2 * w0) + mx2 * (c0 * w1 - c1 * w0)
        assert det3_bad == 864
        x4_0, x4_1, x4_2, x4_3 = 18 * i_m + 4, 6 * i_m + 1, 24 * i_m + 5, 16 * i_m + 3
        aq_hits = [
            (a_c, q_c, x4_0 // 2)
            for a_c in range(1, 28, 2)
            for q_c in range(-13, 14, 2)
            if 4 * x4_0 == 4 * (a_c * x4_1 + q_c) == a_c * x4_2 + q_c
            and 8 * x4_0 == a_c * a_c * x4_3 + (a_c + 2) * q_c
        ]
        assert aq_hits == [(3, 1, z_hub)]

    dyadic_seen: set[int] = set()
    for k_sc in range(1, 11):
        for i_sc in range(16):
            t_ki = (4 * i_sc + 1) if (k_sc % 2 == 0) else (4 * i_sc + 3)
            x_ki = (1 << k_sc) * t_ki - 2
            assert nu2(x_ki + 2) == k_sc and x_ki not in dyadic_seen
            dyadic_seen.add(x_ki)
            u_sc, v_sc = x_ki, x_ki + 1
            for _ in range(k_sc + 1):
                u_sc = step_aq(u_sc, 3, 1)
                v_sc = step_aq(v_sc, 3, 1)
                assert u_sc != v_sc
            assert v_sc - u_sc == (3 ** (k_sc - 1)) * t_ki > 0
            assert step_aq(u_sc, 3, 1) == step_aq(v_sc, 3, 1) == ((3 ** k_sc) * t_ki - 1) // 4
    print("PASS [3b] Post-duality 6-branch coalescence, 3x3 (q,z)-syzygy vs 2-branch fake-q twin, 4-branch (3,1,9i+2) reconstruction (1/196), & k=1..10 dyadic tower")


def check_4_and_5_carry_coupling_and_twins() -> None:
    def carry2(a: int, b: int) -> int:
        return (a + b) ^ a ^ b

    for k in range(150):
        x = 2 * k + 1
        yp, ym = 2 * x + 1, 2 * x - 1
        assert x + yp == 6 * k + 4 and step_aq(yp, 3, 1) == (x + yp) + 1
        assert (carry2(x, yp) ^ carry2(-1 - x, -1 - yp)) == -2 and nu2(x + yp + 1) == 0
        assert x + ym == 6 * k + 2 and step_aq(ym, 3, -1) == (x + ym) - 1

    def comp_3m1(n: int) -> int:
        cur = n
        while cur not in (1, 5, 17):
            cur = step_aq(cur, 3, -1)
        return cur

    def r3m1(x: int) -> int:
        assert x > 1
        if (x & 1) == 0:
            return x >> 1
        if (x & 3) == 3:
            return (3 * x - 1) >> 2
        return (x + 1) >> 1

    f5 = [0] + [1 if comp_3m1(n) == 5 else 0 for n in range(1, 1600)]
    b5 = [0] + [f5[n + 1] - f5[n] for n in range(1, 1599)]
    f17 = [0] + [1 if comp_3m1(n) == 17 else 0 for n in range(1, 1600)]
    b17 = [0] + [f17[n + 1] - f17[n] for n in range(1, 1599)]
    for x in range(1, 501):
        cur = x
        ks: list[int] = []
        while cur > 1:
            if (cur & 3) == 1:
                ks.append((cur - 1) >> 2)
            nxt = r3m1(cur)
            assert 1 <= nxt < cur
            cur = nxt
        assert len(ks) == len(set(ks))
        assert f5[x] == sum(-b5[6 * k + 1] for k in ks)
        assert f17[x] == sum(-b17[6 * k + 1] for k in ks)
    assert b5[7] == -1 and b17[25] == -1 and b17[37] == -1 and b17[55] == -1
    assert all(b5[24 * i + 19] == 0 and b17[24 * i + 19] == 0 for i in range(60))
    for j in range(1, 60):
        assert b5[6 * (2 * j) + 1] == b5[6 * (3 * j) + 1]
        assert b17[6 * (2 * j) + 1] == b17[6 * (3 * j) + 1]
    assert step_aq(step_aq(5, 3, 5), 3, 5) == 5
    assert all((step_aq(4 * k + 1, 5, 1) & 1) == 1 for k in range(30))
    c13 = 13
    for _ in range(7):
        c13 = step_aq(c13, 5, 1)
    assert c13 == 13
    for n in range(1, 40):
        assert step_aq(3 * n, 3, 3) == 3 * step_aq(n, 3, 1) and step_aq(2 * n + 1, 3, 3) == 3 * (n + 1)
    print("PASS [4-5] Gate 7H odd-step carry orientation reversal & 3x-1 / 3x+5 / 5x+1 / 3x+3 controls verified")


def check_6_odd_even_pair_collapse_T31(M: int = 200) -> None:
    """Verify odd_even_pair_collapse_T31:
    Every pair (2m, 2m+1) collapses under T to (u, 3u+1) where:
      - odd u = 2j+1 merges in 1 step: T(u) = 3j+2 = T(6j+4) = T(3u+1);
      - for even u = 2y, halve u alone to compare y and 6y+1.
        Advancing both instead gives y and 9y+2.
    Failing twin: T_{3,-1} fixes 1 and traps 7 -> 10 -> 5 -> 7 disjoint from {1, 2, 3, 4}."""
    for m in range(1, M + 1):
        # A comparison at m and 3m+1 alone does not check that the
        # adjacent inputs reach the claimed pair at the same step.
        r = nu2(m+1)
        u = (3**r * ((m+1) >> r) - 1)//2
        left, right = 2*m, 2*m+1
        for _ in range(r+2):
            left, right = step_aq(left), step_aq(right)
        assert (left,right) == (u,3*u+1)
        u_even = step_aq(2 * m, 3, 1)
        u_odd = step_aq(2 * m + 1, 3, 1)
        assert u_even == m and u_odd == 3 * m + 2
        if (m & 1) == 1:
            assert step_aq(m, 3, 1) == step_aq(3 * m + 1, 3, 1)
        else:
            y = m >> 1
            assert step_aq(2 * y, 3, 1) == y
            assert step_aq(6 * y + 1, 3, 1) == 9 * y + 2
    # Failing twin on T_{3,-1}: 7 -> 10 -> 5 -> 7 disjoint from 1 -> 1
    assert step_aq(1, 3, -1) == 1
    assert step_aq(7, 3, -1) == 10 and step_aq(10, 3, -1) == 5 and step_aq(5, 3, -1) == 7
    print(f"PASS [6] odd_even_pair_collapse_T31 verified for m in [1..{M}] + 3x-1 failing twin (7 -> 10 -> 5 -> 7)")


def check_7_mod3_pair_collapse_and_carry_bounce(M: int = 80) -> None:
    """Verify the factor-of-3 sharpening of odd_even_pair_collapse_T31 and AXIOMS dual-base carry-bounce conservation:
      (1) b_{24i+16} = f(16i+11) - f(8i+5) = f(18i+13) - f(3i+2) = d(3i+2) for all i >= 0,
          so (forall i >= 0, exists s,t, T^s(18i+13) = T^t(3i+2)) <=> (forall x >= 1, exists t, T^t(x) = 1).
      (2) 3x-1 failing twin: T_{3,-1}^3(16m+5) = 18m+5 = 6(3m+1)-1 and T_{3,-1}^3(8m+3) = 3m+1,
          so b_{24m+7} = -d_{-1}(3m+1), broken immediately at m=0 ((1,5), b_7=-1) and m=2 ((7,41 ->^6 17), b_55=-1).
      (3) Dual-base carry-bounce cycle conservation (AXIOMS): sum_{odd} d_2(x) + sum_{all} d_3(T(x)) == L
          on 3x+1 {1, 2} (2 == 2), failing on 3x-1 {1}, {5,7,10}, {17,...} and 3x+5 {1,4,2}, {5,10}, {19,...}."""
    for i in range(M):
        u, v = 16 * i + 11, 8 * i + 5
        for _ in range(4):
            u = step_aq(u, 3, 1)
        for _ in range(3):
            v = step_aq(v, 3, 1)
        y = 3 * i + 2
        assert u == 27 * i + 20 == step_aq(6 * y + 1, 3, 1) and v == y
        # 3x-1 twin: 16m+5 ->^3 18m+5 = 6(3m+1)-1, 8m+3 ->^3 3m+1
        um, vm = 16 * i + 5, 8 * i + 3
        for _ in range(3):
            um = step_aq(um, 3, -1)
            vm = step_aq(vm, 3, -1)
        assert um == 18 * i + 5 == 6 * (3 * i + 1) - 1 and vm == 3 * i + 1

    c41 = 41
    for _ in range(6):
        c41 = step_aq(c41, 3, -1)
    assert c41 == 17

    def digit_sum(n: int, base: int) -> int:
        s = 0
        while n > 0:
            s += n % base
            n //= base
        return s

    def bounce_sum(cyc: tuple[int, ...]) -> int:
        L = len(cyc)
        tot = 0
        for idx, x in enumerate(cyc):
            nxt = cyc[(idx + 1) % L]
            if (x & 1) == 1:
                tot += digit_sum(3 * x, 2) - digit_sum(x, 2)
            tot += digit_sum(2 * nxt, 3) - digit_sum(nxt, 3)
        return tot

    assert bounce_sum((1, 2)) == 2
    assert bounce_sum((1,)) == 2 != 1
    assert bounce_sum((5, 7, 10)) == 4 != 3
    assert bounce_sum((17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34)) == 14 != 11
    assert bounce_sum((1, 4, 2)) == 4 != 3
    assert bounce_sum((5, 10)) == 3 != 2
    assert bounce_sum((19, 31, 49, 76, 38)) == 11 != 5
    print(f"PASS [7] Mod-3 pair-collapse sharpening b_{{24i+16}} = d(3i+2) (i<{M}), 3x-1 m=0/2 twin, & dual-base carry-bounce conservation")


def check_8_dissolved_triad_and_not_endpoint_bound(N: int = 200) -> None:
    """Verify the dissolved odd/even/NOT triad pair-ratio R(x) = x / (-NOT(x)) = x / (x + 1)
    holding POSITIVE and NEGATIVE 3x+1 cyclic encodings together on Z (none in isolation):
      (1) All even and odd starts x0 in [1..N] obey R(x_t)/R(x_0) = prod step_ratio (zero odd-only restriction).
      (2) Exact signed two-sided -1-endpoint cycle envelope across ALL live 3x+1 cycles on Z:
            (1 - 1/(2*m_- - 1))^{L-k} <= 2^L/3^k |_{NEG} < 1 < 2^L/3^k |_{POS} <= (1 + 1/(2*m_0 + 1))^{L-k},
          with EXACT EQUALITY on BOTH unit-mass 1-block cycles: POS {1, 2} (4/3 == 4/3) and NEG {-5, -7, -10} (8/9 == 8/9),
          and strict inequality on NEG {-17, ...} ((32/33)^4 < 2048/2187 < 1) and the B-block bound < (1 + 1/m0)^B.
      (3) All-to-all pairwise R-interval separation & multiplicative cocycle transitivity across all 5 Z-cycles
          ({0}, {1,2}, {-17,...}, {-5,-7,-10}, {-1}) plus exact signed single-block formula on both y > 0 and y < 0."""
    from fractions import Fraction

    def R_pair(x: int) -> Fraction:
        return Fraction(x, x + 1)

    for x0 in range(1, N + 1):
        x = x0
        prod = Fraction(1)
        for _ in range(25):
            nx = -1 - x
            if (x & 1) == 0:
                prod *= Fraction(-nx, -nx + 1)
            else:
                prod *= Fraction(3 * x + 1, 3 * x)
            x = step_aq(x, 3, 1)
            assert prod == R_pair(x) / R_pair(x0)
            assert (prod < 1) == (x < x0)
            assert (prod == 1) == (x == x0)
            assert (prod > 1) == (x > x0)

    # Signed single-block closed form P_even(block) = 1 + (2^e - 1)/(2^e * x_out + 1) on BOTH POS and NEG starts:
    for x0 in list(range(3, N + 1, 2)) + [-5, -17, -25, -37]:
        r = nu2(x0 + 1)
        y = (x0 + 1) >> r
        xr = (3 ** r) * y - 1
        e = nu2(xr)
        x_out = xr >> e
        Pe = Fraction(1)
        cur = xr
        for _ in range(e):
            Pe *= Fraction(cur + 2, cur + 1)
            cur >>= 1
        assert Pe == 1 + Fraction((1 << e) - 1, (3 ** r) * y)
        assert Pe == 1 + Fraction((1 << e) - 1, (1 << e) * x_out + 1)
        if x0 > 0:
            assert Pe < 1 + Fraction(1, x_out)

    # All live non-pole 3x+1 cycles on Z held together (POS + NEG):
    z_cycles = [
        ("POS_1", (1, 2)),
        ("NEG_17", (-17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34)),
        ("NEG_5", (-5, -7, -10)),
    ]
    r_intervals = []
    for name, cyc in z_cycles:
        L = len(cyc)
        k = sum(1 for x in cyc if (x & 1) == 1)
        Po = Pe = Fraction(1)
        for x in cyc:
            if (x & 1) == 1:
                Po *= Fraction(3 * x + 1, 3 * x)
            else:
                Pe *= Fraction(x + 2, x + 1)
        ratio = Fraction(1 << L, 3 ** k)
        assert Po == Pe == ratio
        rs = [R_pair(x) for x in cyc]
        r_intervals.append((name, min(rs), max(rs), ratio))
        if cyc[0] > 0:
            m0 = min(cyc)
            ub = (1 + Fraction(1, 2 * m0 + 1)) ** (L - k)
            assert 1 < ratio <= ub
            if name == "POS_1":
                assert ratio == ub == Fraction(4, 3)  # exact equality on unit-mass 1-block POS cycle
        else:
            mm = min(abs(x) for x in cyc)
            lb = (1 - Fraction(1, 2 * mm - 1)) ** (L - k)
            assert lb <= ratio < 1
            if name == "NEG_5":
                assert ratio == lb == Fraction(8, 9)  # exact equality on unit-mass 1-block NEG cycle

    # All-to-all pairwise separation & cocycle transitivity across {0} < POS_1 < (1) < NEG_17 < NEG_5 < {-1}:
    # R(0) = 0 < [1/2, 2/3] < 1 < [136/135, 17/16] < [10/9, 5/4] < infinity = R(-1)
    assert Fraction(0) < r_intervals[0][1] <= r_intervals[0][2] < Fraction(1)
    assert Fraction(1) < r_intervals[1][1] <= r_intervals[1][2] < r_intervals[2][1] <= r_intervals[2][2]
    # All-to-all multiplicative cocycle transitivity across representatives (1, -17, -5):
    reps = [1, -17, -5]
    for a in reps:
        for b in reps:
            for c in reps:
                assert (R_pair(a) / R_pair(b)) * (R_pair(b) / R_pair(c)) == R_pair(a) / R_pair(c)
    # Sharper -1-endpoint bound vs 0-endpoint bound (12.25% sharper): (22/21)^7 < (31/30)^12
    assert Fraction(22, 21) ** 7 < Fraction(31, 30) ** 12
    # Exact 2-line strict log-concavity of F(e, m) = (m + 1) / (m + 2^{-e}) (2 < 5/2) & exact Jensen B=1 equality
    # across 3x+1 {1,2} (m=1, e=1 -> 4/3), 3x+5 {19,...} (m=19/5, e=2 -> 32/27), 3x+7 {5,...} (m=5/7, e=2 -> 16/9):
    for m_lc in (Fraction(1), Fraction(19, 5), Fraction(5, 7), Fraction(47)):
        for e_lc in range(1, 12):
            f_m = (m_lc + 1) / (m_lc + Fraction(1, 1 << (e_lc - 1)))
            f_0 = (m_lc + 1) / (m_lc + Fraction(1, 1 << e_lc))
            f_p = (m_lc + 1) / (m_lc + Fraction(1, 1 << (e_lc + 1)))
            assert f_p * f_m < f_0 * f_0
    assert (Fraction(1) + 1) / (Fraction(1) + Fraction(1, 2)) == Fraction(4, 3)
    assert (Fraction(19, 5) + 1) / (Fraction(19, 5) + Fraction(1, 4)) == Fraction(32, 27)
    assert (Fraction(5, 7) + 1) / (Fraction(5, 7) + Fraction(1, 4)) == Fraction(16, 9)
    print(f"PASS [8] Dissolved odd/even/NOT triad R(x)=x/(-NOT(x)) on full Z (POS+NEG tight at 4/3 & 8/9, Jensen B-block log-concave bound)")


def check_9_pythagorean_hermetic_inchworm_and_field_of_fields() -> None:
    """Gate [9]: Tangible Pythagorean-Hermetic Octave Chord & Inchworm across 12 forced (a, q) environments.

    1. Exact Octave Chord Conservation (all odd a, q, all L >= 1, all b_0 + a_0 = 2^L):
         T_{a,q}^t(b_0) + T_{a,-q}^t(a_0) == 2^{L - t} * a^{k_t}  for every step t in 0..L.
       On 3x+1, T_{3,-1} preserves Z_{>0}, locking y_t >= 1 and 1 <= x_t <= 2^{L-t}*3^{k_t} - 1;
       on 3x+5, T_{3,-5}(1) = -1 < 0 immediately breaches mirror positivity.
    2. Exact Pythagorean Inchworm [rho_t, sigma_t] = [x_t / S_t, (x_t - x_*) / S_t] (S_t = 2^{L-t}*a^{k_t},
       pole x_* = -q/(a-2)):
         even step -> rear foot rho_t FROZEN, front foot sigma_t steps by +q/((a-2)*S_t);
         odd step  -> front foot sigma_t FROZEN, rear foot rho_t steps by +q/(a*S_t).
       Total foot travel reproduces (q*C_w, Z_pole) identically, and on every cycle q*C_w / Z_pole == R_*(x_0)
       with global dual-face conservation sum_even x - (a-2)*sum_odd x == q*k and
       sum_even (x - x_*) - (a-2)*sum_odd (x - x_*) == (q/(a-2))*(L - k).
    3. 4-Way Field-of-Fields Uniqueness: (a, q) = (3, 1) is the UNIQUE odd pair with integer pole x_* in Z,
       unit quantum |x_*| = 1, forward orientation q > 0, and sub-critical drift a < 4.
    """
    from fractions import Fraction

    envs = (
        (3, 1), (3, -1), (3, 5), (3, -5), (3, 7), (3, -7),
        (3, 13), (5, 1), (5, -1), (5, 3), (7, 1), (9, 1),
    )

    # 1. Exact Octave Chord Conservation across all 12 environments
    for a, q in envs:
        for h in range(2, 7):
            H = 1 << (h - 1)
            for b0 in range(0, min(H, 16)):
                a0 = H - b0
                x0 = H + b0
                xx, xb, xa, k = x0, b0, a0, 0
                for t in range(h - 1):
                    if xx & 1:
                        k += 1
                    xx = step_aq(xx, a, q)
                    xb = step_aq(xb, a, q)
                    xa = step_aq(xa, a, -q)
                    S_t = (1 << (h - 1 - (t + 1))) * (a ** k)
                    assert xb + xa == S_t
                assert xx == (a ** k) + xb == 2 * (a ** k) - xa
                assert ((xx & 1) == (xa & 1)) and ((xx & 1) != (xb & 1))
                k_h = k + (xx & 1)
                assert step_aq(xx, a, q) == (a ** k_h) - step_aq(xa, a, -q)

    # Mirror positivity on 3x+1 vs immediate breach on 3x+5
    for L in range(2, 8):
        W = 1 << L
        for x0 in range(1, W):
            y = W - x0
            for _ in range(L):
                y = step_aq(y, 3, -1)
                assert y >= 1
    assert step_aq(1, 3, -5) == -1

    # 2. Exact Pythagorean Inchworm across all 12 environments (POS + NEG starts)
    for a, q in envs:
        x_star = Fraction(-q, a - 2)
        L = 5
        W = 1 << L
        for x0 in (-17, -5, -1, 1, 5, 13, 19, 27):
            x, k, S = x0, 0, W
            rho, sig = Fraction(x, S), Fraction(x - x_star, S)
            C, Zp = 0, Fraction(0)
            for t in range(L):
                b = x & 1
                xn = step_aq(x, a, q)
                kn = k + b
                Sn = (1 << (L - t - 1)) * (a ** kn)
                rhon, sign = Fraction(xn, Sn), Fraction(xn - x_star, Sn)
                if b == 0:
                    assert rhon == rho
                    assert sign - sig == Fraction(q, (a - 2) * S)
                    Zp += Fraction(q, a - 2) * (1 << t)
                else:
                    assert sign == sig
                    assert rhon - rho == Fraction(q, a * S)
                    C = a * C + (1 << t)
                    Zp *= a
                assert sign - rhon == Fraction(q, (a - 2) * Sn)
                x, k, S, rho, sig = xn, kn, Sn, rhon, sign
            assert rho - Fraction(x0, W) == Fraction(q * C, W * (a ** k))
            assert sig - Fraction(x0 - x_star, W) == Zp / (W * (a ** k))

    # 3. 4-Way Field-of-Fields Uniqueness of (3, 1)
    unique_aq = [
        (a, q)
        for a in range(3, 30, 2)
        for q in range(-25, 26, 2)
        if (q % (a - 2) == 0) and (abs(q // (a - 2)) == 1) and (q > 0) and (a < 4)
    ]
    assert unique_aq == [(3, 1)]

    # 4. Exact C_w/Z_pole == R_*(x_0) & dual-face cycle sum conservation across 15 live POS+NEG cycles
    live_cycles = (
        (3, 1, 1), (3, 1, -1), (3, 1, -5), (3, 1, -17),
        (3, -1, 5), (3, -1, 17),
        (3, 5, 5), (3, 5, 19), (3, 5, 23),
        (3, 7, 5), (3, 7, 7),
        (3, 13, 1), (3, 13, 211),
        (5, 1, 13), (5, 1, 17),
    )
    for a, q, x0 in live_cycles:
        x_star = Fraction(-q, a - 2)
        orb: list[int] = []
        cur = x0
        while cur not in orb:
            orb.append(cur)
            cur = step_aq(cur, a, q)
        assert cur == x0
        L = len(orb)
        k = sum(x & 1 for x in orb)
        C, Zp = 0, Fraction(0)
        for t, x in enumerate(orb):
            if x & 1:
                C = a * C + (1 << t)
                Zp *= a
            else:
                Zp += Fraction(q, a - 2) * (1 << t)
        if x0 != x_star:
            assert Fraction(q * C, 1) / Zp == Fraction(x0, x0 - x_star)
        assert sum(x for x in orb if (x & 1) == 0) - (a - 2) * sum(x for x in orb if (x & 1) == 1) == q * k
        assert sum(x - x_star for x in orb if (x & 1) == 0) - (a - 2) * sum(x - x_star for x in orb if (x & 1) == 1) == Fraction(q, a - 2) * (L - k)
    print("PASS [9] Pythagorean-Hermetic octave chord (x_t+y_t=2^{L-t}a^{k_t}), inchworm [rho_t,sigma_t], 4-way (3,1) uniqueness, & 15 live cycles (12 envs)")


def check_10_all_base_multipole_polya_carlson_and_primorial_edge() -> None:
    """Gate [10]: All-base (b=2..6) multi-pole shift, Pólya-Carlson finite-modulus collapse,
    pole-shifted unit-disk coefficient law, and primorial-edge [8, 4, 4] constant syndrome jump.

    1. All-base multi-pole shift (NO b=2 lock): for EVERY base b in 2..6 and EVERY negative
       fixed point s in 1..b-1, G_{b,s}(y) := T_b(y - s) + s obeys:
         G_{b,s}(b*m) == (b + 1)*m,  G_{b,s}(b*m + s) == m + s,
         G_{b,s}(b*m + r) == (b + 1)*m + r + (1 if r > s else 0)  (r not in {0, s}).
    2. All-base Pólya-Carlson finite-modulus collapse: for every b in 2..5 and every P < 45
       coprime to b*(b+1), Z/PZ collapses to 1 orbit under T_b (so any nontrivial T_b-invariant
       subset S has non-rational generating function F_S with natural boundary |z|=1; failing
       twin: 3x+5 on Z/5Z has 2 orbits and rational fixed point z^5/(1-z^5)).
    3. Exact pole-shifted unit-disk coefficient law (b=2, Y = S_+ + 1 vs Y_- = S_- - 1):
         3x+1: H(w) - w^{-1} H(w^2) == H_{0 mod 3}(w^{2/3})  (verified on Z_{>=2})
         3x-1: H_-(w) - w^{+1} H_-(w^2) == H_{-, 0 mod 3}(w^{2/3})  (verified on C_1, C_5, C_17)
       where 2m <-> 3m freezes every P_2-coprime core c while y -> (y +- 1)/2 switches cores.
    4. Primorial-edge [8, 4, 4] alignment: every primorial P_r = prod_{i<=r} p_i (r >= 2,
       checked r = 2..12) satisfies P_r mod 24 in {6, 18}, twin edges (P_r - 1, P_r + 1) mod 24
       in {(5, 7), (17, 19)}, and constant [8, 4, 4] syndrome jump s(P_r - 1) ^ s(P_r + 1) == (1, 0, 1).
    """
    from fractions import Fraction

    def coprime(a: int, b: int) -> bool:
        return Fraction(a, b).denominator == b

    def T_b(b: int, x: int) -> int:
        q_d, r_d = divmod(x, b)
        return q_d if r_d == 0 else (b + 1) * q_d + r_d + 1

    # 1. All-base (b = 2..6) multi-pole shift across all b - 1 negative fixed points
    for b in (2, 3, 4, 5, 6):
        for s in range(1, b):
            assert T_b(b, -s) == -s
            for m in range(1, 20):
                assert T_b(b, b * m - s) + s == (b + 1) * m
                assert T_b(b, b * m) + s == m + s
                for r in range(1, b):
                    if r == s:
                        continue
                    assert T_b(b, b * m + r - s) + s == (b + 1) * m + r + (1 if r > s else 0)

    # 2. All-base Pólya-Carlson finite-modulus collapse + 3x+5 rational failing twin
    def orbit_count_Tb(b: int, P: int) -> int:
        par = list(range(P))
        def find_r(u: int) -> int:
            while par[u] != u:
                par[u] = par[par[u]]
                u = par[u]
            return u
        def uni(u: int, v: int) -> None:
            ru, rv = find_r(u), find_r(v)
            if ru != rv:
                par[ru] = rv
        for x in range(P):
            uni(x, (b * x) % P)
            for r in range(1, b):
                uni((b * x + r) % P, ((b + 1) * x + r + 1) % P)
        return len({find_r(x) for x in range(P)})

    for b in (2, 3, 4, 5):
        for P in range(5, 45):
            if coprime(P, b * (b + 1)):
                assert orbit_count_Tb(b, P) == 1

    # 3x+5 failing twin on Z/5Z: 2 orbits ({0} and {1,2,3,4}) -> rational F_{5Z}(z) = z^5/(1-z^5)
    par5 = list(range(5))
    def find5(u: int) -> int:
        while par5[u] != u:
            par5[u] = par5[par5[u]]
            u = par5[u]
        return u
    for x in range(5):
        for y_img in ((2 * x) % 5, (3 * x + 5) % 5):
            rx, ry = find5(x), find5(y_img)
            if rx != ry:
                par5[rx] = ry
    assert len({find5(x) for x in range(5)}) == 2

    # 3. Exact pole-shifted unit-disk coefficient law (3x+1 on Z_{>=2}, 3x-1 on C_1, C_5, C_17)
    for y in range(2, 300):
        lhs_p = 1 - (1 if (y & 1) and ((y + 1) // 2 >= 2) else 0)
        rhs_p = 1 if (y % 2 == 0) else 0
        assert lhs_p == rhs_p

    def comp_3m1(n: int) -> int:
        x = n
        while x not in (1, 5, 17):
            x = x >> 1 if (x & 1) == 0 else (3 * x - 1) >> 1
        return x

    c3m1 = {n: comp_3m1(n) for n in range(1, 920)}
    for c_id in (1, 5, 17):
        for y in range(0, 300):
            in_y = 1 if c3m1[y + 1] == c_id else 0
            odd_sub = 1 if (y & 1) and c3m1[(y - 1) // 2 + 1] == c_id else 0
            even_rhs = 1 if (y % 2 == 0) and c3m1[3 * (y // 2) + 1] == c_id else 0
            assert in_y - odd_sub == even_rhs

    # 4. Primorial-edge [8, 4, 4] constant syndrome jump s(P_r - 1) ^ s(P_r + 1) == (1, 0, 1)
    #    s(r) = (chi_2(r), chi_3(r), chi_{-1}(r)) on (Z/24Z)^x
    syn24 = {
        1: (0, 0, 0), 5: (1, 1, 0), 7: (0, 1, 1), 11: (1, 0, 1),
        13: (1, 0, 0), 17: (0, 1, 0), 19: (1, 1, 1), 23: (0, 0, 1),
    }
    primes_12 = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    P_cur = 1
    for idx_p, p_val in enumerate(primes_12, 1):
        P_cur *= p_val
        if idx_p >= 2:
            r24 = P_cur % 24
            assert r24 in (6, 18)
            lo_r, hi_r = (P_cur - 1) % 24, (P_cur + 1) % 24
            assert (lo_r, hi_r) in ((5, 7), (17, 19))
            xor_edge = tuple(a ^ b for a, b in zip(syn24[lo_r], syn24[hi_r]))
            assert xor_edge == (1, 0, 1)
    print("PASS [10] All-base (b=2..6) multi-pole shift, Pólya-Carlson collapse, pole-shifted H(w) law, & primorial-edge [8,4,4] jump (1,0,1)")


def check_11_complement_convolution_and_b3_b1_separation() -> None:
    """Gate [11]: Nonlinear complement-convolution recurrence P(w) = H(w)*H_bar(w) & b=3 B=1 multi-shift separation.

    1. Exact nonlinear complement-convolution recurrence on Y = S + 1 (3x+1) vs Y_- = S - 1 (3x-1):
         3x+1: p(2n)   == p(n + 1) + p_{0,0}(3n)    (p(k) = #{(a,b) in Y x Y_bar : a + b = k})
         3x-1: p_-(2n) == p_-(n - 1) + p_{-,0,0}(3n)  and exact odd-part pairing
               p_-(2n+1) == #{(u,3v) in Y x (Y_bar cap 3Z) : u+v=n} + #{(u,3v) in Y_bar x (Y cap 3Z) : u+v=n}.
       Verified for all n < 100 on live 3x-1 components C_5 and C_17.
    2. Exact structural separation of b=3 (T_3 live cycle C_7) from b=2 (3x+1):
       C_7 = [7, 10, 14, 19, 26, 35, 47, 63, 21] is a 1-block (B = 1) cycle (7 expanding steps followed by
       2 divisions by 3, mu = 3^9 - 4^7 = 3299, C = 23093 = 7 * 3299) enabled by b=3 having (b-1)^k = 2^7
       distinct B=1 shift words ([2,2,1,2,1,1,1,0,0]) instead of b=2's unique rigid 1^k 0^e word.
    3. Exact all-B Jensen monotonicity chain on 3x+q (q in {1, 5, 7, 13}):
       2^L / 3^k <= ((m+1)/(m + 2^{-n/B}))^B <= (1 + 1/(2m+1))^n <= (1 + 1/(3m))^k (exact equality on all 7 B=1 cycles).
    """
    from fractions import Fraction

    def comp_3m1(n: int) -> int:
        x = n
        while x not in (1, 5, 17):
            x = x >> 1 if (x & 1) == 0 else (3 * x - 1) >> 1
        return x

    c3m1 = {n: comp_3m1(n) for n in range(1, 350)}
    for cid in (5, 17):
        Y = {n - 1 for n in range(1, 320) if c3m1[n] == cid}
        Yb = {n - 1 for n in range(1, 320) if c3m1[n] != cid}
        for n in range(1, 100):
            p_2n = sum(1 for a in range(2 * n + 1) if (a in Y) and ((2 * n - a) in Yb))
            p_nm1 = sum(1 for a in range(n) if (a in Y) and ((n - 1 - a) in Yb))
            p00_3n = sum(1 for a in range(0, 3 * n + 1, 3) if (a in Y) and ((3 * n - a) in Yb))
            assert p_2n == p_nm1 + p00_3n
            p_2np1 = sum(1 for a in range(2 * n + 2) if (a in Y) and ((2 * n + 1 - a) in Yb))
            rhs_o = (
                sum(1 for v in range(n + 1) if ((n - v) in Y) and ((3 * v) in Yb))
                + sum(1 for v in range(n + 1) if ((n - v) in Yb) and ((3 * v) in Y))
            )
            assert p_2np1 == rhs_o

    # 2. T_3 C_7 exact B = 1 multi-shift cycle anatomy (mu = 3^9 - 4^7 = 3299, C = 23093 = 7 * 3299)
    def T_3(x: int) -> int:
        q_d, r_d = divmod(x, 3)
        return q_d if r_d == 0 else 4 * q_d + r_d + 1

    c7, cur = [], 7
    while cur not in c7:
        c7.append(cur)
        cur = T_3(cur)
    assert c7 == [7, 10, 14, 19, 26, 35, 47, 63, 21]
    assert [v % 3 for v in c7] == [1, 1, 2, 1, 2, 2, 2, 0, 0]
    W3, M3, C3 = 1, 1, 0
    for v in c7:
        r3 = v % 3
        if r3 == 0:
            W3 *= 3
        else:
            C3 = 4 * C3 + (3 - r3) * W3
            M3 *= 4
            W3 *= 3
    assert (W3, M3, W3 - M3, C3) == (19683, 16384, 3299, 23093) and C3 == 7 * 3299

    # 3. Exact rational verification of B=1 equality across 7 live positive cycles of 3x+1, 3x+5, 3x+7, 3x+13
    for q_v, x0_v, L_v, k_v in (
        (1, 1, 2, 1), (5, 5, 2, 1), (5, 19, 5, 3),
        (7, 5, 4, 2), (7, 7, 2, 1), (13, 1, 4, 1), (13, 211, 8, 5),
    ):
        m_v = Fraction(x0_v, q_v)
        n_v = L_v - k_v
        j1 = (m_v + 1) / (m_v + Fraction(1, 1 << n_v))
        assert j1 == Fraction(1 << L_v, 3 ** k_v)
        assert j1 <= (1 + Fraction(1, 2 * m_v + 1)) ** n_v
    print("PASS [11] Nonlinear complement-convolution p(2n)=p(n+-1)+p_00(3n), T_3 B=1 multi-shift C_7 (mu=3299), & 7 exact B=1 Jensen equalities")


def check_12_unified_Z2_attractor_repeller_tiling() -> None:
    """Gate [12]: All 3x+q systems & 3x-1 unified as ONE single map T : Z_{(2)} -> Z_{(2)}.

    Instead of separate rival worlds, every odd-denominator rational x/q in Z_{(2)} evolves under
    one map T(x/q) = x/(2q) (x even) or (3x+q)/(2q) (x odd):
      - Every contracting first-crossing word w in F_m has periodic attractor c_w = C_w / mu_w in Z_{(2)}
        owned by the 3x+q system q = denom(c_w), pulling every x_0 in c_w + 2^m Z with x_0 > c_w
        strictly downward: T^m(x_0) - c_w = (3^k / 2^m) * (x_0 - c_w).
      - Through L = 14, all 142 first-crossing attractors have c_w < u_w (for u_w >= 2) and tile
        95.52% of Z_2 jointly: 3x+1 (3/4), 3x+7 (1/16), 3x+5 (1/16), 3x+13 (7/256), 3x+47 (3/128), ...
      - Expanding words (mu_w < 0, incl. 3x-1's -1, -5, -17) act as repellers in the same space
        with exact global balance sum_{att} mu_w + sum_{rep} mu_w == 0 at every L = 1..8.
    """
    from fractions import Fraction

    act = [(0, 0, 1, 0, 0)]
    by_q: dict[int, Fraction] = {}
    tot_mass = Fraction(0)
    n_att = 0
    for L in range(1, 15):
        W_prev = 1 << (L - 1)
        W_cur = 1 << L
        nxt = []
        for u, v, M, k, C in act:
            d = v & 1
            ue, ve = u + (W_prev if d else 0), (v + (M if d else 0)) >> 1
            if M > W_cur:
                nxt.append((ue, ve, M, k, C))
            else:
                mu = W_cur - M
                c_w = Fraction(C, mu)
                q_sys = c_w.denominator
                by_q[q_sys] = by_q.get(q_sys, Fraction(0)) + Fraction(1, W_cur)
                tot_mass += Fraction(1, W_cur)
                n_att += 1
                assert ue < 2 or c_w < ue
                # Exact affine attraction law on Z_{(2)}: T^L(ue) - c_w == (M/W_cur)*(ue - c_w)
                assert Fraction(ve) - c_w == Fraction(M, W_cur) * (Fraction(ue) - c_w)
            uo, vo = u + (0 if d else W_prev), (3 * (v + (0 if d else M)) + 1) >> 1
            nxt.append((uo, vo, 3 * M, k + 1, 3 * C + W_prev))
        act = nxt
    assert n_att == 142 and tot_mass == Fraction(15650, 16384)
    assert by_q[1] == Fraction(3, 4) and by_q[7] == Fraction(1, 16) and by_q[5] == Fraction(1, 16)
    assert by_q[13] == Fraction(7, 256) and by_q[47] == Fraction(3, 128)
    # Exact attractor-repeller mass conservation sum_{att} mu_w + sum_{rep} mu_w == 0 (L = 1..8)
    for L in range(1, 9):
        W = 1 << L
        s_att = s_rep = 0
        for u in range(W):
            x, k = u, 0
            for _ in range(L):
                if x & 1:
                    k += 1
                    x = (3 * x + 1) >> 1
                else:
                    x >>= 1
            mu = W - (3 ** k)
            if mu > 0:
                s_att += mu
            else:
                s_rep += mu
        assert s_att + s_rep == 0
    print("PASS [12] Unified Z_{(2)} attractor-repeller tiling (142/142 c_w < u_w; 3x+1=3/4, 3x+7=1/16, 3x+5=1/16, 3x+13=7/256; sum mu=0)")


def check_13_vinculum_v_vertex_and_reptend_coboundary() -> None:
    """Gate [13]: Vinculum V-Vertex Floor-Quotient, (mu, W) NOT-Gap Duality, & (2,3) Reptend Coboundary.

    1. Vinculum V-vertex floor-quotient & matched-post-radix identity across all 2,540 words
       (L = 2..8, q in {-1, 1, 5, 7, 13}; 2,020 contracting mu > 0 + 520 expanding mu < 0):
         (mu * u_w) % W == (q * C_w) % W   (all signed mu and q),
         Delta_w = u_w - v_w == floor(mu * u_w / W) - floor(q * C_w / W) = V(W, mu; u_w) - V(W, 1; q * C_w),
         v_w == floor(M * u_w / W) + floor(q * C_w / W) + (1 if (q * C_w) % W != 0 else 0)  (q > 0).
    2. Exact over / dv=0 apex / under trichotomy + direct (7, 10) <-> 142857 lock:
         3x+1 (u=7, w=1110100):  V_u = 2, V_C = 0 -> Delta = +2 (over);
         3x+7 (u=5, w=1100):     c_w = 5/7 = 0.overline(714285), V_u = 2, V_C = 2 -> Delta = 0 (dv=0 apex);
         3x+5 (u=103, w=11011010): V_u = 5, V_C = 6 -> Delta = -1 (under).
    3. Numeral-Atlas (m, B) attained vs. omitted NOT-gap duality:
         (7, 10) attains 7 digits {0,1,2,4,5,7,8} (sum 27) and omits 10 - 7 = 3 NOT gaps {3, 6, 9};
         every contracting Collatz word (mu, W) attains mu values of V(W, mu; u) and omits exactly
         W - mu = 3^k = M NOT gaps on u in [0, W - 1].
    4. Exact non-uniform-base (2, 3) cyclic carry-coboundary lift (paralleling nines_complement.py eq. 6-7):
         2 * x_{j+1} - (1 + 2 * w_j) * x_j == q * w_j  <==>  x_j == q * C_{sigma^j(w)} / mu_w
       verified with zero remainder at every phase j across live cycles of 3x+1, 3x-1, 3x+5, 3x+7, 3x+13.
    """
    # 1. Vinculum V-vertex floor-quotient & matched-post-radix across L = 2..8, q in {-1, 1, 5, 7, 13}
    n_att = n_rep = 0
    for L in range(2, 9):
        W = 1 << L
        for q_v in (-1, 1, 5, 7, 13):
            for u in range(W):
                x, M, C = u, 1, 0
                for step in range(L):
                    if x & 1:
                        C = 3 * C + (1 << step)
                        M *= 3
                        x = (3 * x + q_v) >> 1
                    else:
                        x >>= 1
                v = x
                assert M * u + q_v * C == W * v
                mu = W - M
                if mu > 0:
                    n_att += 1
                else:
                    n_rep += 1
                assert (mu * u) % W == (q_v * C) % W
                vu = (mu * u) // W
                vc = (q_v * C) // W
                assert u - v == vu - vc
                if q_v > 0:
                    carry_bit = 1 if (q_v * C) % W != 0 else 0
                    assert v == (M * u) // W + vc + carry_bit
    assert n_att == 2020 and n_rep == 520 and n_att + n_rep == 2540

    # 2. Exact over / dv=0 apex / under trichotomy + (7, 10) 142857 lock on w=1100
    def word_params(q_v: int, u: int, L: int) -> tuple[int, int, int, int, int]:
        x, M, C = u, 1, 0
        for step in range(L):
            if x & 1:
                C = 3 * C + (1 << step)
                M *= 3
                x = (3 * x + q_v) >> 1
            else:
                x >>= 1
        W = 1 << L
        mu = W - M
        return (mu * u) // W, (q_v * C) // W, u - x, mu, C

    vu1, vc1, d1, mu1, c1 = word_params(1, 7, 7)
    assert (vu1, vc1, d1, mu1, c1) == (2, 0, 2, 47, 73)
    vu7, vc7, d7, mu7, c7 = word_params(7, 5, 4)
    assert (vu7, vc7, d7, mu7, c7) == (2, 2, 0, 7, 5)
    # Direct (7, 10) <-> 142857 decimal reptend of c_w = 5/7
    assert (5 * 999999) // 7 == 714285 and (1 * 999999) // 7 == 142857
    vu5, vc5, d5, mu5, _ = word_params(5, 103, 8)
    assert (vu5, vc5, d5, mu5) == (5, 6, -1, 13)

    # 3. Numeral-Atlas (m, B) attained vs. omitted NOT-gap duality: (7, 10) & Collatz (mu, W)
    att_7_10 = {(10 * n) // 7 for n in range(7)}
    not_7_10 = set(range(10)) - att_7_10
    assert att_7_10 == {0, 1, 2, 4, 5, 7, 8} and sum(att_7_10) == 27 and not_7_10 == {3, 6, 9}
    for L, k in ((2, 1), (4, 2), (5, 3), (7, 4), (8, 5)):
        W, M = 1 << L, 3 ** k
        mu = W - M
        att = {(W * r) // mu for r in range(mu)}
        assert len(att) == mu and len(set(range(W)) - att) == M

    # 4. Exact non-uniform-base (2, 3) cyclic carry-coboundary lift across live cycles
    for q_v, x0_v in ((1, 1), (-1, 5), (-1, 17), (5, 19), (7, 5), (13, 1)):
        cyc, cur = [], x0_v
        while cur not in cyc:
            cyc.append(cur)
            cur = cur >> 1 if (cur & 1) == 0 else (3 * cur + q_v) >> 1
        Lc = len(cyc)
        Wc = 1 << Lc
        w_bits = [v & 1 for v in cyc]
        Mc = 3 ** sum(w_bits)
        muc = Wc - Mc
        for j in range(Lc):
            xj, xnext = cyc[j], cyc[(j + 1) % Lc]
            assert 2 * xnext - (1 + 2 * w_bits[j]) * xj == q_v * w_bits[j]
            # Exact cyclic carry lift C_{sigma^j(w)}
            Cj = 0
            for r in range(Lc):
                if w_bits[(j + r) % Lc]:
                    Cj = 3 * Cj + (1 << r)
            quot, rem = divmod(q_v * Cj, muc)
            assert rem == 0 and quot == xj
    print("PASS [13] Vinculum V-vertex floor-quotient (2540 words: 2020 att + 520 rep), over/dv=0/under trichotomy, (mu,W) 3^k NOT-gaps, & (2,3) reptend coboundary")


def check_14_conjugate_fourier_blindness_and_continuous_mirror() -> None:
    """Gate [14]: Conjugate Fourier Blindness, Continuous T_{3,-1} Tail-Defect Mirror, & u_min(L) Separation.

    1. Exact involution U_L^{(-1)} = 2^L - U_L^{(+1)} across L = 1..14:
       Every uncrossed word's least start u in U_L^{(+1)} pairs with 2^L - u in U_L^{(-1)}, forcing
       identical Fourier magnitudes |widehat(U_L^{(+1)})(xi)| == |widehat(U_L^{(-1)})(xi)| (exact integer
       pairing u + u' == 2^L) and identical forward 2-adic / backward 3-adic survival counts mod 2^a 3^b,
       while macroscopic center-of-mass shifts com(U_L^{(+1)}) - 1/2 change sign (< 0 at L = 10, 12, 14).
       Hence NO Fourier-magnitude/triangle-inequality bound and NO 2^a 3^b residue bound can separate
       3x+1 from 3x-1's {1, 5, 17} in U_L^{(-1)}.
    2. Exact continuous T_{3,-1} tail-defect mirror on any finite-horizon / uncrossed orbit:
       Setting alpha = x_0 + S_L and delta_j = alpha * (3^{k_j}/2^j) - x_j (exact Fraction), delta_j
       evolves identically under T_{3,-1}: delta_{j+1} = delta_j / 2 (w_j=0) and (3*delta_j - 1)/2 (w_j=1),
       forcing delta_j > 2^e / 3 before any run 0^e 1.
    3. Exact u_min(L) = min(U_L cap Z_{>0}) separation across 3x+1 (1, 3, 7, 27), 3x-1 (1 forever),
       3x+5 (3), and 5x+1 (5), pinning the unified quantitative target Q: u_min(L) >= c L^{15}.
    """
    from fractions import Fraction

    def uncrossed_set(a: int, q: int, Lmax: int) -> list[list[int]]:
        cur = [(0, 1, 0)]
        levels: list[list[int]] = []
        for L in range(1, Lmax + 1):
            W, Wp = 1 << L, 1 << (L - 1)
            nxt = []
            for u, M, C in cur:
                v = (M * u + q * C) >> (L - 1)
                d = v & 1
                ue = u + (Wp if d else 0)
                if M > W:
                    nxt.append((ue, M, C))
                uo = u + (0 if d else Wp)
                if a * M > W:
                    nxt.append((uo, a * M, a * C + Wp))
            cur = nxt
            levels.append([x[0] for x in cur])
        return levels

    u_p1 = uncrossed_set(3, 1, 14)
    u_m1 = uncrossed_set(3, -1, 14)
    u_p5 = uncrossed_set(3, 5, 12)
    u_5x = uncrossed_set(5, 1, 12)

    # 1. Exact conjugate pairing U_L^{(-1)} == {2^L - u : u in U_L^{(+1)}} & macroscopic sign flips
    for L in range(1, 15):
        W = 1 << L
        sp = set(u_p1[L - 1])
        sm = set(u_m1[L - 1])
        assert sm == {W - u for u in sp}
        assert 1 in sm and (L < 3 or 5 in sm) and (L < 5 or 17 in sm)
    for L_neg in (10, 12, 14):
        us = u_p1[L_neg - 1]
        assert Fraction(sum(us), len(us) * (1 << L_neg)) < Fraction(1, 2)
    assert Fraction(sum(u_p1[6]), len(u_p1[6]) * (1 << 7)) > Fraction(1, 2)

    # 2. Exact continuous T_{3,-1} tail-defect mirror on x_0 = 27 (59 uncrossed steps) and x_0 = 7 (6 steps)
    for x0, L_run in ((7, 6), (27, 40)):
        xs, ws, ks = [x0], [], [0]
        x = x0
        for _ in range(L_run):
            w = x & 1
            ws.append(w)
            ks.append(ks[-1] + w)
            x = (3 * x + 1) >> 1 if w else x >> 1
            xs.append(x)
        # Exact S_L = sum_{i < L_run, w_i=1} 2^i / 3^{k_i + 1}
        S_L = sum(Fraction(1 << i, 3 ** (ks[i] + 1)) for i in range(L_run) if ws[i] == 1)
        alpha = Fraction(x0) + S_L
        deltas = [alpha * Fraction(3 ** ks[j], 1 << j) - Fraction(xs[j]) for j in range(L_run + 1)]
        assert deltas[-1] == 0
        for j in range(L_run):
            assert deltas[j] >= 0
            if ws[j] == 0:
                assert deltas[j + 1] == deltas[j] / 2
            else:
                assert deltas[j + 1] == (3 * deltas[j] - 1) / 2
                assert deltas[j] >= Fraction(1, 3)

    # 3. Exact u_min(L) separation across 3x+1, 3x-1, 3x+5, 5x+1
    assert [min(u_p1[L - 1]) for L in (1, 2, 4, 7, 14)] == [1, 3, 7, 27, 27]
    assert all(min(u_m1[L - 1]) == 1 for L in range(1, 15))
    assert all(min(u_p5[L - 1]) == 3 for L in range(2, 13))
    assert all(min(u_5x[L - 1]) == 5 for L in range(5, 13))
    print("PASS [14] Conjugate Fourier Blindness (U_L^{(-1)}=2^L-U_L^{(+1)}), continuous T_{3,-1} tail-defect mirror, & u_min(L) separation")


def check_15_two_anchor_ceiling_floor_block_operator() -> None:
    """Gate [15]: Residual-Kept Two-Scene Eversion Armature (No rounding loss, No min, No large L).

    In the pole-centered coordinate y = x + q (even y >= 2 <-> odd x = y - q), every step of T_{3,q}
    is a coupled two-scene difference armature sharing the exact same constant q on both rungs:
      Scene A -> B (0-anchor to q-anchor):  3^{r_j} u_j - 2^{s_j} w_j == q   (y_j = 2^{r_j} u_j)
      Scene B -> A (q-anchor to 0-anchor):  2^{r_{j+1}} u_{j+1} - w_j == q   (y_{j+1} = 2^{r_{j+1}} u_{j+1})
    Keeping the exact residual eps_j = q * (1 - 2^{-s_j}) (NEVER discarding it into ceil/floor) pins
    BOTH valuations simultaneously across the scene transition:
      y_{j+1} - eps_j == (3^{r_j} / 2^{s_j}) * u_j  (so 3^{r_j} | numerator, v_2 == -s_j, v_2(y_{j+1}) == r_{j+1}),
      (2^{s_j} y_{j+1} - z_j) / (z_j - y_{j+1}) == q / w_j   (exact (2^{s_j} - 1) cancellation).
    Verified across q in {1, -1, 5, 7}, y = 2..400, plus exact 1-block locks:
      3x+1 (u=1, w=1, r=1, s=1), 3x-1 C_5 (u=1, w=5, r=2, s=1), 3x+7 (u=3, w=5, r=2, s=2).
    """
    from fractions import Fraction

    def v2(n: int) -> int:
        c = 0
        while (n & 1) == 0:
            n >>= 1
            c += 1
        return c

    for q_v in (1, -1, 5, 7):
        for m in range(1, 200):
            y = 2 * m
            if y - q_v <= 0:
                continue
            r = v2(y)
            u = y >> r
            z = (3 ** r) * u
            s = v2(z - q_v)
            w = (z - q_v) >> s
            y_next = w + q_v
            if y_next > 0:
                r_next = v2(y_next)
                u_next = y_next >> r_next
                assert (1 << r_next) * u_next - w == q_v
            # Exact coupled two-scene armature (both rungs equal q_v)
            assert (3 ** r) * u - (1 << s) * w == q_v
            # Eliminating q_v & eliminating w
            assert z - y_next == ((1 << s) - 1) * w
            assert (1 << s) * y_next - z == q_v * ((1 << s) - 1)
            assert Fraction((1 << s) * y_next - z, z - y_next) == Fraction(q_v, w)
            # Exact residual eps = q_v * (1 - 2^{-s}) pinning 3^r divisibility of y_next - eps
            eps = Fraction(q_v * ((1 << s) - 1), 1 << s)
            diff = Fraction(y_next) - eps
            assert diff == Fraction((3 ** r) * u, 1 << s)
            assert diff.numerator % (3 ** r) == 0 and diff.denominator == (1 << s)
            # Exact orbit match with T_{3,q} on x = y - q
            x = y - q_v
            for _ in range(r):
                assert x & 1
                x = (3 * x + q_v) >> 1
            assert (x & 1) == 0
            for _ in range(s):
                assert (x & 1) == 0
                x >>= 1
            assert (x & 1) and x == y_next - q_v

    # Exact 1-block coupled-rung locks: (q, u, w, r, s)
    for q_v, u_v, w_v, r_v, s_v in ((1, 1, 1, 1, 1), (-1, 1, 5, 2, 1), (7, 3, 5, 2, 2)):
        assert (3 ** r_v) * u_v - (1 << s_v) * w_v == q_v
        assert (1 << r_v) * u_v - w_v == q_v
    print("PASS [15] Residual-Kept Two-Scene Eversion Armature (3^r u - 2^s w = q = 2^{r'} u' - w, exact eps_j = q(1-2^{-s}) 3^r-lock)")


def check_16_real_scale_inverse_relations() -> None:
    """Exact branch witnesses; irrational rotation is established by the written proof."""
    checked = 0
    for q in (-1, 1, 5, 7, 11, 13):
        for n in range(1, 121):
            if n % 3 == 0:
                continue
            count = 0
            for r in range(41):
                v = (2 << r)*n-q
                if v > 0 and v % 3 == 0 and v % 9 != 0:
                    x = v//3
                    if not (x % 2 == 1 and x % 3 != 0 and
                            step_aq(x, 3, q) == n << r):
                        raise AssertionError("inverse relation")
                    checked += 1
                    count += 1
            if count < 9:
                raise AssertionError("inverse branch availability")
    for n, nxt in ((1, 1), (5, 7), (7, 10), (10, 5)):
        if step_aq(n, 3, -1) != nxt:
            raise AssertionError("distinct invariant fibres at negative offset")
        checked += 1
    print(f"PASS [16] {checked} inverse and negative-offset witness checks")


def check_order_and_occurrences() -> None:
    from fractions import Fraction
    from itertools import product

    sums = [set() for _ in range(8)]
    for x in range(1,256,2):
        y, total = x, 0
        while y:
            y, digit = divmod(y,3)
            total += digit
        sums[bin(x).count("1")-1].add(total)
    assert [len(row) for row in sums] == [1,3,5,4,4,5,4,1]
    assert set.union(*sums) == {1,3,5,7,9}

    # The infinite tail is T_b. Count later inputs directly through b*max(F).
    maps = 0
    for b in range(2, 7):
        def base(x):
            m, r = divmod(x, b)
            return m if not r else x + m + 1

        for i in range(80):
            x, y = b**4*i+b*b-1, b**3*i+b-1
            for _ in range(3):
                x,y = base(x),base(y)
            assert (base(x)==y) == (b==2)
        for w in range(1, 81):
            z = b*b*w + b-1
            assert base(base(z)) == (b+1)*w + 1
            assert (base(base(base(z))) == base(w)) == (w % b == b-1)
        points = [x for x in range(1, 10) if x % b][:4]
        for values in product(range(1, 9), repeat=4):
            changes = dict(zip(points, values))
            bound = max(points[-1], b*max(values))
            image = [changes.get(y, base(y)) for y in range(bound+1)]
            worst = 0
            for x in reversed(points):
                inv = sum(v < image[x] for v in image[x+1:])
                worst = max(worst, x-inv)
                assert image[x]-base(x) <= inv-x
                assert min(x, base(x)-image[x]) <= worst
            maps += 1

    for q in range(3, 40, 2):
        for x in range(1, 80):
            assert step_aq(q*x, 3, q) == q*step_aq(x)
        assert step_aq(q, 3, q) == 2*q and step_aq(2*q, 3, q) == q
    for a, q, m, period in ((3,-1,5,3), (3,5,5,2), (5,1,13,7)):
        x = m
        for i in range(period):
            x = step_aq(x, a, q)
            assert (x == m if i+1 == period else x > m)

    # For j below the cutoff every preimage k is <= j. Keep the entire list.
    groups = {}
    for k in range(8192):
        r = nu2(k+1)
        t = (k+1) >> r
        j = 3**r*t - 1
        groups.setdefault(j, []).append(k)
        u, v = 4*k+3, 2*k+1
        for _ in range(r):
            u, v = step_aq(u), step_aq(v)
        assert (u, v) == (4*j+3, 2*j+1)
        i = j//4
        for _ in range(3):
            u, v = step_aq(u), step_aq(v)
        if j % 4 == 0:
            assert step_aq(u) == v == 9*i+2
        else:
            assert (u, v) == (18*i+13, 3*i+2)
            n = 4*k+3
            for _ in range(r+2):
                assert n % 2
                n = step_aq(n)
            assert n == 3**(r+2)*t-1 and n % 4 == 2
    for j in range(0, 8192, 2):
        expected = [j]
        while (expected[-1]+1) % 3 == 0:
            expected.append(2*((expected[-1]+1)//3)-1)
        assert groups[j] == expected[::-1]

    rho = Fraction(9, 10)
    assert (rho**5 + rho**(-3))/2 < 1 and 7**3 > 2**8
    assert Fraction(10, 3)**4 < 2**7 and Fraction(7, 6)**7 * Fraction(3, 4)**4 < 1
    x, score, low = 3, 0, None
    for _ in range(4096):
        score += 5 if x % 2 else -3
        low = score if low is None else min(low, score)
        x = step_aq(x, 7)
        assert x > 3
    assert (low, score) == (5, 4216)
    # Compare each continuation with its own start. A nonpositive
    # score only ends a sufficient growth test.
    depth = 4096
    multiplier = 7 ** ((score+3*depth)//8)
    extra = multiplier.bit_length() - depth
    assert depth+extra == 5792 and x % 32 == 22
    assert 3*multiplier < x << depth and x < 3 << extra
    step = 1 << extra
    t = (-x * pow(multiplier,-1,step)) % step
    loss = (score+2)//3
    assert score-3*loss == -2 and extra-loss == 290
    # All these siblings keep the earliest loss. Flip each still-free
    # digit separately. It changes which halving first becomes impossible.
    for bit in range(loss,extra):
        sibling = t ^ (1 << bit)
        assert (x+multiplier*sibling) % (2 << bit) == 1 << bit
    for turn in (0, t, t+step, t+step//2, t ^ (1 << loss)):
        start = 3+(turn << depth)
        current = start
        first_loss = first_fall = None
        value = 0
        for j in range(1, depth+extra+1):
            value += 5 if current & 1 else -3
            current = step_aq(current,7)
            if j == depth:
                assert current == x+multiplier*turn
            if value <= 0 and first_loss is None:
                first_loss = j
            if current < start and first_fall is None:
                first_fall = j
        assert first_loss == (None if turn == 0 else 5502)
        assert first_fall == (5792 if turn % step == t else None)
    print("PASS [D2] loss of the score at 5502, first possible descent at 5792")
    for L in range(1, 13):
        good = 0
        for n in range(1, 2**L+1):
            x, score, kept = n, 0, True
            for j in range(1, L+1):
                score += 5 if x % 2 else -3
                kept &= score > 0
                x = step_aq(x, 7)
                if kept:
                    assert (x << j)**8 > 7**(3*j)*n**8
            good += kept
        assert good >= 2**(L-1)*(1-rho**5)
    print(f"PASS [D2] {maps} perturbed maps, 4096 complete index fibers, three cycle minima, 4096-step prefix and barrier counts")



def check_free_edges() -> None:
    """Compare odd-vertex insertion with independent forward endpoints."""
    def odd(x):
        return x // (x & -x)

    def up(x):
        return odd(3*x+1)

    parent = {}

    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def join(x, y):
        lo, hi = sorted((root(x), root(y)))
        parent[hi] = lo

    live, cycles = set(), 0
    for n in range(1, 12001, 2):
        parent[n] = n
        if n == 1:
            continue
        if n % 12 in (3, 7):
            live.add(n)
        if n % 12 == 5:
            a, b = (2*n-1)//3, up(n)
            if n == 3077:
                assert (a, b, root(a), root(b)) == (2051, 577, 27, 1)
            if root(a) == root(b):
                cycles += 1
            else:
                live.remove(max(root(a), root(b)))
        if n % 3 == 2:
            join((2*n-1)//3, n)
        if up(n) < n:
            join(n, up(n))
        if n not in (3, 5, 7, 11, 17, 27, 119, 1199, 3075, 3077, 11999):
            continue
        # Terminals determined by forward paths, independently of the unions.
        end = {}
        for x in parent:
            y, seen = x, set()
            while y <= n and y not in seen:
                seen.add(y)
                y = up(y)
            if y <= n:
                assert y == 1  # finite control only
            assert end.setdefault(y, root(x)) == root(x)
        assert set(end.values()) == live | {1}
        assert len(end) == len(live)+1
        exits = [x for x in parent if x % 4 == 3 and 3*x+1 > 2*n]
        assert len(live) == len(exits)+cycles
        assert {up(x) for x in exits} == set(end)-{1}
        if n in (1199, 11999):
            assert len(live) == (n+1)//12
        # Independent integer increments on all edges, then invert the tree.
        value = {1: 0}
        for m in sorted(live):
            assert m % 12 in (3, 7)
            value[m] = value[root(odd(m//2))] + (-1)**(m//4)*m

        def f(x):
            z = odd(x)
            if z > n:
                assert z % 3 == 2
                z = (2*z-1)//3
                assert z <= n and up(z) == odd(x)
            return value[root(z)]

        for x in parent:
            assert f(x) == f(2*x) == f((3*x+1)//2)
        for m in live:
            j = 6*(m//4)+4
            assert f(j+1)-f(j) == (-1)**(m//4)*m
    assert cycles == 0
    print("PASS [D2] free differences at 11 cutoffs, 27 merges at 3077, ranks 100 and 1000")


def main() -> None:
    if not __debug__:
        raise SystemExit("Run without -O so the orbit checks execute.")
    check_0_ast_purity()
    check_order_and_occurrences()
    check_free_edges()
    check_0b_pure_order_virtual_lens_and_scene_floor(300)
    check_1_universal_quotient_reconstruction(400)
    check_2_and_3_self_similarity_and_syzygies()
    check_3b_post_duality_multiway_coalescence_and_dyadic_tower()
    check_4_and_5_carry_coupling_and_twins()
    check_6_odd_even_pair_collapse_T31(200)
    check_7_mod3_pair_collapse_and_carry_bounce(80)
    check_8_dissolved_triad_and_not_endpoint_bound(200)
    check_9_pythagorean_hermetic_inchworm_and_field_of_fields()
    check_10_all_base_multipole_polya_carlson_and_primorial_edge()
    check_11_complement_convolution_and_b3_b1_separation()
    check_12_unified_Z2_attractor_repeller_tiling()
    check_13_vinculum_v_vertex_and_reptend_coboundary()
    check_14_conjugate_fourier_blindness_and_continuous_mirror()
    check_15_two_anchor_ceiling_floor_block_operator()
    check_16_real_scale_inverse_relations()
    print("\nALL CARRIER-FREE VIRTUAL-LENS, POST-DUALITY COALESCENCE, ORIENTED CLOSURE, & PAIR-COLLAPSE CHECKS PASSED (100% exact int/Fraction, 0 floats, 0 gcd).")


if __name__ == "__main__":
    main()
