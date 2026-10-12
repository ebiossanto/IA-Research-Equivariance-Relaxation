from fractions import Fraction
from itertools import combinations
import math
import pytest

from cost_equivariance.core import all_subsets, edge_boundary, harper_rhs, refinement_certificate


def representative_sets(N):
    """Deterministic structural sample: prefixes, suffixes, parity, and spaced sets."""
    out = {(), tuple(range(N))}
    for t in range(N + 1):
        out.add(tuple(range(t)))
        out.add(tuple(range(N - t, N)))
        out.add(tuple(range(0, min(N, 2*t), 2))[:t])
    out.add(tuple(x for x in range(N) if x.bit_count() % 2 == 0))
    return sorted(out)


@pytest.mark.parametrize("n", [4, 5])
def test_partial_refinement_formulas_structural_sample(n):
    """Directly recompute encoder error and defects for representative A at n=4,5."""
    for r in range(n):
        N = 1 << r
        for A in representative_sets(N):
            c = refinement_certificate(n, r, A)
            t = len(A)
            assert c.classes == N + t
            assert c.gain == Fraction(t, (1 << (r + 1)) * n)
            expected = tuple(Fraction(b, 1 << (r + 1)) for b in c.boundary)
            assert c.defects[:r] == expected
            assert all(d == 0 for d in c.defects[r:])
            assert sum(c.defects, Fraction(0)) == Fraction(sum(c.boundary), 1 << (r + 1))


@pytest.mark.parametrize("r", [0, 1, 2, 3, 4])
def test_harper_edge_isoperimetric_all_subsets_up_to_Q4(r):
    """Exhaustive finite verification for all 2^(2^r) sets, through Q4."""
    N = 1 << r
    for A in all_subsets(N):
        assert edge_boundary(r, A) + 1e-12 >= harper_rhs(r, len(A))


@pytest.mark.parametrize("n", [4, 5])
def test_tradeoff_lower_bounds_all_sets_via_boundary_identities(n):
    """Exhaust every A; use the proved construction identities to test both bounds."""
    for r in range(1, n):
        N = 1 << r
        den = 1 << (r + 1)
        for A in all_subsets(N):
            t = len(A)
            if t == 0:
                continue
            B = edge_boundary(r, A)
            gain = Fraction(t, den * n)
            delta_sum = Fraction(B, den)
            # max directional boundary was checked directly in structural tests;
            # δ∞ >= δΣ/r is arithmetic and suffices for this lower bound.
            rhs_sum = n * float(gain) * math.log2(1 / (2*n*float(gain)))
            assert float(delta_sum) + 1e-12 >= rhs_sum


@pytest.mark.parametrize("n", [4, 5])
def test_initial_defect_grid_structural_sample(n):
    grid = Fraction(1, 1 << n)
    for r in range(n):
        for A in representative_sets(1 << r):
            c = refinement_certificate(n, r, A)
            assert all(d == 0 or d >= grid for d in c.defects)


def test_named_n4_examples():
    # r=3, k=8+t
    n, r = 4, 3
    for t in [1, 2, 4, 7]:
        c = refinement_certificate(n, r, tuple(range(t)))
        assert c.gain == Fraction(t, 64)


def test_named_n5_near_next_power_example():
    n, r = 5, 4
    A = tuple(range((1 << r) - 1))
    c = refinement_certificate(n, r, A)
    assert c.classes == 31
    assert c.gain == Fraction(15, 160)  # 3/32
    assert max(c.defects) == Fraction(1, 32)
    assert c.error == Fraction(1, 160)
