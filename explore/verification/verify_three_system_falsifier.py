#!/usr/bin/env python3
"""
Test a proposed first-crossing predicate on finite lists of exact trajectories.

The default positive 3x+1 list starts with odd integers 3 through 1001 and
adds HARD_3X1_POS. The negative list uses odd starts -3 through -301 under
that same q=1 rule. Both lists retain crossings with at least two odd steps.
The altered-rule controls are the 13 starts in FAIL_3X5 and the q=7 return
5, 11, 20, 10, 5. The verdict describes these supplied occurrences.
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Callable, List, Optional, Tuple


FAIL_3X5 = [3, 7, 11, 19, 23, 71, 99, 103, 123, 171, 187, 259, 347]
HARD_3X1_POS = [3, 5, 7, 9, 11, 15, 27, 31, 47, 63, 71, 97, 703, 27375, 217740015]


@dataclass(frozen=True)
class CrossingCtx:
    q: int
    x0: int
    m: int
    k: int
    n: int
    W: int
    M: int
    mu: int
    C: int
    Z: int
    u1: int          # least nonnegative start of word r in 3x+1 (q=1)
    v1: int          # arrival of u1 in 3x+1
    Delta1: int      # u1 - v1
    u: int           # supplied start x0; u1 is the canonical q=1 start
    v: int           # arrival x_m
    Delta: int       # x0 - x_m
    Delta_bar: int   # mu - Delta
    E: int           # (C * W^{-1}) mod mu  (for mu > 0)
    g_res: int       # E - C // W
    kappa_q: int     # floor(q * u1 / W)
    c0: int          # floor(Delta_bar / mu)  (0 iff Delta >= 1 for Delta <= mu)
    r: Tuple[int, ...]
    h: Tuple[int, ...]   # horizon parity h_j = v_j mod 2 (at u1)
    orbit: Tuple[int, ...]
    runs: Tuple[Tuple[int, int], ...]  # ((a_1, e_1), ..., (a_B, e_B))
    B: int
    z1_cuts: Tuple[int, ...]           # zero-carry interior cuts d: u < 2^d and v < 3^{k-k_d}


def compute_word_invariants(r: Tuple[int, ...]) -> Tuple[int, int, int, int, int, int, int, int, int, int]:
    m = len(r)
    k = sum(r)
    W = 1 << m
    M = 3 ** k
    mu = W - M
    C = 0
    Z = 0
    rem_odd = k
    for j, bit in enumerate(r):
        if bit == 1:
            rem_odd -= 1
            C += (1 << j) * (3 ** rem_odd)
        else:
            Z += (1 << j) * (3 ** rem_odd)
    assert Z - C == mu, f"Z-C != mu: {Z}-{C} != {mu}"
    u1 = (-C * pow(M, -1, W)) % W
    v1 = (M * u1 + C) // W
    Delta1 = u1 - v1
    assert W * Delta1 == mu * u1 - C
    return m, k, W, M, mu, C, Z, u1, v1, Delta1


def parse_runs(r: Tuple[int, ...]) -> Tuple[Tuple[int, int], ...]:
    runs: List[Tuple[int, int]] = []
    i = 0
    m = len(r)
    while i < m:
        a = 0
        while i < m and r[i] == 1:
            a += 1
            i += 1
        e = 0
        while i < m and r[i] == 0:
            e += 1
            i += 1
        if a > 0 or e > 0:
            runs.append((a, e))
    return tuple(runs)


def first_crossing(x0: int, q: int = 1, max_steps: int = 5000) -> Optional[CrossingCtx]:
    """Compute exact first crossing (2^m > 3^k) of x0 under T_q."""
    x = x0
    r_list: List[int] = []
    orb: List[int] = [x]
    k = 0
    W = 1
    M = 1
    for step in range(1, max_steps + 1):
        bit = x & 1
        r_list.append(bit)
        if bit:
            x = (3 * x + q) // 2
            k += 1
            M *= 3
        else:
            x //= 2
        W <<= 1
        orb.append(x)
        if W > M:
            break
    else:
        return None

    r = tuple(r_list)
    m, k, W, M, mu, C, Z, u1, v1, Delta1 = compute_word_invariants(r)
    assert W * orb[-1] == M * x0 + q * C
    v = orb[-1]
    Delta = x0 - v
    Delta_bar = mu - Delta
    E = (C * pow(W, -1, mu)) % mu if mu > 1 else 0
    g_res = E - (C // W)
    kappa_q = (q * u1) // W if q > 0 else -((-q * u1 + W - 1) // W)
    c0 = Delta_bar // mu if mu > 0 else -1

    # Horizon word h_j = v_j mod 2 along u1 (q=1 least start)
    h_list: List[int] = []
    xu = u1
    for j in range(m):
        if xu & 1:
            xu = (3 * xu + 1) // 2
        else:
            xu //= 2
        h_list.append(xu & 1)

    # Zero-carry interior cuts d in 1..m-1: x0 < 2^d and v < 3^{k - k_d} (for x0 >= 0)
    z1: List[int] = []
    if x0 >= 0 and v >= 0:
        kd = 0
        for d in range(1, m):
            kd += r[d - 1]
            if x0 < (1 << d) and v < (3 ** (k - kd)):
                z1.append(d)

    runs = parse_runs(r)
    return CrossingCtx(
        q=q, x0=x0, m=m, k=k, n=m - k, W=W, M=M, mu=mu, C=C, Z=Z,
        u1=u1, v1=v1, Delta1=Delta1, u=x0, v=v, Delta=Delta, Delta_bar=Delta_bar,
        E=E, g_res=g_res, kappa_q=kappa_q, c0=c0, r=r, h=tuple(h_list),
        orbit=tuple(orb), runs=runs, B=len(runs), z1_cuts=tuple(z1)
    )


def build_standard_corpus(pos_max: int = 1001, neg_max: int = 301):
    pos_list: List[CrossingCtx] = []
    seen_pos = set()
    for x in list(range(3, pos_max + 1, 2)) + HARD_3X1_POS:
        if x in seen_pos:
            continue
        seen_pos.add(x)
        ctx = first_crossing(x, q=1)
        if ctx is not None and ctx.k >= 2:
            pos_list.append(ctx)

    neg_list: List[CrossingCtx] = []
    for x in range(3, neg_max + 1, 2):
        # Negative start -x in 3x+1 is equivalent to +x in 3x-1
        ctx = first_crossing(-x, q=1)
        if ctx is not None and ctx.k >= 2:
            neg_list.append(ctx)

    f5_list: List[CrossingCtx] = []
    for x in FAIL_3X5:
        ctx = first_crossing(x, q=5)
        assert ctx is not None and ctx.Delta <= 0, f"3x+5 witness {x} failed to be a failure!"
        f5_list.append(ctx)

    f7_ctx = first_crossing(5, q=7)
    assert f7_ctx is not None and f7_ctx.Delta <= 0
    return pos_list, neg_list, f5_list, [f7_ctx]


def run_gate(
    name: str,
    pred: Callable[[CrossingCtx], bool],
    pos_list: List[CrossingCtx],
    neg_list: List[CrossingCtx],
    f5_list: List[CrossingCtx],
    f7_list: List[CrossingCtx],
) -> str:
    pos_fail = [c for c in pos_list if not pred(c)]
    neg_fail = [c for c in neg_list if not pred(c)]
    f5_missed = [c for c in f5_list if pred(c)]
    caught5 = len(f5_list) - len(f5_missed)
    caught7 = sum(not pred(c) for c in f7_list)

    if pos_fail:
        w = pos_fail[0]
        label = f"FALSIFIED on 3x+1 POS (witness x0={w.x0}, m={w.m}, k={w.k}, Delta={w.Delta})"
    elif not pos_list or not (f5_list or f7_list):
        label = "INSUFFICIENT (need a positive crossing and an altered-rule control)"
    elif caught5:
        label = "GATED-PASS (CLASS-1 on the supplied 3x+5 controls)"
    elif caught7:
        label = "SEPARATES 3x+7"
    else:
        label = "CLASS-0 (passes every supplied altered-rule control)"
    verdict = (
        f"{label}; 3x+1 POS holds on {len(pos_list)-len(pos_fail)}/{len(pos_list)}; "
        f"catches {caught5}/{len(f5_list)} 3x+5 failures, {caught7}/{len(f7_list)} 3x+7; "
        f"3x+1 NEG holds on {len(neg_list)-len(neg_fail)}/{len(neg_list)}"
    )
    print(f"[GATE 1->2] {name}")
    print(f"   Verdict: {verdict}")
    if f5_missed and not pos_fail:
        print(f"   3x+5 uncaught ({len(f5_missed)}): {[c.x0 for c in f5_missed]}")
    return verdict


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("This verifier uses assertions. Run without -O.")
    pos, neg, f5, f7 = build_standard_corpus()
    print(f"Corpus loaded: {len(pos)} 3x+1 POS, {len(neg)} 3x+1 NEG, {len(f5)} 3x+5 failures, {len(f7)} 3x+7.")
    # Sanity checks:
    # 1) Known Class-0 predicate: mu >= 2^{m-k}
    v0 = run_gate("Canary Class-0 (mu >= 2^{m-k})", lambda c: c.mu >= (1 << c.n), pos, neg, f5, f7)
    assert v0.startswith("CLASS-0"), v0
    excluded_return = (5, 11, 20, 10, 5)
    only7 = run_gate("Exclude this q=7 return", lambda c: c.orbit != excluded_return, pos, neg, f5[:2], f7)
    assert only7.startswith("SEPARATES 3x+7") and "catches 0/2 3x+5 failures, 1/1 3x+7" in only7
    assert run_gate("No controls supplied", lambda c: True, pos[:1], [], [], []).startswith("INSUFFICIENT")
    # 2) Known Class-1 exact separator: kappa_q == 0 (zero winding)
    v1 = run_gate("Canary Class-1 (kappa_q == 0)", lambda c: c.kappa_q == 0, pos, neg, f5, f7)
    assert v1.startswith("GATED-PASS") and "catches 13/13" in v1, v1
    # 3) Known Class-1 exact criterion: Delta >= 1
    v2 = run_gate("Canary Exact (Delta >= 1)", lambda c: c.Delta >= 1, pos, neg, f5, f7)
    assert v2.startswith("GATED-PASS") and "catches 13/13" in v2, v2
    # 4) Verify Z1 interior cardinality on 3x+1 POS vs 3x+5 failures
    print(f"   3x+5 |Z1| values: {[(c.x0, len(c.z1_cuts)) for c in f5]}")
    # Two readings of the zero-carry window on the 13 3x+5 failures (asserted; either can fail):
    #  (a) on the failure's OWN orbit (x0, v) the window is large -- a small start with a carry-free interior is
    #      not special to 3x+1;  (b) at the word's q = 1 least start u1 it is empty -- the winding kappa_q >= 1.
    def _z1_at(c, u, v):
        out, kd = 0, 0
        for d in range(1, c.m):
            kd += c.r[d - 1]
            out += (u < (1 << d)) and (v < 3 ** (c.k - kd))
        return out
    w = next(c for c in f5 if c.x0 == 123)
    assert (w.m, len(w.z1_cuts), w.Delta <= 0) == (298, 282, True), (w.m, len(w.z1_cuts), w.Delta)
    assert sum(1 for c in f5 if c.z1_cuts) == 9 and len(f5) == 13
    assert all(_z1_at(c, c.u1, c.v1) == 0 and c.kappa_q >= 1 for c in f5)
    assert all(_z1_at(c, c.u, c.v) == len(c.z1_cuts) for c in f5)
    print("   counter-witness: 3x+5 at x0 = 123 fails (m = 298) with a zero-carry window on 282 of its 297 cuts; "
          "at the word's q=1 start the window is empty on all 13 (kappa_q >= 1)")
    print(f"   3x+1 hard |Z1|/m: {[(c.x0, len(c.z1_cuts), c.m) for c in pos if c.x0 in (27, 47, 63, 703, 27375, 217740015)]}")
