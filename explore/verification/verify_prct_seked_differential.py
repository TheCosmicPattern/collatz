#!/usr/bin/env python3
"""Exact-integer verifier for docs/research/PRCT_SEKED_DIFFERENTIAL_CODIFICATION.md.

Zero external dependencies (pure Python 3.9+ stdlib). Verifies:
  1. Egyptian Seked (1/7) & Rwy (2/3) Diophantine reciprocity & Bondi k = 7, 3/2;
  2. Lifted (W, M, mu) three-modulus Seked/Rwy reciprocity on F_m (m = 4..16);
  3. Same-word (EVEN, ODD, NULL) & (full, fraction, skm, ro) identities on 3x+1, 3x-1, 3x+5;
  4. Same-set {0,1}^8 (NULL, EVEN, ODD) partition + 1^8 puncture;
  5. Extended Hamming coset carry & start congruences at L = 8 and L = 16, plus L = 7 q_sec;
  6. Aff(1, Q) swap holonomy, Lag-1 skew gyrator J, and AOE modular-inverse pinning.
"""

from __future__ import annotations

from fractions import Fraction
import sys

sys.dont_write_bytecode = True


def word_inv(word: tuple[int, ...]) -> tuple[int, int, int, int]:
    w_val, m_val, c_val, z_val = 1, 1, 0, 0
    for r in word:
        mf = 1 + 2 * r
        c_val = c_val * mf + r * w_val
        z_val = z_val * mf + (1 - r) * w_val
        w_val <<= 1
        m_val *= mf
    return w_val, m_val, c_val, z_val


def start_arrival_q(word: tuple[int, ...], q: int = 1) -> tuple[int, int, int, int]:
    w_val, m_val, c_val, _ = word_inv(word)
    u1 = (-c_val * pow(m_val, -1, w_val)) % w_val
    v1 = (m_val * u1 + c_val) // w_val
    wrap = (q * u1) // w_val
    u_q = q * u1 - wrap * w_val
    v_q = q * v1 - wrap * m_val
    return u_q, v_q, u_q - v_q, wrap


def first_crossings(k: int) -> tuple[int, list[tuple[int, ...]]]:
    mu_arr = [0] * (k + 1)
    p3 = 1
    for i in range(k + 1):
        mu_arr[i] = 0 if i == 0 else p3.bit_length() - 1
        p3 *= 3
    m = mu_arr[k] + 1
    words: list[tuple[int, ...]] = []

    def bt(idx: int, prev: int, chosen: list[int]) -> None:
        if idx == k:
            w = [0] * m
            for j in chosen:
                w[j] = 1
            words.append(tuple(w))
            return
        lo = 0 if idx == 0 else max(idx, prev + 1)
        for j in range(lo, mu_arr[idx] + 1):
            chosen.append(j)
            bt(idx + 1, j, chosen)
            chosen.pop()

    bt(0, -1, [])
    return m, words


def orbit(x, q, steps):
    states = [x]
    for _ in range(steps):
        x = (3*x+q)//2 if x%2 else x//2
        states.append(x)
    return states


def check_signed_continuations():
    for u, entry, cycle in [(-11,9,[5,11,20,10]), (5,0,[5,11,20,10]), (21,4,[14,7])]:
        track = orbit(u,7,20)
        assert track[entry:] == [cycle[i%len(cycle)] for i in range(21-entry)]
        assert all(x not in cycle for x in track[:entry])
    # All lifts of each turn to the next depth. Every suffix is attained.
    for k in range(14):
        seen = set()
        for t in range(-(1<<k),1<<k):
            u = 5+16*t
            track = orbit(u,7,k+4)
            assert orbit(-u,-7,k+4) == [-a for a in track]
            assert track[:5] == [u,11+24*t,20+36*t,10+18*t,5+9*t]
            v = track[4]
            assert divmod(16*v-9*u,7) == (5,0)
            assert (u-v, (u-v)%7, u%16, v%9) == (7*t,0,5,5)
            assert (v == u) == (u == 5)
            seen.add(tuple(a%2 for a in track[4:-1]))
        assert len(seen) == 1<<k
    assert orbit(11,-7,4)[-1] == 4
    assert orbit(-5,-7,4)[-1] == -5


