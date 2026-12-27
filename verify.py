"""Exact parameter checks and finite mask diagnostics for PC-91020.

Run with Python 3.11. No simulation of a return is used.
"""
from fractions import Fraction as F
from math import floor

c = F(5001, 10000)
a = F(427, 500)
g = F(1, 500)
ell = c + g
h = 1 - ell
b = a / c
r = b * h
D = 256


def parameters():
    assert F(1, 2) < c < F(3, 4)
    assert F(1, 2) < a < 1 and (2 * a - 1) ** 2 > 1 - c
    assert 0 < g < 1 - c and g / ell < 1 - c
    t = F(17, 20)
    x = 1 - t / (b * ell)
    assert x > 0 and x**20 < (g / ell) ** 17
    lower = F(1699, 2000)
    assert (1 - lower / (b * ell))**2000 > (g / ell)**1699
    assert t < r < 1 and r - lower < F(1, 1000)
    assert D * g > ell
    print("1699/2000 < s < 17/20 < r =", r, "and D*g > ell")


def counts():
    # Period of the rational counting slopes. Check exact cardinality
    # identities on all remainders for a high label and a low label.
    period = 10000
    H = lambda n: floor(h * n)
    L = lambda n: n - H(n)
    k = lambda n: floor(c * n)
    assert all((u * period).denominator == 1 for u in (c, ell, h))
    for n in range(period, 2 * period):
        assert H(n + period) - H(n) == h * period
        assert L(n + period) - L(n) == ell * period
        assert k(n + period) - k(n) == c * period
        assert H(n) < k(n) < L(n)
        assert L(n) - k(n) + 1 > g * n - 1
        assert L(D * n) - L(n) >= k(D * n)
        assert H(2 * n) - H(n) >= h * n - 1
    print(period, "residues checked")


def masks():
    # Explicit finite masks, with an artificial short freeze and restart.
    # This tests the labels used, not the asymptotic switch inequalities.
    U, M = 200, 411
    high, low = [], []
    frozen = floor(h * U)
    for i in range(1, D * M + 11):
        n = i - 1
        is_h = floor(h * i) > floor(h * n)
        if n >= U:
            k = floor(c * n)
            assert high[frozen - 1] <= U
            if len(high) > frozen:
                assert high[frozen] > U
            if is_h:
                count = len(high) - frozen
            elif M <= n < D * M:
                count = frozen
            else:
                count = 0
            need = k - count
            assert 0 < need <= len(low)
            assert low[-need] > 0
            if n >= D * M:
                assert low[-need] > M
            if n < M:
                assert low[-need] > floor(g * U / 2)
            assert high[-1] <= n and low[-1] <= n
        (high if is_h else low).append(i)
    print("frozen, restarted and ordinary mask diagnostics passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so assertions are active")
    parameters()
    counts()
    masks()
