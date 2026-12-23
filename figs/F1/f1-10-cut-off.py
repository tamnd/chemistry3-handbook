"""F1, Chapter 10, fig:wav-cut-off. A fading tone that is cut off after one time constant, and its line."""

import math

import numpy as np

from _f1_10 import FIRST, SECOND, TAU, TURN
from _f1_10c import cut_line

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ONE = [(0, 1)]
assert round(float(cut_line(0, 0.5, ONE).real) / TAU, 2) == 0.63 and cut_line(np.linspace(-6, 6, 4001), 0.5, ONE).real.min() < -0.015


@figure("f1-10-cut-off", size=(FULL, 2.4), kind="graph",
        alt="Left: a fading wave of 10 Hz that stops suddenly at 0.5 s, while it still has a third of its height. The rest is dashed. Right: a dashed smooth "
            "peak, and a lower solid peak with small waves on both sides that dip below zero.")
def cut_off(c):
    f = ph.Frame(c, (0, 1.5), (-1, 1), box=(0, 0, 6.0, 3.6))
    f.axes("t", "s", "s", "", xticks=(0, 0.5, 1, 1.5), yticks=(-1, 0, 1), yticklabels=("", "0", ""), xat=-1, over=(0.2, 0.2))
    for a, b, colour, width, dash in ((0, 0.5, FIRST, 1.4, "solid"), (0.5, 1.5, "muted", 0.7, "dashed")):
        t = np.linspace(a, b, 500)
        c.curve(f.pts(t, np.exp(-t / TAU) * np.cos(TURN * 10 * t)), color=colour, width=width, dash=dash)
    c.segment(f(0.5, -1), f(0.5, 1), color=SECOND, width=1.0)
    c.text(f(0.5, 0.85), "the record stops", pos="right", gap=5, color=SECOND)
    g = ph.Frame(c, (-6, 6), (-0.08, 0.52), box=(8.0, 0, 13.6, 3.6))
    g.axes("", "", "", "", xticks=(-6, -3, 0, 3, 6), yticks=(0,), xat=-0.08, over=(0.2, 0.2))
    x = np.linspace(-6, 6, 900)
    c.curve(g.pts(x, TAU / (1 + (TURN * x * TAU) ** 2)), color="muted", width=1.1, dash="dashed")
    c.curve(g.pts(x, cut_line(x, 0.5, ONE).real), color=FIRST, width=1.5)
    c.label((13.8, 0), r"\nu-\nu_0\ (\mathrm{Hz})", pos="right", gap=3)
    c.text((3.0, 4.2), "(a) the hum", pos="center", gap=0)
    c.text((10.8, 4.2), "(b) the line", pos="center", gap=0)
    c.view(-0.6, 16.0, -0.6, 4.5)
    assert math.isclose(math.exp(-0.5 / TAU), 0.3679, abs_tol=1e-4)
