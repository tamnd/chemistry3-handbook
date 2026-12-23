"""P4, Chapter 11, fig:hel-check-surface-order. Two invented gases on one metal, for a check question."""

from _p4_11 import BACK, FORWARD, WIDE, frame, full, page

from chb.figlib import figure

ONE, TWO = 5.0, 0.1                                    # K in 1/kPa
assert round(1 - full(TWO * 10), 2) == 0.5 and 1 - full(ONE * 10) < 0.03


@figure("p4-11-check-surface-order", size=(WIDE, 2.5), kind="graph",
        alt="The rate as a share of the top against the pressure from 0 to 10 kilopascals. Gas 1 goes up steeply and is nearly flat after 2. Gas 2 "
            "goes up slowly from zero and has one half at 10.")
def two(c):
    page(c, WIDE, 2.5)
    f = frame(c, (0, 10), (0, 1), (1.0, 1.05, 8.8, 5.3))
    f.axes("p", "r/k", "kPa", "", xticks=range(0, 11, 2), yticks=(0, 0.5, 1), over=0.3)
    f.curve(lambda p: full(ONE * p), 0, 10, color=FORWARD, n=500)
    f.curve(lambda p: full(TWO * p), 0, 10, color=BACK)
    c.text(f(10, full(10 * ONE)), "gas 1", pos="right", gap=5, color=FORWARD)
    c.text(f(10, 0.5), "gas 2", pos="right", gap=5, color=BACK)
