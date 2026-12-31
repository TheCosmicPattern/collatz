#!/usr/bin/env python3
"""Gate verifier: the exact maximum of the offset, the exact failure ceiling, and the two completions of S.

A4 (termwise maximum).  In an uncrossed word the i-th odd step sits at j_i <= J_i := floor((i-1) log2 3)
    (since 2^(j_i) < 3^(i-1) for i >= 2 and j_1 = 0), with equality for all i on the staircase word.  Hence
        C_w <= Cmax(k) := sum_{i=1..k} 3^(k-i) 2^(J_i)
    for every uncrossed word and every first-crossing word with k odd steps, and a failure of (S) at a first
    crossing (L, k) from start p needs p * mu_L <= Cmax(k). The bound Cmax(k) <= k 3^(k-1) is strict for k > 1.
A5 (two completions).  For a periodic word of period (L, k) with 3^k > 2^L the series S = sum 2^(j_i)/3^i has real
    sum C/(3^k - 2^L) and the same 2-adic sum; the start is its negative.  Asserted on the cycles of -1, -5, -17.
Controls: Cmax(k) - 1 is exceeded (the bound is attained); J_i + 1 is not an admissible position.
"""
from fractions import Fraction

def J(i): return (3 ** (i - 1)).bit_length() - 1
def Cmax(k): return sum(3 ** (k - i) * (1 << J(i)) for i in range(1, k + 1))

def dp_max_C(L):
    best = {0: 0}
    for j in range(L):
        nb = {}
        for k, C in best.items():
            for b in (1, 0):
                k2 = k + b
                if (1 << (j + 1)) >= 3 ** k2: continue
                C2 = 3 * C + (1 << j) if b else C
                if C2 > nb.get(k2, -1): nb[k2] = C2
        best = nb
    return best

def T(x): return (3 * x + 1) // 2 if x % 2 else x // 2

def check_window(X, lower, upper):
    """Integer witness for the first length missed by the Proposition 8 bound."""
    i,j = lower
    p,q = upper
    if not (min(i,j,p,q)>0 and p*j-i*q==1):
        return False
    # Every fraction strictly between the neighbours has numerator
    # at least i+p. At or above p/q, log(t) >= (t-1)/t controls all k.
    if not (1<<i < 3**j and 3*X*((1<<p)-3**q) > q*(1<<p)):
        return False
    m,k = i+p,j+q
    M = 3**k
    return 0 < 3*X*((1<<m)-M) <= k*M


