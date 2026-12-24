"""P7, Chapter 9, fig:way-two-parts-two-lines. One over the current density of a gold disc against one over the root of the speed."""

import math

from _p7 import STRUT, page
from _p7_09 import MARK, SPEEDS, names, oxygen, square

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

XS = [math.sqrt(400 / n) for n in SPEEDS]         # 1 for 400 turns in a minute, 0 for an endlessly fast disc


def line(js):
    """(value at zero, slope) of the straight line through 1/j, with the least squares."""
    ys = [1 / j for j in js]
    a, b = sum(XS) / 7, sum(ys) / 7
    s = sum((x - a) * (y - b) for x, y in zip(XS, ys, strict=True)) / sum((x - a) ** 2 for x in XS)
    return b - s * a, s


TOP, UNDER = oxygen("currents", metal="Au", E_ref_V="1.45"), oxygen("currents", metal="Au", E_ref_V="1.35")
L_TOP, L_UNDER = line(TOP), line(UNDER)
assert [round(v, 2) for v in L_UNDER] == [1.01, 7.51] and [round(v, 1) for v in L_TOP] == [-0.3, 8.1]


@figure("p7-09-two-parts-two-lines", size=(FULL, 3.2), kind="graph",
        alt="One over the current density against one over the root of the speed; the scale is 1 for 400 turns in a minute and 0 for an endlessly fast disc. Seven dots and seven squares lie on two "
            "nearly parallel lines. The line of the dots ends a little below zero at the left axis, the line of the squares at 1.0.")
def lines(c):
    page(c, FULL, 3.2)
    f = ph.Frame(c, (0, 1.05), (-1, 10), box=(1.5, 1.4, 9.4, 7.0))
    f.axes("", "", "", "", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=(0, 2, 4, 6, 8, 10), over=0.12, xat=-1)
    names(c, f, r"$\sqrt{400/n}$, with $n$ turns in a minute", r"one over the current density, cm$^2$/mA", down=0.95, up=0.2)
    c.segment(f(0, 0), f(1.05, 0), color="muted", width=0.8)
    for (a, s), js, dash in ((L_TOP, TOP, "solid"), (L_UNDER, UNDER, "dashed")):
        c.segment(f(0, a), f(1.04, a + 1.04 * s), color="accent", width=1.7, dash=dash)
        for x, j in zip(XS, js, strict=True):
            if js is TOP:
                c.circle(f(x, 1 / j), 0.09, color="ink", width=0.5, fill="ink", layer=MARK)
            else:
                square(c, *f(x, 1 / j))
    square(c, 9.95, 5.9)
    c.text((10.15, 5.9), STRUT + "0.10 V below", pos="right", gap=0)
    c.circle((9.95, 5.2), 0.09, color="ink", width=0.5, fill="ink", layer=MARK)
    c.text((10.15, 5.2), STRUT + "on the ceiling", pos="right", gap=0)
    c.text(f(0.02, L_UNDER[0] + 0.75), r"$1.0$", pos="above right", gap=0)
    for y, words in ((3.4, "The left end is"), (2.95, "an endlessly"), (2.5, "fast disc.")):
        c.text((9.85, y), STRUT + words, pos="right", gap=0, color="mutedtext")
