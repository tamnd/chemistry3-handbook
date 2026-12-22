"""F1, Chapter 12, fig:apx-tangent-table. Five curves with their tangents at zero, and the values at 0.10."""

import math

from chb.figlib import FULL, figure, table

FIVE = ((r"$\mathrm{e}^x$", math.exp, "$1 + x$", lambda x: 1 + x), (r"$\ln(1 + x)$", math.log1p, "$x$", lambda x: x),
        (r"$\sqrt{1 + x}$", lambda x: math.sqrt(1 + x), r"$1 + \frac{1}{2}x$", lambda x: 1 + x / 2),
        (r"$1/(1 + x)$", lambda x: 1 / (1 + x), "$1 - x$", lambda x: 1 - x), (r"$\sin x$", math.sin, "$x$", lambda x: x))
ROWS = [(name, short, f"{f(0.1):.4f}", f"{g(0.1):.4f}", f"{100 * (g(0.1) / f(0.1) - 1):+.1f}".replace("-", "−") + r" \%") for name, f, short, g in FIVE]
assert [r[4] for r in ROWS] == [f"{x} \\%" for x in ("−0.5", "+4.9", "+0.1", "−1.0", "+0.2")]
H = 1e-6
assert all(abs((f(H) - f(-H)) / (2 * H) - (g(1) - g(0))) < 1e-9 and f(0) == g(0) for _, f, _, g in FIVE)


@figure("f1-12-tangent-table", size=(FULL, 1.75), kind="drawing",
        alt="A table of five curves, their tangents at zero, the true value and the value of the tangent at 0.10, and the error. The exponential: 1 "
            "plus x, 1.1052 and 1.1000, 0.5 percent too low. The logarithm of 1 plus x: x, 0.0953 and 0.1000, 4.9 percent too high. The root: 1 plus "
            "half of x, 0.1 percent too high. One over 1 plus x: 1 minus x, 1.0 percent too low. The sine: x, 0.2 percent too high.")
def tangent_table(c):
    t = table.Table(c, ROWS, head=("curve", "tangent at 0", "true at 0.10", "tangent at 0.10", "error"), least=2.6, height=0.62)
    t.tint(col=1)
