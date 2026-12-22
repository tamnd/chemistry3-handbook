"""F1, Chapter 4, fig:slo-rules-map. The slopes of this chapter on one card."""

import math

from chb.figlib import FULL, figure, table

ROWS = (("$a$, a fixed number", "$0$", "a gas constant"),
        ("$x^n$", r"$n\,x^{n-1}$", r"$1/V$ and $1/V^2$ of a gas"),
        (r"$\mathrm{e}^{kx}$", r"$k\,\mathrm{e}^{kx}$", "decay, with a minus"),
        (r"$\ln x$", r"$1/x$", "relative change"),
        (r"$a\,f$", r"$a\,\mathrm{d}f/\mathrm{d}x$", "another unit"),
        (r"$f + g$", r"$\mathrm{d}f/\mathrm{d}x + \mathrm{d}g/\mathrm{d}x$", "trend and season"),
        (r"$f\,g$", r"$g\,\mathrm{d}f/\mathrm{d}x + f\,\mathrm{d}g/\mathrm{d}x$", "$n = cV$ when both change"),
        (r"$f(u(x))$", r"$\mathrm{d}f/\mathrm{d}u \cdot \mathrm{d}u/\mathrm{d}x$", "a rate seen through an angle"))

_H = 1e-6
for _f, _d in ((lambda x: x ** -2, lambda x: -2 * x ** -3), (lambda x: math.exp(-0.3 * x), lambda x: -0.3 * math.exp(-0.3 * x)),
               (math.log, lambda x: 1 / x), (lambda x: x ** 2 * math.log(x), lambda x: 2 * x * math.log(x) + x),
               (lambda x: math.exp(-5 / x), lambda x: 5 / x ** 2 * math.exp(-5 / x))):
    assert abs((_f(1.7 + _H) - _f(1.7 - _H)) / (2 * _H) - _d(1.7)) < 1e-8


@figure("f1-04-rules-map", size=(FULL, 2.7), kind="drawing",
        alt="A table with a formula, its slope and a place in chemistry. A fixed number has the slope 0. x to the n has n times x "
            "to the n minus 1. e to the kx has k times itself. ln x has 1 over x. Then the rules for a fixed factor, a sum, "
            "a product and a function inside a function.")
def rules_map(c):
    t = table.Table(c, ROWS, head=("formula", "its slope", "where you met it"), align="left", height=0.64, least=3.5)
    t.tint(col=1)
