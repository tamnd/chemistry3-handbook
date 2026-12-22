"""F1, Chapter 10, fig:wav-long-and-short. A tone of 8 Hz in records of four lengths, and the mean arrows."""

import numpy as np

from _f1_10 import FIRST, SUM, TURN

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LENGTHS = (0.25, 0.5, 1, 2)
for _T in LENGTHS:
    assert abs(np.sinc((1 / _T) * _T)) < 1e-12 and round(float(np.sinc(0.6034)), 2) == 0.5


@figure("f1-10-long-and-short", size=(FULL, 3.4), kind="graph",
        alt="Four rows. Left: a wave of 8 Hz that stops after 0.25, 0.5, 1 and 2 s. Right: a hump at 8 Hz with small side humps. The first is "
            "broad, from 4 to 12 Hz, and each next one is half as wide. The last one is a narrow spike.")
def long_and_short(c):
    x = np.linspace(0, 16, 900)
    for k, length in enumerate(LENGTHS):
        y0 = 2.35 * (3 - k)
        f = ph.Frame(c, (0, 2), (-1, 1), box=(0, y0 + 0.2, 6.0, y0 + 1.7))
        g = ph.Frame(c, (0, 16), (0, 1), box=(7.6, y0 + 0.2, 13.6, y0 + 1.7))
        c.segment(f(0, 0), f(2.05, 0), color="muted", width=0.6)
        t = np.linspace(0, length, int(400 * length) + 40)
        c.curve(f.pts(t, np.cos(TURN * 8 * t)), color=FIRST, width=1.1)
        c.segment(g(0, 0), g(16.4, 0), color="ink", width=0.8)
        c.curve(g.pts(x, np.abs(np.sinc((x - 8) * length))), color=SUM, width=1.3)
        c.text(g(16.3, 0.62), f"{length:g} s", pos="left", gap=0)
        for v in (0, 4, 8, 12, 16):
            c.tick(g(v, 0), (0, 1))
            if k == 3:
                c.text(g(v, 0), str(v), pos="below", gap=4, tick=True)
        for v in (0, 0.5, 1, 1.5, 2):
            c.tick(f(v, 0), (0, 1))
            if k == 3:
                c.text(f(v, -1), f"{v:g}", pos="below", gap=4, tick=True)
    c.label((6.2, -0.2), r"t\ (\mathrm{s})", pos="right", gap=0)
    c.label((13.9, -0.2), r"\nu\ (\mathrm{Hz})", pos="right", gap=0)
    c.view(-0.4, 15.4, -0.6, 9.0)
