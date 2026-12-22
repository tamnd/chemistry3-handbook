"""F1, Chapter 12, fig:apx-two-forms. The good digits of the whole acid from two forms, with a calculator of eight digits."""

import math
from decimal import Decimal, localcontext

from _f1_12 import EXACT, SHORT

from chb.figlib import FULL, figure, tint

K = Decimal("0.012")
EXPONENTS = (2, 3, 4, 5, 6)


def whole(prec, c):
    with localcontext() as ctx:
        ctx.prec = prec
        root = (K * K + 4 * K * c).sqrt()
        good = 2 * K * c / (K + root)
        return c - (root - K) / 2, good * good / K


def digits(value, true):
    """The number of good digits: minus the power of ten of the error, at most the eight of the calculator."""
    if value == 0:
        return 0.0
    share = abs(float(value / true - 1))
    return 8.0 if share < 1e-8 else min(8.0, -math.log10(share))


ROWS = []
for n in EXPONENTS:
    a, b = whole(8, Decimal(10) ** -n)
    t = whole(40, Decimal(10) ** -n)[1]
    ROWS.append((digits(a, t), digits(b, t)))
assert [round(a, 1) for a, _ in ROWS] == [8, 5.5, 3.6, 1.7, 0] and all(b > 7.3 for _, b in ROWS)


@figure("f1-12-two-forms", size=(FULL, 2.5), kind="graph",
        alt="Pairs of bars for five concentrations from 0.01 to 0.000001 mol per litre, up to eight digits. The bar of the form with the difference is 8, 5.5, "
            "3.6, 1.7 and 0 digits long. The bar of the form with the sum stays between 7 and 8.")
def two_forms(c):
    x0, unit = 4.0, 1.55
    for d in (0, 2, 4, 6, 8):
        c.segment((x0 + d * unit, 0.2), (x0 + d * unit, 9.2), color="#C9CDD1", width=0.6)
        c.label((x0 + d * unit, 0.0), str(d), pos="below", gap=3, size="footnotesize")
    c.text((x0 + 8 * unit + 0.5, -0.45), "good digits", pos="right", gap=0)
    for k, (n, (a, b)) in enumerate(zip(EXPONENTS, ROWS)):
        y = 8.3 - 1.8 * k
        c.label((x0 - 0.4, y), rf"10^{{-{n}}}\ \mathrm{{mol/L}}", pos="left", gap=0)
        for v, yy, col in ((a, y + 0.35, SHORT), (b, y - 0.35, EXACT)):
            if v:
                c.polygon([(x0, yy - 0.3), (x0 + v * unit, yy - 0.3), (x0 + v * unit, yy + 0.3), (x0, yy + 0.3)], fill=tint(col, 0.45), color=col, width=0.8)
        if not a:
            c.text((x0, y + 0.35), "none", pos="right", gap=3, color=SHORT)
    c.text((x0 + 8 * unit + 0.5, 8.65), "difference", pos="right", gap=0, color=SHORT)
    c.text((x0 + 8 * unit + 0.5, 7.75), "sum", pos="right", gap=0, color=EXACT)
