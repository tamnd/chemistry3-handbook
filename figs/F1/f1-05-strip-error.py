"""F1, Chapter 5, fig:are-strip-error. One slanted strip over a bent curve, and two strips of half the width."""

from _f1_05 import AREA, CURVE, GAP, trapezoids

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph


def bent(x):
    return x * x


EXACT = 1 / 3
ERRORS = [trapezoids(bent, n, 0, 1) - EXACT for n in (1, 2)]
assert abs(ERRORS[0] - 1 / 6) < 1e-12 and abs(ERRORS[1] - 1 / 24) < 1e-12


@figure("f1-05-strip-error", size=(FULL, 2.4), kind="graph",
        alt="The curve c times x squared from 0 to one strip width, twice. On the left one straight line joins the two ends, and a "
            "red sliver between the line and the curve is too much. On the right two straight lines over strips of half the width "
            "leave two thin slivers, together a quarter of the first one.")
def strip_error(c):
    for i, (n, name, size) in enumerate(((1, "one strip", "too much: 1/6"), (2, "two strips", "too much: 2 × 1/48 = 1/24"))):
        x0 = 10.6 * i
        f = ph.Frame(c, (-0.04, 1.08), (0, 1.12), box=(x0, 0, x0 + 9.4, 5.2))
        xs = [0.02 * k for k in range(51)]
        ends = [k / n for k in range(n + 1)]
        c.polygon([f(0, 0), *(f(x, bent(x)) for x in xs), f(1, 0)], fill=tint(AREA, 0.7), color="none", width=0)
        c.polygon([*(f(x, bent(x)) for x in xs), *(f(x, bent(x)) for x in reversed(ends))], fill=tint(GAP, 0.5), color="none", width=0)
        f.axes("", "", "", "", xticks=(0, 1) if n == 1 else (0, 0.5, 1), yticks=(0, 1), yticklabels=None if i == 0 else ["", ""], over=0.2)
        c.curve([f(x, bent(x)) for x in xs], color=CURVE, width=1.7)
        c.path([f(x, bent(x)) for x in ends], color=GAP, width=1.2)
        for x in ends[1:]:
            c.segment(f(x, 0), f(x, bent(x)), color=GAP, width=0.9)
        for x in ends:
            c.point(f(x, bent(x)), color=GAP, r=2.6)
        c.text((x0 + 4.7, 5.9), name, pos="center")
        c.text(f(0.03, 0.9), size, pos="right", color=GAP, gap=0)
    c.text((20.0, -1.25), "x in strip widths, height in units of the last height", pos="left", gap=0)
