"""M1, Chapter 10: the extra radical wins."""

import math

from _m1_10 import GREY, RADICAL, graph, lines, page, words

from chb.figlib import FULL, figure


H = 2.7


@figure("m1-10-the-extra-radical-wins", size=(FULL, H), aspect="auto", kind="graph",
        alt="Concentrations against the time, both in steps of ten. The free caps rise from 0.000007 mol/L after one second to 0.00025 after ten hours. The dead chains rise in the same way at half the "
            "height. The awake chains fall from 0.00000005 to below 0.000000002.")
def persistent(c):
    page(c, FULL, H)
    k, two_kt, start = 2e-11, 8e8, 0.02
    f = graph(c, (0, 5), (-9, -3), (1.9, 1.2, 9.4, 6.0), (0, 1, 2, 3, 4, 5), tuple(range(-9, -2)), "time in s", "mol/L", xl=("1", "10", "100", "1000", "10{,}000", "100{,}000"),
              yl=tuple(f"$10^{{{j}}}$" for j in range(-9, -2)))

    def caps(t):
        return math.log10((3 * two_kt * k * k * start ** 2 * 10 ** t) ** (1 / 3))
    assert round(100 * 10 ** caps(math.log10(3600)) / start, 2) == 0.56 and round(100 * 10 ** caps(math.log10(36000)) / start, 1) == 1.2
    f.curve(caps, 0, 5, color=GREY, width=1.9, n=2)
    f.curve(lambda t: caps(t) - math.log10(2), 0, 5, color="ink", width=1.6, dash="dotted", n=2)
    f.curve(lambda t: math.log10(k * start) - caps(t), 0, 5, color=RADICAL, width=1.9, dash="dashed", n=2)
    x = math.log10(36000)
    c.segment(f(x, -9), f(x, -3), color="muted", width=0.8, dash="dashed")
    words(c, f(x, 0)[0], f(0, -3)[1] + 0.3, "ten hours", "mutedtext")
    words(c, 9.8, f(0, caps(5))[1] + 0.12, "free caps", GREY, "right")
    lines(c, 9.8, f(0, caps(5))[1] - 0.7, ("dead chains, two", "joined in each"), "ink", "right")
    words(c, 9.8, f(0, math.log10(k * start) - caps(5))[1], "awake chains", RADICAL, "right")
