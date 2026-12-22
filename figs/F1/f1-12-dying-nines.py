"""F1, Chapter 12, fig:apx-nines. (e^x - 1)/x for x = 1/3, 1/30, ... in 10 and 12 decimal digits and in the 16 of a computer."""

import math
from decimal import ROUND_HALF_UP, Decimal, localcontext

from _f1_12 import EXACT, SHORT

from chb.figlib import FULL, figure, tint


def decimal(prec, n):
    with localcontext() as ctx:
        ctx.prec = prec
        x = Decimal(1) / 3 / Decimal(10) ** n
        return (x.exp() - 1) / x


def computer(n):
    x = 1 / 3 / 10 ** n
    return Decimal((math.exp(x) - 1) / x)


def true(n):
    with localcontext() as ctx:
        ctx.prec = 60
        x = Decimal(1) / 3 / Decimal(10) ** n
        return (x.exp() - 1) / x


PLACES = 6


def shown(v):
    return str(Decimal(v).quantize(Decimal(10) ** -PLACES, rounding=ROUND_HALF_UP))


ROWS = [(n, *(shown(v) for v in (decimal(10, n), decimal(12, n), computer(n)))) for n in range(18)]
assert [r[1] for r in ROWS[5:10]] == ["0.999900", "0.999000", "0.990000", "0.900000", "0.000000"]
assert [r[2] for r in ROWS[7:12]] == ["0.999900", "0.999000", "0.990000", "0.900000", "0.000000"]
assert [r[3] for r in ROWS[12:17]] == ["0.999867", "0.999201", "0.999201", "1.332268", "0.000000"]
STEP = 0.4


@figure("f1-12-dying-nines", size=(FULL, 3.6), kind="drawing",
        alt="A table with the rows 0 to 17 and three columns. With ten digits the values are 1.186837, 1.016853, 1.001669 and so on, then in row 5 0.999900, "
            "0.999000, 0.990000, 0.900000 and zero from row 9 on. With twelve digits the same nines come two rows later, and zero from row 11 on. The "
            "computer stays at 1.000000 up to row 11, has 1.332268 in row 15 and zero from row 16 on.")
def nines(c):
    high, top = 0.8, 14.6
    cols = (3.4, 10.0, 16.6)
    c.text((1.0, top + 1.0), "row", pos="center")
    for x, words in zip(cols, ("10 digits", "12 digits", "a computer")):
        c.text((x + 3.5 * STEP, top + 1.0), words, pos="center")
    c.segment((0, top + 0.45), (21.5, top + 0.45), color="ink", width=0.9)
    for n, *values in ROWS:
        y = top - n * high
        c.label((1.0, y), str(n), pos="center", size="footnotesize")
        for x, text in zip(cols, values):
            good = shown(true(n))
            first = next((k for k, (a, b) in enumerate(zip(text, good)) if a != b), len(text))
            if float(text) == 0:
                c.polygon([(x - 0.4, y - 0.38), (x + 7.4 * STEP, y - 0.38), (x + 7.4 * STEP, y + 0.38), (x - 0.4, y + 0.38)], fill=tint(SHORT, 0.88), color="none", width=0)
            for k, ch in enumerate(text):
                c.label((x + k * STEP, y - 0.14 if ch == "." else y), ch, pos="center", size="footnotesize", color=SHORT if k >= first else EXACT)
