"""Rational checks for the rounded bounds of control.md. Python 3."""
from fractions import Fraction as F
from math import factorial


def require(condition):
    if not condition:
        raise ArithmeticError("bound failed")


def log_bounds(x):
    v = (x - 1) / (x + 1)
    value = 2 * sum(v**j / j for j in range(1, 25, 2))
    error = 2 * abs(v)**25 / (25 * (1 - v*v))
    return value - error, value + error


def exp_bound(x, sign):
    require(abs(x) <= F("2.13"))
    value = sum(x**j / factorial(j) for j in range(19))
    return value + sign * (2 * F("2.13")**19 / factorial(19))


gamma = F(".706")
for b, lo, hi, blo, bhi in [
    (F(5, 3), ".514", ".516", "1.18", "1.20"),
    (F(2), ".4001", ".401", "1.37", "1.38"),
    (F("1.6997"), ".501947", ".501949", "1.19", "1.21"),
]:
    kappa = b * (1 - gamma)
    l, h = log_bounds((1 - kappa) / gamma)
    p_lo, p_hi = exp_bound(l / kappa, -1), exp_bound(h / kappa, 1)
    require(F(lo) < p_lo < p_hi < F(hi))
    d_lo = exp_bound(l * (1 - kappa) / kappa, -1)
    d_hi = exp_bound(h * (1 - kappa) / kappa, 1)
    require(F(blo) < b*d_lo < b*d_hi < F(bhi))

require(2 * F(".516") - F(".49") * (2 + log_bounds(F(".516"))[0]) < F(".38"))
q = F(".4982")
require((1 - 1 / (2*b))**2 < q < (1 - F(1, 2)/F("1.7"))**2)
eta = 1 - b*q
require(eta == F(".15320946"))
require(F(".708341") < d_lo < d_hi < F(".708343"))
require(F(".70333") < q/d_hi < q/d_lo < F(".70334"))
require((b-1)/gamma + b*(F(".501947")-q)/F(".708343") > F("1.00006"))
require(exp_bound(F("-2.129"), 1) < F(".119"))
require(exp_bound(F("-2.129")*eta, -1) > F(".72167"))
require(F(".72167") - F(".119")*eta > F(".70334"))
x = F(".02527")
require(eta*F(".119") / (F(".70333") + eta*F(".119")) < x)
require((1 - eta)*(x + x*x) < eta)
lower = 1 - 2*q - eta*x + (1 - eta)*(x**2/2 + x**3/3)
require(lower > F(".00000332"))
print("OK. T > 1.00006. Cubic lower bound =", lower)
