#!/usr/bin/env python3
"""
explore/verification/joint_equipoise_scene.py -- finite-scene fibre calculator (regression fixture).

WHAT THIS IS (PROOF_METHOD_PRECEDENCE.rules, Rules 2, 4, 8f, 10)
  A fixture that, for a finite list of sources K, typed readers O_i : K -> Y_i and a target t,
  returns the joint fibres, the mixed pairs, the WITHOUT ablation, and for every reader its
  scoped NOT and off-diagonal N'T.  Every number it prints is a MEASUREMENT on K.  It enumerates
  sources, so it can refute a proposed universal statement on K and it can transcribe a proved
  one; it cannot establish one.  ("a stored finite array decides none of the others ... none
  implements the infinite case" -- ~/Desktop/entries/relation/AGENTS.md.)

TYPED RETURNS (same source: "The displayed NOT row, a Boolean output complement, this scoped NOT,
and N'T are different typed returns.")
  reader value   O(x)
  scoped NOT     for an attained value v:  K \ F(v)                 -> scoped_not_nt()
  N'T            for an attained value v:  (F(v) x F(v)) \ Delta    -> scoped_not_nt()
  NEG            the reader pulled back along V : x -> -1 - x  (a different reader, O o V)
  A Boolean output complement 1 - O has Eq(1 - O) = Eq(O): it is not a reader and is never built.

THE TEN NATIVE MOVES (operator, 2026-11-22: forward odd/even, backward odd/even, null both ways,
outward-in over/under, inward-out over/under) are supplied by native_move_readers() as ten typed
status readers plus their ten V-pullbacks.  No reader mixes in a hand-picked modulus or bucket.

EVERY ZERO IS LOGGED WITH ITS KERNEL: audit_zero_kernel_and_null() reports, for joint_mixed == 0,
the minimal separating reader subsets, which of them are injective on K (an identity kernel: the
zero cannot fail), and a label-permutation null.

Standalone, exact integers:  python3 -B -I explore/verification/joint_equipoise_scene.py
"""
from __future__ import annotations
from dataclasses import dataclass
from itertools import combinations
import random
from typing import Any, Callable, Dict, Hashable, List, Sequence, Tuple

MIN_METHODS = 5


@dataclass(frozen=True)
class ReaderChannel:
    name: str
    method_tag: str
    fn: Callable[[Any], Hashable]


@dataclass(frozen=True)
class JointEquipoiseReport:
    n_sources: int
    n_channels: int
    channel_names: Tuple[str, ...]
    single_channel_mixed: Dict[str, int]
    pairwise_min_mixed: int
    joint_mixed: int
    determined_fibers: int
    ambiguous_fibers: int
    without_ablation_mixed: Dict[str, int]
    not_nt_summary: Dict[str, Tuple[int, int]]


def _count_mixed_pairs(keys: Sequence[Hashable], targets: Sequence[Hashable]) -> int:
    """Count unordered source pairs (a, b) with keys[a] == keys[b] and targets[a] != targets[b]."""
    buckets: Dict[Hashable, Dict[Hashable, int]] = {}
    for k, t in zip(keys, targets):
        d = buckets.setdefault(k, {})
        d[t] = d.get(t, 0) + 1
    mixed = 0
    for d in buckets.values():
        tot = sum(d.values())
        mixed += (tot * tot - sum(c * c for c in d.values())) // 2
    return mixed


