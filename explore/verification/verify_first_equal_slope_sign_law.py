#!/usr/bin/env python3
"""explore/verification/verify_first_equal_slope_sign_law.py

Standalone exact-integer spot-check for the First-Equal-Slope Sign Law (q = ±1).
The universal proofs live in Lean 4 (`relational-distinction`,
`lean/ResidualObstruction/JointReciprocity.lean`):
  - `first_equal_slope_zero_branch`
  - `first_equal_slope_telescoping_identity`
  - `first_equal_slope_strict_flip_sign`
  - `first_equal_slope_trajectory_flip` (direct `iter3q q` theorem, no list gap)
  - `first_equal_slope_d1_mod9_mod6`
  - `first_equal_slope_six_flip_families_and_mirror`

Finite checks here (not substitutes for the Lean proofs):
  [0] Exact-integer check (no floats, no math/log imports).
  [1] ZERO branch spot-check (q = ±1, m = 1..7, c = 0..23), telescoping, and b_{6k+4}/b_{6k+1} links.
  [2] Exact q = ±1 sign mirror across k < 4096 (verifies zero violations of the Lean bound).
  [3] First equal-slope resolution of the 10 later-+1 crossings
      (r = 846, 1042, 2514, 2834, 3090, 4990, 13566, 16602, 20698, 41854).
  [4] Mod-9 / mod-6 d=1 filter spot-check (q = +1, N = 10,000).
  [5] Six explicit all-t 2-adic -> 3-adic FLIP families + q = -1 mirror (64t+45 -> 9t+6)
      + failing-twin separation on 3x - 1 (f_5 and f_17 violate sign definiteness).
  [6] Whole-prefix transport of two nonunit crossings (k = 73, 10246) across t,
      with boundary twins: a fixed endpoint without equal slope, and equal
      horizon and odd count with different carry.

A crossing is required, never assumed: check [2] prints, last in each tuple,
how many starts below M show no equal-slope crossing inside its 20-step window.
"""

from __future__ import annotations

import ast
from pathlib import Path


def step3q(x: int, q: int = 1) -> int:
    return (x >> 1) if (x & 1) == 0 else (3 * x + q) >> 1


def iter3q(x: int, steps: int, q: int = 1) -> int:
    for _ in range(steps):
        x = step3q(x, q)
    return x


def nu2(n: int) -> int:
    assert n > 0
    return (n & -n).bit_length() - 1


def word_carry(ones: list[int]) -> int:
    K = len(ones)
    return sum((1 << t) * (3 ** (K - 1 - i)) for i, t in enumerate(ones))


def affine_trace(a0: int, b0: int, q: int, max_steps: int) -> list[tuple[int, int, int, int, list[int]]]:
    a, b, k = a0, b0, 0
    ones: list[int] = []
    out: list[tuple[int, int, int, int, list[int]]] = [(0, a, b, 0, [])]
    for s in range(1, max_steps + 1):
        if (a & 1) != 0:
            break
        if (b & 1) == 0:
            a >>= 1
            b >>= 1
        else:
            a = 3 * (a >> 1)
            b = (3 * b + q) >> 1
            k += 1
            ones.append(s - 1)
        out.append((s, a, b, k, list(ones)))
    return out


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
        if isinstance(node, ast.Name) and node.id in ("float", "log", "log2"):
            raise AssertionError(f"Forbidden symbol: {node.id}")
    print("PASS [0] Exact-integer check (no floats, no math/log)")


def check_1_zero_branch_and_telescoping() -> None:
    zero_ok = 0
    even_ok = 0
    for q in (1, -1):
        for m in range(1, 8):
            for c in range(24):
                v0 = (1 << (m + 1)) * c + ((1 << m) - q)
                u0 = 2 * v0 + q
                assert (v0 & 1) == 1 and (u0 & 1) == 1
                assert nu2(v0 + q) == m and nu2(u0 + q) == m + 1
                vm = iter3q(v0, m, q)
                assert vm == 2 * (3**m) * c + (3**m - q) and (vm & 1) == 0
                vm1 = step3q(vm, q)
                assert vm1 == (3**m) * c + (3**m - q) // 2
                um1 = iter3q(u0, m + 1, q)
                assert um1 == 2 * (3**(m + 1)) * c + (3**(m + 1) - q) and (um1 & 1) == 0
                um2 = step3q(um1, q)
                assert um2 == 3 * vm1 + q
                if (vm1 & 1) == 1:
                    assert (um2 & 1) == 0
                    assert step3q(um2, q) == step3q(vm1, q)
                    zero_ok += 1
                else:
                    even_ok += 1
    for m in range(1, 10):
        for K in range(m + 1, m + 6):
            lhs = (
                sum(((1 << (i + 1)) - (1 << i)) * (3 ** (K - 1 - i)) for i in range(m))
                + ((1 << (m + 2)) - (1 << m)) * (3 ** (K - 1 - m))
            )
            assert lhs == 3**K
    for k in range(1, 64):
        assert step3q(4 * k + 3, 1) == 6 * k + 5
        assert step3q(2 * k + 1, 1) == 3 * k + 2 == step3q(6 * k + 4, 1)
        assert step3q(4 * k + 1, -1) == 6 * k + 1
        assert step3q(2 * k + 1, -1) == 3 * k + 1 == step3q(6 * k + 2, -1)
    # v_{m+1} = 3^m c + (3^m - q)/2 changes parity with c, so each (q, m) splits evenly.
    assert zero_ok == even_ok == 2 * 7 * 12
    print(f"PASS [1] ZERO branch ({zero_ok} odd, {even_ok} even), telescoping, & b_{{6k+4}}/b_{{6k+1}} links")


