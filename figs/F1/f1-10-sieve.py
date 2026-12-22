"""F1, Chapter 10, fig:wav-sieve. The three steps of the sieve for the right frequency and for a wrong one."""

import numpy as np

from _f1_10 import FIRST, HEAVY, SECOND, SUM, TURN

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

T = np.linspace(0, 1, 4001)[:-1]


def signal(t):
    return 2 * np.exp(1j * TURN * 3 * t)


assert abs(np.mean(signal(T) * np.exp(-1j * TURN * 3 * T)) - 2) < 1e-9 and abs(np.mean(signal(T) * np.exp(-1j * TURN * 5 * T))) < 1e-9


@figure("f1-10-sieve", size=(FULL, 3.4), kind="graph",
        alt="Two rows of three pictures. In both rows the first picture is a cosine of 3 swings in 1 s with the height 2. Upper row, times an arrow that turns "
            "back at 3 Hz: a flat line at 2, and the mean is an arrow of the length 2. Lower row, times an arrow that turns back at 5 Hz: a curve of 2 "
            "swings around zero, and the mean is a point at zero.")
def sieve(c):
    t = np.linspace(0, 1, 240)
    for y0, trial, words in ((3.9, 3, "run along at 3 Hz"), (0.0, 5, "run along at 5 Hz")):
        for x0, y, colour in ((0, signal(t), FIRST), (5.6, signal(t) * np.exp(-1j * TURN * trial * t), SECOND)):
            f = ph.Frame(c, (0, 1), (-2.4, 2.4), box=(x0, y0, x0 + 3.9, y0 + 2.7))
            f.axes("t", "", "s", "", xticks=(0, 0.5, 1), xticklabels=("0", "", "1"), yticks=(-2, 0, 2), xat=0, over=(0.2, 0.15))
            c.curve(f.pts(t, y.real), color=colour, width=1.5)
        c.text((7.5, y0 + 3.05), words, pos="center", gap=0, color=SECOND)
        c.arrow((4.65, y0 + 2.2), (5.15, y0 + 2.2), width=1.3)
        c.arrow((10.75, y0 + 2.2), (11.25, y0 + 2.2), width=1.3)
        o, u = np.array([11.9, y0 + 1.35]), 1.0
        c.path([o - (0.5, 0), o + (2.6, 0)], width=0.6, arrow="->")
        c.path([o - (0, 1.0), o + (0, 1.1)], width=0.6, arrow="->")
        mean = 2 if trial == 3 else 0
        if mean:
            c.arrow(o, o + (mean * u, 0), color=SUM, width=HEAVY + 0.6)
        c.point(o, color=SUM, r=3)
        c.text(o + (1.2, 0.1), f"mean {mean}", pos="above", gap=5, color=SUM)
    c.text((1.95, 7.25), "the signal", pos="center", gap=0, color=FIRST)
    c.text((13.0, 7.25), "the mean", pos="center", gap=0, color=SUM)
    c.view(-0.5, 14.8, -0.2, 7.5)