def evaluate_joint_equipoise(
    sources: Sequence[Any],
    channels: Sequence[ReaderChannel],
    target_fn: Callable[[Any], Hashable],
    min_methods: int = MIN_METHODS,
) -> JointEquipoiseReport:
    """
    Evaluate >= 5 typed method/reader channels SIMULTANEOUSLY on a common test carrier K.
    Raises ValueError if fewer than `min_methods` distinct channels are supplied.
    Strictly subordinate to unbounded structural proof (rapid falsifier / oracle only).
    """
    if len(channels) < min_methods:
        raise ValueError(
            f"MONO/LOW-ARITY EXECUTION BLOCKED: supplied {len(channels)} channel(s), "
            f"but simultaneous equipoise requires at least {min_methods} distinct channels."
        )
    names = [ch.name for ch in channels]
    if len(set(names)) != len(names):
        raise ValueError("Channel names must be distinct.")

    n = len(sources)
    targets = [target_fn(x) for x in sources]
    per_ch_vals: List[List[Hashable]] = [[ch.fn(x) for x in sources] for ch in channels]

    single_mixed: Dict[str, int] = {}
    not_nt: Dict[str, Tuple[int, int]] = {}
    for ch, vals in zip(channels, per_ch_vals):
        single_mixed[ch.name] = _count_mixed_pairs(vals, targets)
        fiber_sizes: Dict[Hashable, int] = {}
        for v in vals:
            fiber_sizes[v] = fiber_sizes.get(v, 0) + 1
        nt_pairs = sum(sz * (sz - 1) for sz in fiber_sizes.values())
        not_pairs = sum(sz * (n - sz) for sz in fiber_sizes.values())
        not_nt[ch.name] = (not_pairs, nt_pairs)

    pair_min = n * n
    k = len(channels)
    for i in range(k):
        for j in range(i + 1, k):
            pk = [(per_ch_vals[i][idx], per_ch_vals[j][idx]) for idx in range(n)]
            pm = _count_mixed_pairs(pk, targets)
            if pm < pair_min:
                pair_min = pm

    joint_keys = [tuple(per_ch_vals[c][idx] for c in range(k)) for idx in range(n)]
    joint_mixed = _count_mixed_pairs(joint_keys, targets)
    joint_fibers: Dict[Tuple, set] = {}
    for jk, t in zip(joint_keys, targets):
        joint_fibers.setdefault(jk, set()).add(t)
    det_fibers = sum(1 for ts in joint_fibers.values() if len(ts) == 1)
    amb_fibers = sum(1 for ts in joint_fibers.values() if len(ts) > 1)

    without_mixed: Dict[str, int] = {}
    for i, ch in enumerate(channels):
        sub_keys = [
            tuple(per_ch_vals[c][idx] for c in range(k) if c != i)
            for idx in range(n)
        ]
        without_mixed[ch.name] = _count_mixed_pairs(sub_keys, targets)

    return JointEquipoiseReport(
        n_sources=n,
        n_channels=k,
        channel_names=tuple(names),
        single_channel_mixed=single_mixed,
        pairwise_min_mixed=pair_min,
        joint_mixed=joint_mixed,
        determined_fibers=det_fibers,
        ambiguous_fibers=amb_fibers,
        without_ablation_mixed=without_mixed,
        not_nt_summary=not_nt,
    )


def witnessed_nonclosure(
    transitions: Sequence[Tuple[Any, Any, Any]],
    in_L: Callable[[Any], bool],
    in_L_prime: Callable[[Any], bool],
) -> List[Tuple[Any, Any, Any]]:
    """Exact witnessed nonclosure record NC_T(L, L') = {(tau, x, y) : x in L and y not in L'}."""
    return [(tau, x, y) for (tau, x, y) in transitions if in_L(x) and not in_L_prime(y)]


def role_loss_gain(
    transitions: Sequence[Tuple[Any, Any, Any]],
    role_fn: Callable[[Any], Hashable],
) -> Tuple[int, int]:
    """Count witnessed Loss_j and Gain_j ordered pairs of transitions for one role."""
    vals = [(role_fn(x), role_fn(y)) for (_, x, y) in transitions]
    loss = 0
    gain = 0
    m = len(vals)
    for i in range(m):
        si, ti = vals[i]
        for j in range(m):
            sj, tj = vals[j]
            if si != sj and ti == tj:
                loss += 1
            if si == sj and ti != tj:
                gain += 1
    return loss, gain


def scoped_not_nt(sources: Sequence[Any], reader: Callable[[Any], Hashable]) -> Dict[Hashable, Tuple[int, int]]:
    """For each attained value v of `reader` on K: (|K \\ F(v)|, |(F(v) x F(v)) \\ Delta|).
    These are the two typed returns NOT and N'T; they are functions of the value, not new readers."""
    n = len(sources)
    size: Dict[Hashable, int] = {}
    for x in sources:
        v = reader(x)
        size[v] = size.get(v, 0) + 1
    return {v: (n - s, s * (s - 1)) for v, s in size.items()}


