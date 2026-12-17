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

def signed_crossings():
    """Independent witnesses for Figure 1 and the arbitrary-width calculation."""
    from pathlib import Path
    from runpy import run_path
    from math import gcd
    demo = Path(__file__).resolve().parents[2]/"examples"/"worked_run_7.py"
    counts = run_path(str(demo))["crossings"]
    starts = run_path(str(demo))["starts_for_transfers"]
    from itertools import product
    def transfer(x):
        return x-T(x)
    # Independent orbit enumeration. Every first transfer of magnitude
    # at most 3 has its full preimage in [-7,6].
    observed = {}
    for u in range(-7,7):
        x, history = u, ()
        for _ in range(5):
            history += (transfer(x),)
            observed.setdefault(history,set()).add(u)
            x = T(x)
    for length in range(1,6):
        for word in product(range(-3,4),repeat=length):
            actual = starts(word)
            assert len(actual) == len(set(actual)) and set(actual) == observed.get(word,set())
            if length >= 3:
                assert bool(actual) == all(word[j:j+3] in observed for j in range(length-2))
    assert starts((5,-3)) == (10,) and starts((-3,1)) == (-6,)
    assert starts((5,-3,1)) == () and starts((5,-3,4)) == (10,)
    assert starts((5,-8)) == (-11,) and starts((5,-7)) == ()
    assert starts((0,)*80) == (0,-1)
    for x in range(-48,49):
        v = T(x)
        h = x-v
        assert h*2 == (~x if x%2 else x)
        assert transfer(v) == transfer(h)+(x%2)*(1-2*(h%2))*h
        assert starts((h,transfer(v))) == ((x,) if h else (0,-1))
        assert (~v)-(~x) == h
        assert (h==0) == (x in (-1,0))
        assert ((x^v)&1) == (h&1)
        for m in range(1,20):
            row = counts(x,v,m)
            assert sum(row) == -h
            assert all(row[t]-row[(t+1)%m] == (v%m==t)-(x%m==t) for t in range(m))
            assert (row[x%m]<0) == (v<x)
            assert ((sum(n&1 for n in row))&1) == (h&1)
            assert max(row)-min(row) == int(h%m != 0)
            if h%m:
                assert [t for t in range(m) if row[t]>row[t-1]] == [(x+1)%m]
            reverse = counts(~x,~v,m)
            negative = counts(-x,-v,m)
            assert all(reverse[-t] == negative[(1-t)%m] == -n for t,n in enumerate(row))
            for a in (2,3,8):
                fine = counts(x,v,a*m)
                assert row == tuple(sum(fine[t::m]) for t in range(m))
    # Generate levels directly, independently of division. Check competing rules.
    for p,q in ((3,1),(3,-1),(3,5),(3,7),(5,1)):
        for x in range(-22,23):
            v = (p*x+q)//2 if x%2 else x//2
            for m in range(1,18):
                direct = [0]*m
                for level in range(min(x,v)+1,max(x,v)+1):
                    direct[level%m] += 1 if v>x else -1
                assert tuple(direct) == counts(x,v,m)
                for n in (3,5,8):
                    common = counts(x,v,m*n//gcd(m,n))
                    assert counts(x,v,n) == tuple(sum(common[t::n]) for t in range(n))
    # The sum can cancel at every offset while individual events remain.
    assert counts(2,1,8)[2] == -1 and counts(1,2,8)[2] == 1
    assert counts(2,2,8) == counts(0,0,8) == (0,)*8
    assert (~T(7),T(~7)) == (-12,-4)
    assert counts(26,13,8) != counts(10,5,8)
    assert counts(26,13,8) == tuple(n-1 for n in counts(10,5,8))
    # Every word through length six. Compare full trajectories, including
    # shifts too small to hide, and lifts on both sides of zero.
    def path(x, length):
        xs = [x]
        for _ in range(length):
            xs.append(T(xs[-1]))
        return xs

    for length in range(1,7):
        w = 2**length
        words = set()
        for x in range(w):
            xs = path(x,length)
            word = tuple(v%2 for v in xs[:-1])
            words.add(word)
            mu = w-3**sum(word)
            for m in range(1,13):
                base = counts(x,xs[-1],m)
                for n in range(-2*m,2*m+1):
                    ys = path(x+w*n,length)
                    assert tuple(v%2 for v in ys[:-1]) == word
                    assert ((ys[0]-x)%m == (ys[-1]-xs[-1])%m == 0) == (n%m == 0)
                    if n%m:
                        continue
                    z = n//m
                    for j,(a,b) in enumerate(zip(xs,ys)):
                        assert b-a == m*z*2**(length-j)*3**sum(word[:j])
                    shift = counts(ys[0],ys[-1],m)
                    assert shift == tuple(v-mu*z for v in base)
                    for modulus in (2,4,8,16):
                        assert (base[0]-shift[0])*pow(mu,-1,modulus)%modulus == z%modulus
        assert len(words) == w
    # Exact rational double-angle values under scale exchange and stacking.
    from fractions import Fraction as F
    for length in range(1,14):
        for k in range(length+1):
            w,m = 1<<length,3**k
            a = F(w-m,w+m)
            sine,cosine = 2*a/(1+a*a),(1-a*a)/(1+a*a)
            assert (sine,cosine) == (F(w*w-m*m,w*w+m*m),F(2*w*m,w*w+m*m))
            assert sine**2+cosine**2 == 1 and cosine>0
            for p,q in ((2,1),(2,3),(m,w)):
                b = F(p-q,p+q)
                assert (a+b)/(1+a*b) == F(w*p-m*q,w*p+m*q)


def main():
    signed_crossings()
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
