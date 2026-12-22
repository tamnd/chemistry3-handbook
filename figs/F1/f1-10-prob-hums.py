"""F1, Chapter 10, fig:wav-prob-hums. Three hums, and their three spectra in another order."""

import math

import numpy as np

from _f1_10 import FIRST, SUM, TURN

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

HUMS = {"A": ([10], 0.6), "B": ([20], 0.08), "C": ([10, 14], 0.6)}
ORDER = (("1", "C"), ("2", "A"), ("3", "B"))
assert round(1 / (math.pi * 0.08), 1) == 4.0 and round(1 / (math.pi * 0.6), 1) == 0.5


def size(nu, name):
    tones, tau = HUMS[name]
    return sum(1 / len(tones) / (1 + (TURN * (nu - f) * tau) ** 2) for f in tones)


@figure("f1-10-prob-hums", size=(FULL, 3.5), kind="graph",
        alt="Left: three hums over 1 s. A swings ten times and fades slowly. B swings faster and is gone after 0.3 s. C swells and gets weak four times in "
            "a second. Right: three spectra from 0 to 30 Hz. 1 has two narrow lines at 10 and 14 Hz, 2 has one narrow line at 10 Hz, and 3 has one "
            "broad line at 20 Hz.")
def prob_hums(c):
    t, nu = np.linspace(0, 1, 900), np.linspace(0, 30, 1200)
    for k, name in enumerate("ABC"):
        y0 = 2.9 * (2 - k)
        f = ph.Frame(c, (0, 1), (-1, 1), box=(0, y0, 6.2, y0 + 2.0))
        tones, tau = HUMS[name]
        c.segment(f(0, 0), f(1.03, 0), color="muted", width=0.6)
        c.curve(f.pts(t, np.exp(-t / tau) * sum(np.cos(TURN * q * t) for q in tones) / len(tones)), color=FIRST, width=1.0)
        c.text((-0.35, y0 + 1.0), name, pos="left", gap=2)
        g = ph.Frame(c, (0, 30), (0, 1), box=(8.2, y0, 13.6, y0 + 2.0))
        c.path([g(0, 0), g(31, 0)], width=0.8)
        number, whose = ORDER[k]
        c.curve(g.pts(nu, size(nu, whose)), color=SUM, width=1.3)
        c.text((7.85, y0 + 1.0), number, pos="left", gap=2)
        for v in (0, 10, 20, 30):
            c.tick(g(v, 0), (0, 1))
            if k == 2:
                c.text(g(v, 0), str(v), pos="below", gap=4, tick=True)
        for v in (0, 0.5, 1):
            c.tick(f(v, 0), (0, 1))
            if k == 2:
                c.text(f(v, -1), f"{v:g}", pos="below", gap=4, tick=True)
    c.label((6.35, -0.35), r"t\ (\mathrm{s})", pos="right", gap=0)
    c.label((13.85, -0.35), r"\nu\ (\mathrm{Hz})", pos="right", gap=0)
    c.view(-0.9, 15.4, -0.8, 8.0)
