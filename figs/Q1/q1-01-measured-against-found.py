"""Q1, Chapter 1, fig:col-found-measured. 13.598 eV from the lines and 13.606 eV from two costs, on two scales."""

from _q1 import GREY, MINUS, PLUS, page
from _q1_01 import RY

from chb.figlib import WIDE, figure

FOUND, MEASURED = RY, 13.59843
assert round(FOUND - MEASURED, 3) == 0.007
ROWS = ((4.4, 0, 15, (0, 5, 10, 15), 0), (1.3, 13.59, 13.62, (13.59, 13.60, 13.61, 13.62), 2))
assert round(15 / (13.62 - 13.59)) == 500


@figure("q1-01-measured-against-found", size=(WIDE, 2.4), kind="graph", aspect="auto",
        alt="Two number lines in electronvolts. On the upper one, from 0 to 15, both marks lie on each other. On the lower one, from "
            "13.59 to 13.62, the measured value lies at 13.598 and the value from two costs at 13.606.")
def found(c):
    page(c, WIDE, 2.4)
    a, b = 0.6, 10.2

    def x(e, lo, hi):
        return a + (b - a) * (e - lo) / (hi - lo)

    for y, lo, hi, ticks, dec in ROWS:
        c.segment((a, y), (b, y), color="ink", width=0.9)
        for t in ticks:
            c.segment((x(t, lo, hi), y), (x(t, lo, hi), y - 0.12), color="ink", width=0.8)
            c.text((x(t, lo, hi), y - 0.12), f"{t:.{dec}f}", pos="below", gap=3, size="footnotesize")
        for e, colour, up in ((MEASURED, PLUS, 0.75), (FOUND, MINUS, 0.75)):
            c.segment((x(e, lo, hi), y), (x(e, lo, hi), y + up), color=colour, width=1.8)
    y, lo, hi, *_ = ROWS[0]
    c.text((x(13.6, lo, hi), y + 0.75), "both", pos="above", gap=3)
    y, lo, hi, *_ = ROWS[1]
    c.text((x(MEASURED, lo, hi), y + 0.75), "measured 13.598", pos="above", gap=3, color=PLUS)
    c.text((x(FOUND, lo, hi), y + 0.75), "two costs 13.606", pos="above right", gap=3, color=MINUS)
    for p, q in ((13.59, a), (13.62, b)):
        c.segment((x(p, 0, 15), ROWS[0][0]), (q, 2.75), color=GREY, width=0.5, dash="dotted")
    c.text((a, ROWS[0][0] + 1.2), "energy in eV", pos="right", gap=0)
