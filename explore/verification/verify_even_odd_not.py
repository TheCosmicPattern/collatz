#!/usr/bin/env python3
"""Gate verifier (R24): the even offset, the odd offset and the NOT face in one frame.  Exact integers.

Raw: r_j = 2^j / 3^(k_j).  An even step adds r_j to it, an odd step removes r_j / 3.  With
    C_j = sum over odd steps i<j of 2^i 3^(k_j - k_(i+1))      (the face's offset:        x_j     = (3^k x_0 + C_j) / 2^j)
    Z_j = sum over even steps i<j of 2^i 3^(k_j - k_i)          (the NOT face's offset:    x_j + 1 = (3^k (x_0+1) + Z_j) / 2^j)
A6.  Z_j - C_j = 2^j - 3^(k_j) at EVERY time j: the word is uncrossed exactly while the odd offset exceeds the even
     offset, and the first crossing (the turn) is the first time the even offset overtakes it.
A7.  Blocks.  x odd: a = v_2(x+1) odd steps, then e = v_2 of the result, even steps.  With o = (x+1)/2^a,
     N = 3^a o, next block (a', o'):   N + (2^e - 1) = 2^(e+a') o'   -- so o' = ceil(N / 2^(e+a')), and the low bits of
     N are  0 1^(a') 0^(e-1) 1.  Negative starts -n, m = (n-1)/2^a:  N - (2^e - 1) = 2^(e+a') m'  -- floor, low bits
     1 0^(a') 1^(e) : the two's complement.  The faces differ by the one unit between ceiling and floor.
A8.  Per block the raw is multiplied by 2^(a+e) / 3^a.
Controls: swapping the roles of the two sums breaks A6; floor in place of ceiling breaks A7 on positives.
"""
def T(x): return (3 * x + 1) // 2 if x % 2 else x // 2
def v2(n):
    n = abs(n); c = 0
    assert n != 0
    while n % 2 == 0: n //= 2; c += 1
    return c

def A6(x0, n):
    x = x0; k = 0; C = 0; Z = 0; turned = None
    for j in range(n):
        if x % 2: C = 3 * C + (1 << j); Z = 3 * Z; k += 1
        else: Z = Z + (1 << j)
        x = T(x)
        assert (3 ** k * x0 + C) == x << (j + 1) and (3 ** k * (x0 + 1) + Z) == (x + 1) << (j + 1)
        assert Z - C == (1 << (j + 1)) - 3 ** k
        if turned is None and Z > C: turned = j + 1
        assert (turned is not None) or (1 << (j + 1)) < 3 ** k
    return C, Z, turned

def blocks(x0, nblocks):
    """positive odd x0: list of (a, e) and the exact block identities."""
    x = x0; out = []
    a = v2(x + 1); o = (x + 1) >> a
    for _ in range(nblocks):
        N = 3 ** a * o; w = N - 1; e = v2(w); x2 = w >> e; a2 = v2(x2 + 1); o2 = (x2 + 1) >> a2
        assert N + (1 << e) - 1 == o2 << (e + a2) and o2 == -(-N // (1 << (e + a2)))            # ceiling
        assert N % (1 << (e + a2 + 1)) == (((1 << a2) - 1) << e) + 1                            # 0 1^a' 0^(e-1) 1
        y = x
        for _ in range(a + e): y = T(y)
        assert y == x2
        out.append((a, e)); x, a, o = x2, a2, o2
    return out

def blocks_neg(n0, nblocks):
    n = n0; out = []
    a = v2(n - 1); m = (n - 1) >> a
    for _ in range(nblocks):
        N = 3 ** a * m; e = v2(N + 1); n2 = (N + 1) >> e
        if n2 == 1: break                                                                      # reached -1
        a2 = v2(n2 - 1)
        m2 = (n2 - 1) >> a2
        assert N - ((1 << e) - 1) == m2 << (e + a2) and m2 == N // (1 << (e + a2))              # floor
        assert N % (1 << (e + a2 + 1)) == (1 << (e + a2)) + (1 << e) - 1                        # 1 0^a' 1^e
        y = -n
        for _ in range(a + e): y = T(y)
        assert y == -n2
        out.append((a, e)); n, a, m = n2, a2, m2
    return out

def main():
    checked = 0
    for x0 in list(range(1, 3000)) + [27, 703, 63728127, 2 ** 61 - 1] + [-n for n in range(1, 400)]:
        A6(x0, 80); checked += 1
    C, Z, t = A6(27, 60); assert t == 59
    nb = 0
    for x0 in range(3, 4000, 2): nb += len(blocks(x0, 12))
    for n0 in range(3, 4000, 2): nb += len(blocks_neg(n0, 12))
    assert blocks_neg(5, 6) == [(2, 1)] * 6 and blocks_neg(17, 4) == [(4, 1), (3, 3)] * 2      # the cycles -5, -17
    # controls
    bad = 0
    try:
        x = 27; k = 0; C = Z = 0
        for j in range(10):
            if x % 2: Z = 3 * Z + (1 << j); C = 3 * C; k += 1                                  # roles swapped
            else: C += 1 << j
            x = T(x); assert Z - C == (1 << (j + 1)) - 3 ** k
    except AssertionError: bad += 1
    N = 3 ** 2 * 7; e = v2(N - 1); x2 = (N - 1) >> e; a2 = v2(x2 + 1)
    bad += (N // (1 << (e + a2))) != ((x2 + 1) >> a2)                                           # floor is wrong on positives
    assert bad == 2
    print(f"PASS  verify_even_odd_not: A6 on {checked} starts (turn of 27 at 59), A7/A8 on {nb} blocks of both signs, 2 controls trip")

if __name__ == "__main__":
    main()