def native_move_readers() -> List[ReaderChannel]:
    """
    Ten native moves as typed status readers on a situated state s = (x, q, mu, c_num, c_den),
    c = c_num / c_den the barycenter (c_den > 0), plus the same ten read on the complement face
    V(x) = -1 - x with barycenter -1 - c.  20 readers.  Values are statuses fixed by the arithmetic
    itself: parity, the residue that decides a backward odd step, the sign of the mass, the side
    of the barycenter.  Nothing here is a threshold chosen by hand.
    """
    def T(x, q):
        return (3 * x + q) // 2 if x & 1 else x // 2

    def face(s, neg):
        x, q, mu, cn, cd = s
        return (-1 - x, q, mu, -cn - cd, cd) if neg else s

    def o_plus(s):   # forward odd step available
        return "attained" if s[0] & 1 else "NA"

    def e_plus(s):   # forward even step available
        return "NA" if s[0] & 1 else "attained"

    def o_minus(s):  # backward odd step: p = (2y - q)/3 is an integer (then automatically odd)
        return ("attained",) if (2 * s[0] - s[1]) % 3 == 0 else ("NA", (2 * s[0] - s[1]) % 3)

    def e_minus(s):  # backward even step 2y: available at every integer
        return "attained"

    def n_plus(s):   # one-step fixed point
        return "fixed" if T(s[0], s[1]) == s[0] else ("moves", 1 if T(s[0], s[1]) > s[0] else -1)

    def n_minus(s):  # start on the barycenter of its run: the cycle condition mu*x = C
        return "on-barycenter" if s[0] * s[4] == s[3] else "off"

    def oi_over(s):  # outward-in, over: strictly above the barycenter
        return "over" if s[0] * s[4] > s[3] else "not-over"

    def oi_under(s): # outward-in, under: strictly below the barycenter
        return "under" if s[0] * s[4] < s[3] else "not-under"

    def io_over(s):  # inward-out, over: prefix still expanding (negative mass)
        return "expanding" if s[2] < 0 else "not-expanding"

    def io_under(s): # inward-out, under: positive mass
        return "contracting" if s[2] > 0 else "not-contracting"

    moves = [("O+", o_plus), ("E+", e_plus), ("O-", o_minus), ("E-", e_minus), ("N+", n_plus),
             ("N-", n_minus), ("OI>", oi_over), ("OI<", oi_under), ("IO>", io_over), ("IO<", io_under)]
    out: List[ReaderChannel] = []
    for name, fn in moves:
        out.append(ReaderChannel(f"{name}", "native-move", fn))
        out.append(ReaderChannel(f"{name}|V", "native-move on -1-x", (lambda f: lambda s: f(face(s, True)))(fn)))
    return out


def _partition_sig(vals: Sequence[Hashable]) -> Tuple[Tuple[int, ...], ...]:
    groups: Dict[Hashable, List[int]] = {}
    for idx, v in enumerate(vals):
        groups.setdefault(v, []).append(idx)
    return tuple(sorted(tuple(g) for g in groups.values()))


def audit_zero_kernel_and_null(
    sources: Sequence[Any],
    channels: Sequence[ReaderChannel],
    target_fn: Callable[[Any], Hashable],
    max_kernel_size: int = 3,
    n_shuffles: int = 500,
    seed: int = 20261122,
) -> Dict[str, Any]:
    """
    Kernel of a zero, on a finite scene.  Always provenance 'MEASUREMENT'.
      distinct_partitions / constant_channels : how many different readers the list really holds
      injective_channels   : readers that are injective on K (Eq = diagonal); a join containing one
                             separates ANY target, so its zero cannot fail
      minimal_zero_kernels : minimal reader subsets (size <= max_kernel_size) with 0 mixed pairs,
                             each tagged 'identity' if its key is injective on K, else 'reads-target'
      perm_null            : how many label shuffles do as well as the real labels
      cannot_fail          : True when every shuffle does as well (the check exposes nothing)
    """
    n = len(sources)
    targets = [target_fn(x) for x in sources]
    per_ch = [[ch.fn(x) for x in sources] for ch in channels]
    sigs = [_partition_sig(vs) for vs in per_ch]
    injective = [ch.name for ch, vs in zip(channels, per_ch) if len(set(vs)) == n]

    joint_keys = [tuple(per_ch[c][i] for c in range(len(channels))) for i in range(n)]
    real_mixed = _count_mixed_pairs(joint_keys, targets)

    kernels: List[Tuple[Tuple[str, ...], str]] = []
    if real_mixed == 0:
        for sz in range(1, min(max_kernel_size, len(channels)) + 1):
            for idxs in combinations(range(len(channels)), sz):
                names = tuple(channels[i].name for i in idxs)
                if any(set(prev) <= set(names) for prev, _ in kernels):
                    continue
                sub = [tuple(per_ch[i][r] for i in idxs) for r in range(n)]
                if _count_mixed_pairs(sub, targets) == 0:
                    kernels.append((names, "identity" if len(set(sub)) == n else "reads-target"))

    rng = random.Random(seed)
    null_le, null_min = 0, n * n
    for _ in range(n_shuffles):
        perm = targets[:]
        rng.shuffle(perm)
        m = _count_mixed_pairs(joint_keys, perm)
        null_le += (m <= real_mixed)
        null_min = min(null_min, m)

    return {
        "provenance": "MEASUREMENT",
        "n_sources": n,
        "n_channels": len(channels),
        "distinct_partitions": len(set(sigs)),
        "constant_channels": sum(1 for vs in per_ch if len(set(vs)) <= 1),
        "injective_channels": injective,
        "joint_mixed": real_mixed,
        "minimal_zero_kernels": kernels,
        "perm_null_le_real": (null_le, n_shuffles),
        "perm_null_min_mixed": null_min,
        "cannot_fail": null_le == n_shuffles,
    }