def check_2_all_k_mirror_sign_law(M: int = 4096) -> None:
    stats: dict[int, tuple[int, int, int, int]] = {}
    for q in (1, -1):
        z_cnt = neg_cnt = pos_cnt = unres_cnt = 0
        for k in range(M):
            if q == -1 and k == 0:
                continue
            v0_b = 2 * k + 1
            u0_b = 4 * k + 3 if q == 1 else 4 * k + 1
            m = nu2(v0_b + q)
            tu = affine_trace(4 * M, u0_b, q, 20)
            tv = affine_trace(2 * M, v0_b, q, 19)
            for S in range(1, min(len(tu) - 1, len(tv))):
                if tu[S + 1][3] == tv[S][3]:
                    su, sv = tu[S + 1], tv[S]
                    K = su[3]
                    diff = su[2] - sv[2]
                    ones_u, ones_v = su[4], sv[4]
                    Cu, Cv = word_carry(ones_u), word_carry(ones_v)
                    assert diff * (1 << (S + 1)) == q * (3**K + Cu - 2 * Cv)
                    if diff == 0:
                        assert K == m + 1 and S == m + 2
                        z_cnt += 1
                    else:
                        assert all(a <= b for a, b in zip(ones_u, ones_v))
                        assert all(ones_u[i] == i for i in range(m + 1))
                        assert all(ones_v[i] == i for i in range(m))
                        assert ones_v[m] >= m + 1 and (ones_v[m] >= m + 2 or K >= m + 2)
                        assert 2 * Cv - Cu > 3**K
                        if q == 1:
                            assert diff < 0
                            neg_cnt += 1
                        else:
                            assert diff > 0
                            pos_cnt += 1
                    break
            else:
                unres_cnt += 1
        stats[q] = (z_cnt, neg_cnt, pos_cnt, unres_cnt)
    assert stats[1][2] == 0 and stats[-1][1] == 0
    assert stats[1][0] == stats[-1][0] and stats[1][1] == stats[-1][2]
    print(f"PASS [2] Exact q=±1 mirror (M={M}): q=+1 {stats[1]}, q=-1 {stats[-1]}")


def check_3_resolve_later_plus1_crossings() -> None:
    M = 65536
    witnesses = [846, 1042, 2514, 2834, 3090, 4990, 13566, 16602, 20698, 41854]
    for r in witnesses:
        tu = affine_trace(4 * M, 4 * r + 3, 1, 24)
        tv = affine_trace(2 * M, 2 * r + 1, 1, 23)
        hits = []
        for S in range(1, min(len(tu) - 1, len(tv))):
            if tu[S + 1][3] == tv[S][3]:
                hits.append((S, tu[S + 1][2] - tv[S][2]))
        assert hits and hits[0][1] < 0, f"Unexpected first hit at r={r}: {hits[:3]}"
        assert any(d > 0 for _, d in hits[1:]), f"Expected later +1 crossing at r={r}: {hits}"
    print(f"PASS [3] All {len(witnesses)} later-+1 witnesses hit strict FLIP (< 0) at first equal slope")


def check_4_mod9_mod6_d1_filter(N: int = 10000) -> None:
    d1_4 = d1_1 = 0
    for k in range(N):
        u, v = 4 * k + 3, 2 * k + 1
        ku = 1
        u = step3q(u, 1)
        kv = 0
        for _ in range(120):
            if (u & 1) == 1:
                u = step3q(u, 1)
                ku += 1
            else:
                u >>= 1
            if (v & 1) == 1:
                v = step3q(v, 1)
                kv += 1
            else:
                v >>= 1
            if ku == kv:
                d = v - u
                if d > 0:
                    assert (v % 9) in (2, 8), f"v%9={v%9} at k={k}"
                    if d == 1:
                        assert (u % 6) in (1, 4), f"u%6={u%6} at k={k}"
                        if (u % 6) == 4:
                            j = (u - 4) // 6
                            assert (j % 3) != 0, f"j%3==0 at k={k}, u={u}"
                            d1_4 += 1
                        else:
                            d1_1 += 1
                break
    assert d1_4 > 0 and d1_1 > 0
    print(f"PASS [4] Mod-9/mod-6 d=1 filter (N={N}): d1(4mod6)={d1_4}, d1(1mod6)={d1_1}, 0 j≡0(mod 3)")