def verify_seked_rwy_axioms() -> None:
    check_signed_continuations()
    # Base (7, 3) reciprocity: 3*r7 - 7*r3 + 4*n == 21*(q3 - q7)
    for n in range(-210, 211):
        q7, r7 = divmod(n, 7)
        q3, r3 = divmod(n, 3)
        if 3 * r7 - 7 * r3 + 4 * n != 21 * (q3 - q7):
            raise RuntimeError(f"Base Seked/Rwy reciprocity failed at n={n}")
    # Bondi k^2 = (1 + beta)/(1 - beta) for Seked t=1/7 -> beta=24/25 -> k=7; Rwy t=2/3 -> beta=5/13 -> k=3/2
    for t, k_exp in ((Fraction(1, 7), Fraction(7, 1)), (Fraction(2, 3), Fraction(3, 2))):
        beta = (1 - t * t) / (1 + t * t)
        if (1 + beta) / (1 - beta) != k_exp * k_exp:
            raise RuntimeError(f"Bondi k-ratio mismatch for t={t}")


def verify_same_word_differential() -> dict[str, int]:
    checked = 0
    fails_q5 = 0
    for k in range(2, 11):  # F_4 through F_16
        m, words = first_crossings(k)
        w_val, m_val = 1 << m, 3 ** k
        mu_val = w_val - m_val
        for w in words:
            _, _, c1, z1 = word_inv(w)
            if z1 - c1 != mu_val:
                raise RuntimeError("Z - C != mu")
            u1, v1, d1, w1 = start_arrival_q(w, 1)
            if w1 != 0 or d1 <= 0:
                raise RuntimeError(f"3x+1 unexpected wrap/failure on F_{m}")
            # Pairwise differentials share C1
            f_e, f_o, f_n = Fraction(u1, w_val), Fraction(v1, m_val), Fraction(d1, mu_val)
            if not (f_n < f_e < f_o):
                raise RuntimeError("Ordering Delta/mu < u/W < v/M violated")
            if (f_o - f_e, f_e - f_n, f_o - f_n) != (
                Fraction(c1, m_val * w_val),
                Fraction(c1, mu_val * w_val),
                Fraction(c1, mu_val * m_val),
            ):
                raise RuntimeError("Shared-minor pairwise differential failed")
            # Universal apposition (Thm 24.1) at (x=u1, m=W, d=mu, h=-C1)
            a_fwd = mu_val * u1 - c1
            a_app = m_val * u1 + c1 + w_val - 1
            if (a_fwd // w_val, a_fwd % w_val) != (d1, 0):
                raise RuntimeError("Forward apposition mismatch")
            if (a_app // w_val, a_app % w_val) != (v1, w_val - 1):
                raise RuntimeError("Counter apposition mismatch")
            # Three-modulus Seked/Rwy reciprocity on q in (1, 5)
            for q in (1, 5):
                c_q = q * c1
                u_q, v_q, d_q, wr_q = start_arrival_q(w, q)
                if d_q != q * d1 - mu_val * wr_q:
                    raise RuntimeError("Scale-before-floor zero-winding law failed")
                q_w, r_w = divmod(c_q, w_val)
                q_m, r_m = divmod(c_q, m_val)
                q_mu, r_mu = divmod(c_q, mu_val)
                if m_val * r_w - w_val * r_m + mu_val * c_q != m_val * w_val * (q_m - q_w):
                    raise RuntimeError("(W, M) Seked/Rwy reciprocity failed")
                if mu_val * r_w - w_val * r_mu + m_val * c_q != mu_val * w_val * (q_mu - q_w):
                    raise RuntimeError("(W, mu) Seked/Rwy reciprocity failed")
                if mu_val * r_m - m_val * r_mu + (m_val - mu_val) * c_q != mu_val * m_val * (q_mu - q_m):
                    raise RuntimeError("(M, mu) Seked/Rwy reciprocity failed")
                # Scale-symmetric full-quotient jump
                if ((mu_val * v_q) // m_val - (mu_val * u_q) // w_val) != (q_m - q_w):
                    raise RuntimeError("Full-quotient jump mismatch")
                # Full + skm decomposition
                skm_c = Fraction(mu_val - r_mu, mu_val) if r_mu > 0 else Fraction(0)
                if Fraction(w_val * d_q, mu_val) != (u_q - q_mu - (1 if r_mu > 0 else 0)) + skm_c:
                    raise RuntimeError("full + skm identity failed")
                if (d_q == 0) != (r_mu == 0 and q_mu == u_q):
                    raise RuntimeError("NULL cycle characterization failed")
                if q == 5 and d_q <= 0:
                    fails_q5 += 1
            # 3x-1 = skm reflection
            u_m, v_m, d_m, wr_m = start_arrival_q(w, -1)
            if wr_m != -1 or d_m != mu_val - d1 or (u_m, v_m) != (w_val - u1, m_val - v1):
                raise RuntimeError("3x-1 skm reflection mismatch")
            checked += 1
    return {"first_crossings_checked_F4_to_F16": checked, "three_x_plus_5_failures_seen": fails_q5}


def verify_dyadic_rungs_and_coset_congruences() -> dict[str, int]:
    # L = 8: (NULL, EVEN, ODD) partition + 1^8 puncture + coset carry/start congruences
    w8 = 256
    buckets = {"NULL": [0, 0, 0, 0, 0], "EVEN": [0, 0, 0, 0, 0], "ODD": [0, 0, 0, 0, 0]}
    null_no1 = [0, 0, 0, 0, 0]
    coset_u8 = [[0] * 8, [0] * 8]
    coset_c8 = [[0] * 8, [0] * 8]
    for mask in range(w8):
        w = tuple((mask >> j) & 1 for j in range(8))
        p = bin(mask).count("1") & 1
        s = 0
        for j in range(8):
            if (mask >> j) & 1:
                s ^= j
        _, m_val, c_val, _ = word_inv(w)
        u, v, d1, _ = start_arrival_q(w, 1)
        coset_u8[p][s] += u
        coset_c8[p][s] = (coset_c8[p][s] + c_val) & 0xFF
        key = "NULL" if (p == 0 and s == 0) else ("EVEN" if p == 0 else "ODD")
        for idx, val in enumerate((w8, m_val, u, v, d1)):
            buckets[key][idx] += val
            if key == "NULL" and mask != 255:
                null_no1[idx] += val

    if buckets["NULL"] != [4096, 7696, 1736, 7046, -5310]:
        raise RuntimeError(f"L=8 NULL bucket mismatch: {buckets['NULL']}")
    if null_no1 != [3840, 1135, 1481, 486, 995]:
        raise RuntimeError(f"L=8 NULL\\1^8 mismatch: {null_no1}")
    if buckets["EVEN"] != [28672, 25200, 13944, 13935, 9]:
        raise RuntimeError(f"L=8 EVEN bucket mismatch: {buckets['EVEN']}")
    if buckets["ODD"] != [32768, 32640, 16960, 19590, -2630]:
        raise RuntimeError(f"L=8 ODD bucket mismatch: {buckets['ODD']}")
    if any(coset_u8[p][s] % 128 != 72 for p in (0, 1) for s in range(8)):
        raise RuntimeError("L=8 coset start congruence mod 128 failed")
    if any(coset_c8[0][s] != 8 for s in range(8)) or any(coset_c8[1][s] != 248 for s in range(8)):
        raise RuntimeError("L=8 coset carry congruence mod 256 failed")

    # L = 16: exact coset carry and start congruences mod 65536 across all 32 cosets
    w16 = 65536
    sum_u16 = [[0] * 16, [0] * 16]
    sum_c16 = [[0] * 16, [0] * 16]
    for u0 in range(w16):
        x = u0
        p, s, m_mod = 0, 0, 1
        for j in range(16):
            r = x & 1
            if r:
                p ^= 1
                s ^= j
                m_mod = (m_mod * 3) & 0xFFFF
                x = (3 * x + 1) >> 1
            else:
                x >>= 1
        sum_u16[p][s] += u0
        sum_c16[p][s] = (sum_c16[p][s] + (-m_mod * u0)) & 0xFFFF
    if any(sum_u16[p][s] % w16 != 1024 for p in (0, 1) for s in range(16)):
        raise RuntimeError("L=16 coset start congruence mod 65536 failed")
    if any(sum_c16[0][s] != 1024 for s in range(16)) or any(sum_c16[1][s] != 64512 for s in range(16)):
        raise RuntimeError("L=16 coset carry congruence mod 65536 failed")

    # L = 7: Theorem 15 q_sec split E = S (+) Q
    q_sec = (0x00, 0x72, 0x65, 0x17, 0x4B, 0x39, 0x2E, 0x5C)
    cols7 = (1, 2, 4, 3, 6, 7, 5)

    def syn7(w7: int) -> int:
        acc = 0
        for j in range(7):
            if (w7 >> j) & 1:
                acc ^= cols7[j]
        return acc

    s_code = [w7 for w7 in range(128) if syn7(w7) == 0 and (bin(w7).count("1") & 1) == 0]
    for qv in q_sec:
        su = sum(start_arrival_q(tuple(((sv ^ qv) >> j) & 1 for j in range(7)), 1)[0] for sv in s_code)
        sm = sum(3 ** bin(sv ^ qv).count("1") for sv in s_code)
        if su % 64 != 4 or sm not in (568, 1080):
            raise RuntimeError("L=7 q_sec coset invariant failed")

    return {"L8_cosets_verified": 16, "L16_cosets_verified": 32, "L7_qsec_cosets_verified": 8}


def verify_holonomy_gyrator_and_aoe() -> None:
    # Aff(1, Q) swap holonomy: (E * O_q)^-1 * (O_q * E) = [[1, q/3], [0, 1]]
    for q in (1, -1, 5):
        # O_q(E(x)) = 3/4 x + q/2, E(O_q(x)) = 3/4 x + q/4
        # (E O_q)^-1(y) = 4/3 (y - q/4) => composed on O_q E(x): x + (4/3)(q/2 - q/4) = x + q/3
        if Fraction(4, 3) * (Fraction(q, 2) - Fraction(q, 4)) != Fraction(q, 3):
            raise RuntimeError("Aff(1, Q) swap holonomy mismatch")

    # Lag-1 skew gyrator J[0,1] at L = 6
    j_vals = {}
    for q in (1, -1, 5):
        obs = {}
        for u0 in range(64):
            x, w, m_val = u0, [], 1
            for _ in range(6):
                r = x & 1
                w.append(r)
                if r:
                    x = (3 * x + q) // 2
                    m_val *= 3
                else:
                    x //= 2
            obs[tuple(w)] = (Fraction(u0, 64), Fraction(x, m_val))
        m0 = sum(v[0] for v in obs.values()) / 64
        m1 = sum(v[1] for v in obs.values()) / 64
        c_obs = {k_w: (v[0] - m0, v[1] - m1) for k_w, v in obs.items()}
        r01, r10 = Fraction(0), Fraction(0)
        for k_w, (x0, x1) in c_obs.items():
            for b in (0, 1):
                y0, y1 = c_obs[k_w[1:] + (b,)]
                r01 += y0 * x1 / 128
                r10 += y1 * x0 / 128
        j_vals[q] = (r01 - r10) / 2
    if j_vals[1] != Fraction(5707, 11943936) or j_vals[-1] != Fraction(-913, 5971968) or j_vals[5] != Fraction(12305, 3981312):
        raise RuntimeError(f"Lag-1 skew gyrator J mismatch: {j_vals}")

    # AOE ceiling-step pinning on (3^k, 2^m) == (3^k)^-1 mod 2^m
    for k in range(1, 6):
        m = (3 ** k).bit_length()
        w_val, m_val = 1 << m, 3 ** k

        def c_step(a: int) -> int:
            return -((-m_val * (a + 1)) // w_val) - (-((-m_val * a) // w_val))

        fwd = next(
            l_len for l_len in range(1, w_val + 2)
            if sum(
                1 for r in range(w_val)
                if tuple(c_step(r + d) for d in range(l_len)) == tuple(c_step(d) for d in range(l_len))
            ) == 1
        )
        bwd = next(
            l_len for l_len in range(1, w_val + 2)
            if sum(
                1 for r in range(w_val)
                if tuple(c_step(r + d) for d in range(-(l_len - 1), 1)) == tuple(c_step(d) for d in range(-(l_len - 1), 1))
            ) == 1
        )
        inv_m = pow(m_val, -1, w_val)
        if fwd != inv_m or bwd != w_val + 1 - inv_m:
            raise RuntimeError(f"AOE pinning mismatch at k={k}, m={m}: fwd={fwd}, bwd={bwd}, inv={inv_m}")


def verify_scene_inversion_plane() -> dict[str, int]:
    """Verify the 1-bit horizon window and H-coset scene inversion plane:
    1. 1-bit horizon window (-k/3, mu) has width < 2*mu on F_4..F_18 with 0 words in j_lock < k/3;
    2. Context-preserving nonsymmetric seam (~_q u = (W - q - u) mod W) across Extended Hamming
       cosets on I_8 and I_16 for 3x+1 (seam -1) and 3x+5 (seam -5).
    """
    # 1. Exact 1-bit horizon uniqueness & empty failure band on F_4..F_18 (1,750 words)
    horizon_checked = 0
    for k in range(2, 12):
        m, words = first_crossings(k)
        w_val, m_val = 1 << m, 3 ** k
        mu_val = w_val - m_val
        if 3 * mu_val <= k:
            raise RuntimeError(f"Four-Way Pinch 3*mu > k failed at k={k}")
        for w in words:
            _, _, c1, _ = word_inv(w)
            u1, v1, d1, _ = start_arrival_q(w, 1)
            d_res = (-c1 * pow(w_val, -1, mu_val)) % mu_val
            j_lock = (-d_res) % mu_val
            h_bit = ((c1 + m_val * u1) >> m) & 1
            if h_bit != (v1 & 1) or ((d1 + h_bit) & 1) != 1:
                raise RuntimeError("Law 7 1-bit horizon parity failed")
            if j_lock * 3 < k:
                raise RuntimeError(f"Unexpected word in failure band j_lock < k/3 on F_{m}")
            horizon_checked += 1

    # 2. Context-preserving seam (~_q u = (W - q - u) mod W) on I_8 and I_16
    out: dict[str, int] = {"horizon_1bit_F4_to_F18": horizon_checked}
    for L in (8, 16):
        W = 1 << L
        for q in (1, 5):
            c00_u = []
            tot_unc = 0
            for u0 in range(W):
                x, w_j, m_j, p, s, unc = u0, 1, 1, 0, 0, True
                for j in range(L):
                    r = x & 1
                    if r:
                        p ^= 1
                        s ^= j
                        m_j *= 3
                        x = (3 * x + q) // 2
                    else:
                        x //= 2
                    w_j <<= 1
                    if w_j > m_j:
                        unc = False
                        break
                if unc:
                    tot_unc += 1
                    if p == 0 and s == 0:
                        c00_u.append(u0)
            exp_tot = 19 if L == 8 else 2114
            exp_c00 = 1 if L == 8 else 61
            if tot_unc != exp_tot or len(c00_u) != exp_c00 or (W - q) not in c00_u:
                raise RuntimeError(f"H-coset I_{L} (q={q}) mismatch: tot={tot_unc}, c00={len(c00_u)}")
            # Own-scene seam check: C_(0,0) holds N+ == 0, N-_own == 1 past the digits
            hs = (2, 3, 4, 5) if L == 8 else (4, 6, 8, 10)
            for h in hs:
                lim = 1 << h
                cp = sum(1 for u in c00_u if u < lim)
                cn = sum(1 for u in c00_u if ((W - q - u) % W) < lim)
                if (cp, cn) != (0, 1):
                    raise RuntimeError(f"H-coset L={L} q={q} h={h} C_(0,0) own-seam expected (0,1), got {(cp,cn)}")
            out[f"I_{L}_q{q}_c00"] = len(c00_u)
    return out


def main() -> int:
    verify_seked_rwy_axioms()
    sw = verify_same_word_differential()
    dr = verify_dyadic_rungs_and_coset_congruences()
    verify_holonomy_gyrator_and_aoe()
    inv_plane = verify_scene_inversion_plane()
    print("PRCT SEKED/RWY DIFFERENTIAL CODIFICATION VERIFICATION: ALL CHECKS PASS")
    print(f"  Same-word F_4..F_16 checks : {sw['first_crossings_checked_F4_to_F16']} words (3x+5 fails seen: {sw['three_x_plus_5_failures_seen']})")
    print(f"  Dyadic rung coset checks   : L=8 ({dr['L8_cosets_verified']}), L=16 ({dr['L16_cosets_verified']}), L=7 q_sec ({dr['L7_qsec_cosets_verified']})")
    print(f"  H-coset inversion plane    : {inv_plane}")
    print("  Aff(1,Q) holonomy, Lag-1 gyrator J, AOE modular-inverse pinning: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
