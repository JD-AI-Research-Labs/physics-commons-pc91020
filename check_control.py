"""Rational bounds used in control.md, section 3. Python 3.11."""
from fractions import Fraction as F
from math import factorial


def exp_pair(x):
    # For |x| <= 1.56 the tail after degree 14 is bounded by the
    # first omitted absolute term times a geometric sum of ratio < 1/2.
    limit = F("1.56")
    assert abs(x) <= limit and limit / 16 < F(1, 2)
    s = sum(x**j / factorial(j) for j in range(15))
    err = 2 * limit**15 / factorial(15)
    return s - err, s + err


def main():
    q, b = F(".497"), F("1.6948")
    assert (1 - 1 / (2 * b))**2 < q
    assert (1 - 1 / (2 * F("1.7")))**2 > q
    assert F(".706")**2 > q
    # Enclose the maximum of the positive terms in the derivative.
    b_max, root, eta_max = F("1.7"), F(".706"), F(".184")
    r_min = F(".816")
    assert F(".49") / (2 * (1 - F(".7"))) > r_min
    assert 1 - 1 / b_max < F(".42")
    assert exp_pair(F(1))[0] > F("2.7")
    bound = ((b_max + b_max**2 * root)
             * (eta_max / r_min + eta_max / (F("2.7") * r_min))
             + b_max**2 * root * eta_max * F(".42"))
    assert bound < 2
    R, eta, d = q * b, 1 - q * b, 1 - 1 / b
    assert eta == F(".1576844")
    lo, hi = exp_pair(d)
    assert F(".7488") < q * lo < q * hi < F(".7489")
    assert exp_pair(-F("1.556"))[1] < F(".211")
    assert exp_pair(-F("1.556") * eta)[0] > F(".7824")
    assert F(".7824") - F(".211") * eta > F(".7489")
    X = F(".0426")
    assert eta * F(".211") / (F(".7488") + eta * F(".211")) < X
    assert R * X < eta
    margin = 1 - 2 * q - eta * X + R * X**2 / 2
    assert margin > F(".00004694")
    print("rational lower bound on F", margin, "=", float(margin))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    main()