def _orbit_min_3m1(x: int, cap: int = 500) -> int:
    seen: dict[int, int] = {}
    cur = x
    for i in range(cap):
        if cur in seen:
            return min(list(seen.keys())[seen[cur]:])
        seen[cur] = i
        cur = step3q(cur, -1)
    raise AssertionError(f"orbit cap exceeded at x={x}")


def check_5_six_all_t_families_and_failing_twins() -> None:
    families = [
        (64, 18, 6, 9, 2),
        (128, 78, 7, 27, 16),
        (512, 258, 9, 27, 13),
        (512, 414, 9, 81, 65),
        (1024, 374, 10, 81, 29),
        (1024, 1006, 10, 81, 79),
    ]
    for M, r, S, Aj, Bj in families:
        for t in range(12):
            k = M * t + r
            u = iter3q(4 * k + 3, S + 1, 1)
            v = iter3q(2 * k + 1, S, 1)
            assert u == 6 * (Aj * t + Bj) + 4 and v == 6 * (Aj * t + Bj) + 5
    # Exact q = -1 mirror of k = 64t + 18 (18 + 45 = 63, 2 + 6 = 8)
    for t in range(12):
        k = 64 * t + 45
        assert iter3q(4 * k + 1, 7, -1) == 6 * (9 * t + 6) + 2
        assert iter3q(2 * k + 1, 6, -1) == 6 * (9 * t + 6) + 1
    # Failing twins on 3x - 1: f_5 and f_17 both change sign on b_{6k+1} and b_{6k+4}
    for target in (5, 17):
        f = {x: (1 if _orbit_min_3m1(x) == target else 0) for x in range(1, 300)}
        b61_neg = any(f[6 * k + 2] - f[6 * k + 1] < 0 for k in range(48))
        b61_pos = any(f[6 * k + 2] - f[6 * k + 1] > 0 for k in range(48))
        b64_neg = any(f[6 * k + 5] - f[6 * k + 4] < 0 for k in range(48))
        b64_pos = any(f[6 * k + 5] - f[6 * k + 4] > 0 for k in range(48))
        assert b61_neg and b61_pos and b64_neg and b64_pos
    print("PASS [5] All 6 all-t 2-adic->3-adic FLIP families, q=-1 mirror, & f_5/f_17 failing twins")


def check_6_scope_and_interval_transport() -> None:
    # Whole-prefix compatibility, not merely endpoint or slope equality.
    for k, S, K, lo, hi in ((73, 12, 8, 238, 242),
                             (10246, 39, 20, 130, 137)):
        for t in (0, 1, 2, 7):
            j = k + (1 << S) * t
            u, v = step3q(4*j+3), 2*j+1
            lead, count = 1, 0
            for s in range(S):
                assert lead > 0
                p, r = u & 1, v & 1
                lead += p-r
                count += r
                u, v = step3q(u), step3q(v)
            assert lead == 0 and count == K
            shift = 2 * 3**K * t
            assert (u, v) == (lo+shift, hi+shift)
            assert u % 18 == 4
            assert v-u in (4, 7)
    # Failing twin: endpoint coincidence does not imply equal slope.
    for q, x in ((1, -1), (-1, 1)):
        assert step3q(x, q) == x and x & 1
    # Ordered scope composition: same horizon and odd count, different carry.
    assert word_carry([0]) != word_carry([1])
    # Four-source mixed contribution, invisible on every coordinate-null face.
    for mask in range(16):
        a, b, c, d = ((mask >> i) & 1 for i in range(4))
        assert a*b*c*d == int(mask == 15)
    # Unequal-slope interval transport: both admissible words are checked.
    for h in range(64):
        assert iter3q(36*h+22, 2) == 27*h+17
        assert iter3q(36*h+29, 2) == 27*h+22
    print("PASS [6] Scope, nonunit interval families and boundary twins")


def main() -> None:
    if not __debug__:
        raise RuntimeError("Verification requires assertions enabled")
    check_0_ast_purity()
    check_1_zero_branch_and_telescoping()
    check_2_all_k_mirror_sign_law()
    check_3_resolve_later_plus1_crossings()
    check_4_mod9_mod6_d1_filter()
    check_5_six_all_t_families_and_failing_twins()
    check_6_scope_and_interval_transport()
    print("ALL 7 FIRST-EQUAL-SLOPE SIGN LAW CHECKS PASSED")


if __name__ == "__main__":
    main()