def _self_test():
    """Synthetic controls only (no Collatz claim is made here). Each assertion can fail."""
    K = [tuple((i >> b) & 1 for b in range(5)) for i in range(32)]
    target = lambda x: x[0] ^ x[1] ^ x[2] ^ x[3] ^ x[4]
    bits = [ReaderChannel(f"bit_{j}", "canary", (lambda j: lambda x: x[j])(j)) for j in range(5)]

    try:
        evaluate_joint_equipoise(K, bits[:4], target)
        raise AssertionError("fewer than MIN_METHODS readers was not blocked")
    except ValueError:
        pass
    rep = evaluate_joint_equipoise(K, bits, target)
    assert rep.joint_mixed == 0 and rep.pairwise_min_mixed > 0
    assert all(v > 0 for v in rep.without_ablation_mixed.values())

    flips = [(f"flip0_{i}", x, (x[0] ^ 1,) + x[1:]) for i, x in enumerate(K)]
    assert len(witnessed_nonclosure(flips, lambda x: target(x) == 0, lambda y: target(y) == 0)) == 16
    assert len(witnessed_nonclosure(flips, lambda x: target(x) == 0, lambda y: target(y) == 1)) == 0

    # typed returns: NOT and N'T are functions of the attained value; a Boolean complement adds no reader
    nn = scoped_not_nt(K, bits[0].fn)
    assert nn == {0: (16, 240), 1: (16, 240)}
    assert _partition_sig([b for b in map(bits[0].fn, K)]) == _partition_sig([1 - b for b in map(bits[0].fn, K)])

    # kernel audit, three controls
    honest = audit_zero_kernel_and_null(K, bits, target, n_shuffles=200)
    assert honest["joint_mixed"] == 0 and honest["minimal_zero_kernels"] == []
    assert honest["injective_channels"] == []
    #   the five bits together ARE the source, so the full join is an identity: it cannot fail
    assert honest["cannot_fail"] and honest["perm_null_le_real"] == (200, 200)
    leak = audit_zero_kernel_and_null(K, bits + [ReaderChannel("LEAK", "canary", target)], target, 2, 50)
    assert (("LEAK",), "reads-target") in leak["minimal_zero_kernels"]
    ident = audit_zero_kernel_and_null(K, bits + [ReaderChannel("ID", "canary", lambda x: x)], target, 1, 50)
    assert ident["injective_channels"] == ["ID"] and (("ID",), "identity") in ident["minimal_zero_kernels"]
    assert ident["cannot_fail"]

    # the ten native moves: 20 readers, typed; count what they really are on a generic grid
    readers = native_move_readers()
    assert len(readers) == 20 and len({r.name for r in readers}) == 20
    grid = [(x, q, mu, cn, 7) for x in range(-40, 41) for q in (1, 5, 7) for mu in (-5, 0, 13) for cn in (-30, 0, 9, 50)]
    vals = [[r.fn(s) for s in grid] for r in readers]
    n_part = len({_partition_sig(v) for v in vals})
    n_const = sum(1 for v in vals if len(set(v)) == 1)
    assert all(len(set(v)) < len(grid) for v in vals), "a native-move reader is injective (identity leak)"

    print("SELF-TEST PASS (finite-scene fibre calculator; every figure below is a MEASUREMENT on synthetic K)")
    print(f"  5-bit parity: joint_mixed={rep.joint_mixed}; the 5-bit join is the identity on K -> cannot_fail={honest['cannot_fail']}")
    print(f"  kernel audit: label leak caught {leak['minimal_zero_kernels'][:1]}, identity reader caught {ident['minimal_zero_kernels'][:1]}")
    print(f"  native moves: 20 typed readers = {n_part} distinct partitions on a {len(grid)}-point grid ({n_const} constant: E- is available everywhere)")
    print(f"  scoped NOT / N'T are returns of a reader's value: bit_0 -> {nn}")


if __name__ == "__main__":
    _self_test()