def check_full_offsets(L):
    """Sum offsets of actual parity words, then test the dual calculation."""
    totals = {}
    for word in range(1 << L):
        p = s = C = 0
        for j in range(L):
            if word & (1 << j):
                p ^= 1
                s ^= j
                C = 3*C + (1 << j)
        totals[p,s] = totals.get((p,s),0) + C
    size = (1 << L)//(2*L)
    assert len(totals) == 2*L
    for (p,s), value in totals.items():
        # Complementary characters contribute together. Constant characters
        # retain the sign even when all the other contributions cancel.
        balanced = sum((-1)**bin(b&s).count("1")*((b & -b)+2+2*(-1)**p)
                       for b in range(1,L))
        expected = size*(L*2**(L-2) + balanced*2**(L//2-2)) + (-1)**p*(size//2)
        assert value == expected
        if L >= 8:
            assert (value-(-1)**p*(size//2)) % (1 << L) == 0
    return totals


def first_at_27(x):
    """Return the ordered offset and signed gain only at a first crossing."""
    y, indices = x, []
    for i in range(27):
        if y % 2:
            indices.append(i)
            y = (3*y+5)//2
        else:
            y //= 2
        if 1 << (i+1) > 3**len(indices):
            if i != 26:
                return None
            assert len(indices) == 17
            offset = sum(3**(16-j)*(1 << pos) for j,pos in enumerate(indices))
            assert offset <= Cmax(17)
            assert (y-x)*(1 << 27) == 5*offset-((1 << 27)-3**17)*x
            return offset, y-x
    # Reaching step 27 without crossing is different from crossing there.
    return None


def check_punctures():
    # Remove the named coordinate and address each remaining bit relative
    # to that hole. The other six names need not occur in any fixed order.
    from functools import reduce
    from operator import xor
    for x in range(256):
        seats = [i for i in range(8) if x & (1 << i)]
        p,m = len(seats)%2,reduce(xor,seats,0)
        readings = [reduce(xor,(i^a for i in seats if i!=a),0) for a in range(8)]
        for a,sa in enumerate(readings):
            assert sa == m ^ (a*p)
            for b,sb in enumerate(readings):
                if a == b:
                    continue
                assert (sa != sb) == p and sa ^ (a*(sa != sb)) == m
                assert sa ^ sb ^ readings[a^b] == m


def prefix_scale(word, length):
    mult, offset = 1, 0
    for j in range(length):
        if word >> j & 1:
            mult *= 3
            offset = 3*offset + (1 << j)
    return mult, offset


def meeting_pairs(q, gap):
    """All signed pairs at this gap meeting on the first opposite step."""
    if type(q) is not int or type(gap) is not int or not gap or q%2 == 0:
        raise ValueError("require a nonzero gap and an odd offset")
    width = gap & -gap
    r = width.bit_length()-1
    for word in range(width):
        mult, offset = prefix_scale(word,r)
        if q*(width+2*offset)%mult:
            continue
        g = mult*(gap//width)
        left = (g-q)//2
        if left%2 == 0:
            left -= 2*g
        x, rem = divmod(width*left-q*offset,mult)
        assert not rem
        yield word, (x,x+gap)


def check_meetings():
    # Reverse both actual branches at the required gap. Keep a prefix
    # only if both lifts exist on the same word at every position.
    for q in (1,3,5,7,9,-5):
        step = lambda x: (3*x+q)//2 if x%2 else x//2
        for gap in (1,-1,2,6,256,-256,768):
            width = gap & -gap
            r = width.bit_length()-1
            result = dict(meeting_pairs(q,gap))
            expected = {}
            for word in range(width):
                g = (gap//width)*3**bin(word).count("1")
                for a in ((g-q)//2,(-3*g-q)//2):
                    b = a+g
                    if step(a) != step(b):
                        continue
                    for j in reversed(range(r)):
                        if word >> j & 1:
                            if (2*a-q)%3 or (2*b-q)%3:
                                break
                            a,b = (2*a-q)//3,(2*b-q)//3
                        else:
                            a,b = 2*a,2*b
                    else:
                        assert b-a == gap and word not in expected
                        expected[word] = (a,b)
            assert expected == result
    five, seven = (dict(meeting_pairs(q,256)) for q in (5,7))
    assert five.keys()==seven.keys() and len(five)==18
    assert [sum(min(pair)>0 for pair in pairs.values()) for pairs in (five,seven)] == [6,4]
    # Position zero is the first step. Identical prefix, different witnesses.
    assert five[127]==(123,379) and seven[127]==(-391,-135)
    for q,x,y,left,right in ((5,123,379,1639,1639),(7,121,377,545,4919)):
        for j in range(9):
            if j<8:
                assert x%2==y%2==int(j<7)
            x = (3*x+q)//2 if x%2 else x//2
            y = (3*y+q)//2 if y%2 else y//2
        assert (x,y)==(left,right)
    print("First disagreement: 18 prefixes, 6 and 4 positive pairs")


def main():
    check_meetings()
    check_punctures()
    # Word 10 has one odd and one even step. Both inequalities are
    # equalities. Every longer first crossing has an extra term of each kind.
    assert Cmax(1) == 1 and 2*Cmax(1)+(4-3) == 3
    assert check_full_offsets(4)[1,0] == 39 and 39 % 16 != (-1) % 16
    for length in (8,16):
        totals = check_full_offsets(length)
        assert totals[0,2] == totals[0,3] != totals[0,1]
    W, M = 1 << 27, 3**17
    assert 3**16 < W//2 < M < W < 3**18
    assert Cmax(17) == dp_max_C(26)[17] == 548440271
    limit = 5*(Cmax(17)+W)//(W-M)
    assert 5*Cmax(17)//(W-M) == 540 and limit == 672
    rows = {x:r for x in range(1,limit+1) if (r := first_at_27(x)) is not None}
    assert rows == {99:(368971243,10), 187:(189900931,0),
                    347:(352383011,0), 379:(250661699,-5)}
    for x,(offset,gain) in rows.items():
        assert first_at_27(x+W) == (offset, gain-(W-M))
    # Count and endpoint alone would add a false return at 374.
    # A different predecessor, 123, has not even crossed yet at 27.
    # Solve the prefix affine equation for every parity word. This
    # compares the inverse tree with all starts reaching the cut.
    parents = set()
    for word in range(1<<9):
        mult, offset = prefix_scale(word,9)
        x, rem = divmod((1639 << 9)-5*offset,mult)
        if not rem and x>0:
            parents.add(x)
    assert len(parents)==36 and sum(x%2==0 for x in parents)==26
    assert {x for x in parents if x%4==3}=={123,379}
    assert 31119 not in parents and 31119%12==123%12
    for start in parents | {31119}:
        first = {123:298,379:27,31119:4}.get(start,1+start%2)
        x, k, crossing = start, 0, None
        for j in range(1,max(27,first)+1):
            k += x%2
            x = (3*x+5)//2 if x%2 else x//2
            if crossing is None and 2**j > 3**k:
                crossing = j
            if j == 9:
                assert x == (1639 if start in parents else 4927)
            if j == 27:
                assert x == 374
                if start in (374,379,123):
                    assert k == (18 if start==123 else 17)
        assert crossing == first and (first_at_27(start) is not None) == (first == 27)
    print("At first crossing 27, all gains of at least -5:", rows)
    for X,lo,hi in ((1<<29,(50508,31867),(24727,15601)),
                    (1<<40,(16785921,10590737),(301994,190537))):
        assert check_window(X,lo,hi)
        assert not check_window(X,hi,lo)
        # Same mediant as a rational value, wrong first length.
        assert not check_window(X,tuple(2*n for n in lo),tuple(2*n for n in hi))
        print("First length outside the descent bound:", X, lo[0]+hi[0])
    for i in range(2, 200):
        assert (1 << J(i)) < 3 ** (i - 1) < (1 << (J(i) + 1))                 # J_i is the last admissible position
    for L in range(2, 64):
        for k, C in dp_max_C(L).items():
            assert C <= Cmax(k) and Cmax(k) < k * 3 ** (k - 1) + (k == 1), (L, k)
    attained = 0
    for k in range(1, 36):
        C = dp_max_C(J(k + 1))[k]
        assert C == Cmax(k) and C > Cmax(k) - 1                               # control: the bound minus one fails
        attained += 1
    # ceiling at each start's own first crossing, odd starts below 2 * 10^5; undecided starts checked directly
    undecided = []
    for p in range(3, 200001, 2):
        x = p; k = 0; j = 0
        while True:
            k += x & 1; x = T(x); j += 1
            if (1 << j) > 3 ** k: break
        if p * ((1 << j) - 3 ** k) <= Cmax(k):
            undecided.append(p); assert x < p
    assert undecided == [27, 47, 63], undecided
    # Substantial crossing: use the actual carry accumulated before the first ratio >= 2.
    checked = 0
    for q in (1, 3, 5):
        for n in range(1, 257):
            x, k, M, C, crossed, descended = n, 0, 1, 0, False, False
            for j in range(1, 11):
                if x & 1:
                    k += 1
                    M *= 3
                    C = 3*C + (1 << (j-1))
                    x = (3*x + q)//2
                else:
                    x //= 2
                W = 1 << j
                assert W*x == M*n + q*C
                descended |= x < n
                if not crossed and W >= 2*M:
                    crossed = True
                    assert k == 0 or 3*C < 2*k*M
                    if 3*n >= 2*q*k:
                        assert x < n
                if not descended:
                    assert W*n**k <= (3*n+q)**k
                checked += 1
    # Count the complete word scene, not separately chosen prefix starts.
    for L in range(1, 11):
        W = 1 << L
        V = 0
        for word in range(W):
            M = 1
            for j in range(1, L+1):
                if word >> (j-1) & 1:
                    M *= 3
                if 1 << j >= 2*M:
                    break
            else:
                V += 1
        assert 8 * V**5 * 3456**L <= 27 * W**5 * 3125**L
        for q in (1, 3, 5):
            B = 2*W+7
            surviving = 0
            for n in range(1, B+1):
                x = n
                for _ in range(L):
                    x = (3*x+q)//2 if x & 1 else x//2
                    if x < n:
                        break
                else:
                    surviving += 1
            assert surviving <= (2*q*L)//3 + ((B+W-1)//W)*V
    print(f"PASS substantial-crossing ceiling and every-prefix constraint ({checked} exact prefixes)")
    # A5: periodic words with 3^k > 2^L
    for n in (1, 5, 17):
        x = -n; C = 0; k = 0; L = 0
        while True:
            if x % 2: C = 3 * C + (1 << L); k += 1
            x = T(x); L += 1
            if x == -n: break
        assert 3 ** k > (1 << L)
        assert Fraction(C, 3 ** k - (1 << L)) == n                            # real sum of the geometric series
        M = 1 << 200
        assert (C * pow(3 ** k - (1 << L), -1, M)) % M == n % M               # the same value 2-adically
        assert (-n) % M == (-C * pow(3 ** k - (1 << L), -1, M)) % M           # start = minus the sum
    print(f"PASS  verify_exact_ceiling: A4 termwise maximum (attained for {attained} k; ceiling undecided only at "
          f"27, 47, 63 below 200001), A5 two completions on -1, -5, -17")

if __name__ == "__main__":
    main()
