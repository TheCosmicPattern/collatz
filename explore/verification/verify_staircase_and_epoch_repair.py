#!/usr/bin/env python3
"""
explore/verification/verify_staircase_and_epoch_repair.py — exact-integer checks of the controlled staircase (N2), epoch re-pairing (N3), one-modulus-per-length (F1), and 3-system (S) identities in
the historical MASTER_QUILT §4. This standalone verifier runs without the research ledger.

  N2  controlled staircase:  W*S_r(y) = M*y + sum_{j : y_j odd} eps_j * w_j
      and (S) fails at r  <=>  S_r has an integer fixed point y* >= u_r       (all words, 3 <= m <= 14)
  N3  epoch re-pairing:      x = 2^h - a (exactly h bits)  ->  x' = 3^k - a',  a'' = a' + 2^h' - 3^k
  F1  one modulus per length: every first-crossing word of length m has the same k
  F2  three-system status of (S) itself: 3x-1 has zero first-crossing failures (Delta_bar >= 1),
      3x+5 has them, 3x+1 has none in range — the same identity read in three places
"""
from __future__ import annotations
from itertools import product


def T(x: int, q: int = 1) -> int:
    return (3 * x + q) // 2 if x & 1 else x // 2


def word_invariants(r):
    m, k = len(r), sum(r)
    W, M = 1 << m, 3 ** k
    C = Z = 0
    rem = k
    w = []
    for j, b in enumerate(r):
        if b:
            rem -= 1
        wj = (1 << j) * 3 ** rem          # w_j = 2^j * 3^{k_{>j}}
        w.append(wj)
        if b:
            C += wj
        else:
            Z += wj
    mu = W - M
    u = (-C * pow(M, -1, W)) % W
    v = (M * u + C) // W
    return m, k, W, M, mu, C, Z, u, v, w


