"""Finite hypercube utilities for controlled equivariance defects."""
from __future__ import annotations
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from math import log2
from typing import Iterable, Sequence


def hamming(x: int, y: int) -> int:
    return (x ^ y).bit_count()


def fibers(labels: Sequence[int]) -> list[list[int]]:
    out: dict[int, list[int]] = defaultdict(list)
    for x, q in enumerate(labels):
        out[q].append(x)
    return list(out.values())


def optimal_reconstruction_error(n: int, labels: Sequence[int]) -> Fraction:
    """Exact normalized Hamming error of the optimal deterministic decoder."""
    N = 1 << n
    assert len(labels) == N
    total = 0
    for F in fibers(labels):
        for i in range(n):
            ones = sum((x >> i) & 1 for x in F)
            total += min(ones, len(F) - ones)
    return Fraction(total, n * N)


def directional_defects(n: int, labels: Sequence[int]) -> tuple[Fraction, ...]:
    """δ_i = minimum mismatch probability over deterministic label updates."""
    N = 1 << n
    assert len(labels) == N
    result = []
    for i in range(n):
        correct = 0
        for F in fibers(labels):
            destinations = Counter(labels[x ^ (1 << i)] for x in F)
            correct += max(destinations.values())
        result.append(Fraction(N - correct, N))
    return tuple(result)


def boundary_by_direction(r: int, A: Iterable[int]) -> tuple[int, ...]:
    """Number of undirected boundary edges of A in each Q_r direction."""
    A = set(A)
    counts = []
    for j in range(r):
        # Count from the endpoint whose j-th bit is zero, once per undirected edge.
        c = 0
        for u in range(1 << r):
            if (u >> j) & 1 == 0:
                if (u in A) != ((u ^ (1 << j)) in A):
                    c += 1
        counts.append(c)
    return tuple(counts)


def edge_boundary(r: int, A: Iterable[int]) -> int:
    return sum(boundary_by_direction(r, A))


def harper_rhs(r: int, t: int) -> float:
    if t == 0:
        return 0.0
    return t * log2((1 << r) / t)


def partial_refinement_labels(n: int, r: int, A: Iterable[int]) -> tuple[int, ...]:
    """Refine fibres of the coordinate quotient along coordinate r.

    Coordinates 0..r-1 form the coarse label u. For u in A, coordinate r is
    exposed, creating one extra label. Coordinates r+1..n-1 remain hidden.
    Requires r < n.
    """
    assert 0 <= r < n
    A = sorted(set(A))
    Ncoarse = 1 << r
    extra = {u: Ncoarse + j for j, u in enumerate(A)}
    labels = []
    mask = Ncoarse - 1
    for x in range(1 << n):
        u = x & mask
        b = (x >> r) & 1
        labels.append(extra[u] if u in extra and b else u)
    return tuple(labels)


@dataclass(frozen=True)
class RefinementCertificate:
    n: int
    r: int
    A: tuple[int, ...]
    classes: int
    error: Fraction
    exact_error: Fraction
    gain: Fraction
    defects: tuple[Fraction, ...]
    boundary: tuple[int, ...]


def refinement_certificate(n: int, r: int, A: Iterable[int]) -> RefinementCertificate:
    A = tuple(sorted(set(A)))
    labels = partial_refinement_labels(n, r, A)
    error = optimal_reconstruction_error(n, labels)
    exact_error = Fraction(n - r, 2 * n)
    defects = directional_defects(n, labels)
    return RefinementCertificate(
        n=n, r=r, A=A, classes=len(set(labels)), error=error,
        exact_error=exact_error, gain=exact_error-error,
        defects=defects, boundary=boundary_by_direction(r, A),
    )


def all_subsets(N: int):
    for mask in range(1 << N):
        yield tuple(i for i in range(N) if (mask >> i) & 1)
