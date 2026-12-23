"""P4, Chapter 4, fig:ste-start-and-end. A <=> B from both ends, and the distance from rest on a scale of powers of ten."""

import math

from _p4_04 import BACK, FORWARD, FULL, page, pl

from chb.figlib import figure

K1, KB = 0.12, 0.03                                    # 1/min, invented
END = K1 / (K1 + KB)
assert abs(END - 0.80) < 1e-12
up = lambda t: END * (1 - math.exp(-(K1 + KB) * t))    # noqa: E731
down = lambda t: 1 - (1 - END) * (1 - math.exp(-(K1 + KB) * t))  # noqa: E731
assert abs((up(1e-6)) / 1e-6 - 0.12) < 1e-6 and abs((1 - down(1e-6)) / 1e-6 - 0.03) < 1e-6


@figure("p4-04-fast-start-slow-end", size=(FULL, 2.4), kind="graph",
        alt="Left, the share of B against time. From pure A it rises from 0 with the slope 0.12 per minute, from pure B it falls from 1 with the slope 0.03 per minute, and both end at 0.80. Right, the distance from the end on a scale of "
            "powers of ten: two parallel straight lines with the slope 0.15 per minute.")
def both_ends(c):
    page(c, FULL, 2.4)
    f = pl.Frame(c, (0, 30), (0, 1.05), box=(1.0, 0.9, 5.9, 5.4))
    f.axes("t", r"\mathrm{share\ of\ B}", "min", "", xticks=(0, 10, 20, 30), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1), over=0.25)
    c.helper(f(0, END), f(30, END))
    f.curve(up, 0, 30, color=FORWARD)
    f.curve(down, 0, 30, color=BACK)
    c.segment(f(0, 0), f(5.5, 0.66), width=0.7, dash="dashed")
    c.segment(f(0, 1), f(9, 0.73), width=0.7, dash="dashed")
    c.text(f(7.2, up(7.2)), "from pure A", pos="below right", gap=3, color=FORWARD)
    c.text(f(8, 0.99), "from pure B", pos="right", gap=0, color=BACK)
    c.label(f(3.2, 0.36), "0.12", pos="right", gap=6)
    g = pl.Frame(c, (0, 30), (-2.6, 0.05), box=(8.1, 0.9, 12.4, 5.4))
    g.axes("t", r"\mathrm{distance}", "min", "", xticks=(0, 10, 20, 30), yticks=(-2, -1, 0), yticklabels=("0.01", "0.1", "1"), over=0.25)
    for start, stop, color in ((END, 30, FORWARD), (1 - END, 30, BACK)):
        y = lambda t, s=start: math.log10(s) - 0.15 * t / math.log(10)  # noqa: E731
        g.curve(y, 0, stop, color=color)
    c.text(g(17, math.log10(0.8) - 0.15 * 17 / math.log(10)), "slope 0.15", pos="above right", gap=3, color=FORWARD)
    c.text(g(13, math.log10(0.2) - 0.15 * 13 / math.log(10)), "slope 0.15", pos="below left", gap=3, color=BACK)