def staircase(r, y):
    """Apply ceil(3y/2) where r_j = 1 and floor(y/2) where r_j = 0. Returns (image, odd-set of the pseudo-orbit)."""
    odd = []
    for j, b in enumerate(r):
        if y & 1:
            odd.append(j)
        y = -((-3 * y) // 2) if b else y // 2
    return y, odd


def is_first_crossing(r):
    k = 0
    for j, b in enumerate(r, 1):
        k += b
        crossed = (1 << j) > 3 ** k
        if crossed != (j == len(r)):
            return False
    return True


def check_N2():
    n_words = n_pts = 0
    fails_S = fix_ge_u = 0
    for m in range(3, 15):
        for r in product((0, 1), repeat=m):
            if not is_first_crossing(r) or sum(r) < 2:
                continue
            n_words += 1
            m_, k, W, M, mu, C, Z, u, v, w = word_invariants(r)
            for y in list(range(-40, 200)) + [u, u + W, u - W, 2 * u + 1]:
                img, odd = staircase(r, y)
                G = sum((1 if r[j] else -1) * w[j] for j in odd)
                assert W * img == M * y + G, (r, y)
                n_pts += 1
            # (S) fails  <=>  staircase has a fixed point >= u   (search the only possible window [u, C/mu])
            top = C // mu
            has_fix = any(staircase(r, y)[0] == y for y in range(u, max(u, top) + 1))
            assert has_fix == (u - v <= 0), (r, u, v)
            fails_S += (u - v <= 0)
            fix_ge_u += has_fix
    # negative control: flipping one sign must break the identity somewhere
    r = (1, 1, 0, 1, 0, 0, 0)
    _, _, W, M, mu, C, Z, u, v, w = word_invariants(r)
    broke = False
    for y in range(1, 60):
        img, odd = staircase(r, y)
        G_bad = sum(w[j] for j in odd)            # all signs +1: wrong on even-labelled places
        broke |= (W * img != M * y + G_bad)
    assert broke
    print(f"[N2] signed-staircase identity: {n_words} first-crossing words (3<=m<=14), {n_pts} points, 0 violations; "
          f"negative control trips. (S)-failures={fails_S}, words with a fixed point >= u: {fix_ge_u}")


def check_N2_q5():
    """Same equivalence must DETECT the 3x+5 failures (three-system control)."""
    # (start, first-crossing length, arrival). The last start descends.
    cases = ((19, 5, 19), (23, 5, 23), (71, 8, 73), (99, 27, 109),
             (103, 8, 104), (187, 27, 187), (347, 27, 347), (9, 2, 8))
    failures = 0
    for x0, length, arrival in cases:
        x, r = x0, []
        for _ in range(length):
            b = x & 1
            r.append(b)
            x = T(x, 5)
        assert is_first_crossing(r) and x == arrival, (x0, r, x, arrival)
        # in 3x+5 the start x0 has the 3x+1 record of x0/5; the rational class member is y = x0/5
        m, k, W, M, mu, C, Z, u, v, w = word_invariants(tuple(r))
        assert W * x == M * x0 + 5 * C
        assert (x0 - x <= 0) == (5 * C >= mu * x0)        # failure <=> x0/5 <= c_r
        failures += x >= x0
    assert failures == 7
    print("[N2/q5] seven non-descending returns and one descending control: "
          "the return is non-descending exactly when x0/5 <= C/mu")


def check_N3():
    n = 0
    for x in range(3, 6000):
        h = x.bit_length()
        a = (1 << h) - x
        y, z, k = x, -a, 0
        for _ in range(h):
            k += y & 1
            assert (y & 1) == (z & 1)          # same record for h steps
            y, z = T(y), T(z)
        a1 = -z
        assert a1 >= 1 and y == 3 ** k - a1
        assert (y & 1) != (z & 1), (x, h, y, z)
        h1 = y.bit_length()
        a2 = (1 << h1) - y
        assert a2 == a1 + (1 << h1) - 3 ** k
        n += 1
    # negative control: the pairing must fail at h+1 steps (parities part at the horizon)
    x = 27; h = x.bit_length(); y, z = x, x - (1 << h)
    for _ in range(h):
        y, z = T(y), T(z)
    assert (y & 1) != (z & 1)
    print(f"[N3] epoch re-pairing a'' = a' + 2^h' - 3^k: {n} starts, 0 violations; twin parities part exactly at the horizon")


def check_F1_F2():
    by_m = {}
    neg_fail = pos_fail = q5_fail = 0
    for m in range(3, 17):
        ks = set()
        for r in product((0, 1), repeat=m):
            if not is_first_crossing(r):
                continue
            _, k, W, M, mu, C, Z, u, v, w = word_invariants(r)
            ks.add(k)
            if k >= 2:
                pos_fail += (u - v <= 0)
                # negative face: least positive start of 3x-1 on the same word is W-u, arrival M-v
                neg_fail += ((W - u) - (M - v) <= 0)
                assert (W - u) - (M - v) == mu - (u - v) and mu - (u - v) >= -(-Z // M) >= 1
                # 3x+5 on the same word: least positive start 5u mod W
                u5 = (5 * u) % W
                v5 = (M * u5 + 5 * C) // W
                q5_fail += (u5 - v5 <= 0 and u5 % 5 != 0)
        by_m[m] = ks
    # [CORR] first run asserted len(ks)==1 and failed: F_m is EMPTY when no k has 3^k < 2^m < 2*3^k (m = 3, 6, 9, 11, 14, ...).
    assert all(len(ks) <= 1 for ks in by_m.values())
    empty = [m for m, ks in by_m.items() if not ks]
    assert all(not any(3 ** k < (1 << m) < 2 * 3 ** k for k in range(m + 1)) for m in empty)
    assert (pos_fail, neg_fail, q5_fail) == (0, 0, 5), (pos_fail, neg_fail, q5_fail)
    print(f"[F1] at most one k (one modulus mu_m) per first-crossing length, m=3..16: {{m: k}} = "
          f"{ {m: next(iter(ks)) for m, ks in by_m.items() if ks} }; empty lengths {empty} (no k with 3^k < 2^m < 2*3^k)")
    print(f"[F2] first-crossing words m<=16, k>=2: failures  3x+1: {pos_fail}   3x-1: {neg_fail} (theorem: Delta_bar >= ceil(Z/M) >= 1)   3x+5: {q5_fail}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Verification requires assertions; run without -O.")
    check_N2()
    check_N2_q5()
    check_N3()
    check_F1_F2()
    print("ALL IDENTITY CHECKS PASSED")
