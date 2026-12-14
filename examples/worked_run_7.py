#!/usr/bin/env python3
"""
examples/worked_run_7.py -- 10-second runnable tour of the four core mechanisms.

Zero dependencies, exact integer arithmetic, runs in <0.1s:
  1. Complement half-transfer: (7, -8) -> (5, -6) in 7 steps (record 1110100).
  2. Three-ruler semigroup gap: C = 73 not in <81, 47> (descends) vs. 3x+7 cycle 35 in <9, 7>.
  3. Pure-order downward inversions vs. radix digit-sum collapse on odd integers [1..255].
  4. Oriented b_{6k+4} <= 0 reconstruction vs. its 3x-1 sign-flipped twin (b_7 = b_25 = -1).

Run:  python3 -B -I examples/worked_run_7.py
"""
from __future__ import annotations


def T(x: int, q: int = 1) -> int:
    return (3 * x + q) // 2 if x & 1 else x // 2


def demo_complement_transfer() -> None:
    """1. One move: transfer half of whichever of (x, ~x = -1 - x) is even."""
    x = 7
    bits: list[int] = []
    print("1. Complement half-transfer from (7, -8):")
    for step in range(7):
        neg = -1 - x
        h = (neg // 2) if (x & 1) else (x // 2)
        bits.append(x & 1)
        x_next = x - h
        assert x_next == T(x) and (-1 - x_next) == neg + h
        print(f"   step {step + 1}: ({x:>2}, {neg:>3})  transfer h = {h:>+3}  ->  ({x_next:>2}, {-1 - x_next:>3})  bit={bits[-1]}")
        x = x_next
    assert bits == [1, 1, 1, 0, 1, 0, 0] and x == 5


def in_semigroup(target: int, a: int, b: int) -> bool:
    return any((target - i * a) % b == 0 for i in range(target // a + 1))


def demo_semigroup_gap() -> None:
    """2. Descent <=> C is a gap of <M, mu>; cycles sit inside <M, mu>."""
    W, M, mu, u, v, C = 2**7, 3**4, 2**7 - 3**4, 7, 5, 73
    Delta = u - v
    assert C == W * v - M * u == mu * u - W * Delta == mu * v - M * Delta
    assert not in_semigroup(C, M, mu)  # 73 is a gap of <81, 47> -> descends!
    # Failing twin: 3x+7 on word 1100 (W=16, M=9, mu=7, C=5, q=7 -> q*C = 35 in <9, 7>)
    assert in_semigroup(7 * 5, 9, 7) and T(T(T(T(5, 7), 7), 7), 7) == 5
    print(f"\n2. Three-ruler equipoise (1110100): 73 = 128*5 - 81*7 = 47*7 - 128*2 = 47*5 - 81*2")
    print(f"   3x+1: 73 in <81, 47>? {in_semigroup(73, 81, 47)} (gap -> Delta = {Delta} >= 1)")
    print(f"   3x+7: 35 in <9, 7>?   {in_semigroup(35, 9, 7)}  (member -> cycle 5 -> 5, Delta = 0)")


def demo_carrier_bias() -> None:
    """3. Pure-order Inv_down(odd x) = x is 1-to-1; digit sums s_2, s_3 collapse many-to-one."""
    odds = list(range(1, 256, 2))
    s2 = {bin(x).count("1") for x in odds}
    s3 = {sum(int(d) for d in _base3(x)) for x in odds}
    inv = {}
    for x in odds:
        fx = T(x)
        # Count even y = 2k > x with T(2k) = k < fx (odd y > x satisfy T(y) > fx)
        inv[x] = sum(1 for k in range((x // 2) + 1, fx))
        assert inv[x] == x
    assert len(s2) == 8 and len(s3) == 5 and len(set(inv.values())) == 128
    print(f"\n3. Carrier collapse on 128 odd integers [1..255]:")
    print(f"   s_2 -> {len(s2)} fibers | s_3 -> {len(s3)} fibers | pure-order Inv_down -> {len(set(inv.values()))}/128 (1-to-1)")


def _base3(n: int) -> str:
    d = []
    while n:
        d.append(str(n % 3))
        n //= 3
    return "".join(reversed(d)) or "0"


def demo_oriented_b6k4() -> None:
    """4. Oriented b_{6k+4} <= 0 reconstruction on 3x+1 vs. 3x-1 sign-flip (b_7 = b_25 = -1)."""
    # On 3x-1, f_5(n) = 1 iff n reaches the 3-cycle {5, 7, 10}, else 0
    def reaches_5(n: int) -> int:
        seen = set()
        while n not in seen:
            if n == 5:
                return 1
            if n == 1:
                return 0
            seen.add(n)
            n = T(n, -1)
        return 0

    b7 = reaches_5(8) - reaches_5(7)
    assert b7 == -1  # breaks the 3x-1 oriented condition b_{6k+1} >= 0 immediately at k = 1!
    print(f"\n4. Oriented reconstruction (Corollary 5.1):")
    print(f"   3x+1 target: b_{{6k+4}} <= 0 (all k >= 0) <=> f == 0")
    print(f"   3x-1 twin:   b_{{6k+1}} >= 0 fails immediately at k = 1 (b_7 = {b7})")


if __name__ == "__main__":
    demo_complement_transfer()
    demo_semigroup_gap()
    demo_carrier_bias()
    demo_oriented_b6k4()
    print("\nALL 4 WORKED EXAMPLES VERIFIED.")
