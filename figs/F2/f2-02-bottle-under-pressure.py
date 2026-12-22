"""F2, Chapter 2, fig:lbl-bottle-under-pressure. The gas bottle, and what warmth does to a spray can."""

import random

from _f2_ghs import pictogram
from _f2_label import LIQUID, STEEL, tint

from chb.figlib import FULL, figure

COLOURS = "real"
PUSH = "#B3471B"


def spray(c, n, level, arrow, words, seed):
    """A can cut open: a liquid, and n counters of its vapour above it."""
    w, h = 1.9, 3.4
    c.rounded_rect(-w / 2, 0, w / 2, h, 0.12, fill="white", color=STEEL, width=2.2)
    c.path([(-w / 2 + 0.06, 0.06), (w / 2 - 0.06, 0.06), (w / 2 - 0.06, level), (-w / 2 + 0.06, level)], closed=True, fill=tint(LIQUID, 0.55), color=None)
    c.rounded_rect(-0.2, h, 0.2, h + 0.4, 0.04, fill="white", color="ink", width=0.8)
    rnd = random.Random(seed)
    put = []
    while len(put) < n:
        p = (rnd.uniform(-w / 2 + 0.22, w / 2 - 0.22), rnd.uniform(level + 0.18, h - 0.22))
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 0.27 ** 2 for q in put):
            put.append(p)
    for p in put:
        c.circle(p, 0.085, fill=LIQUID, color=None)
    for y in (2.3, 3.0):
        for s in (-1, 1):
            c.arrow((s * (w / 2 + 0.08), y), (s * (w / 2 + 0.08 + arrow), y), color=PUSH, width=1.4)
    c.text((0, -0.35), words, gap=0)


@figure("f2-02-bottle-under-pressure", size=(FULL, 2.1), panels=3, kind="drawing",
        alt="A: the pictogram with the gas cylinder. B: a spray can cut open at 20 °C, with liquid at the bottom, eight dots of vapour above it "
            "and short arrows that push on the wall. C: the same can at 50 °C: a little less liquid, sixteen dots and longer arrows.")
def under_pressure(a, b, d):
    for c in (a, b, d):
        c.view(-2.15, 2.15, -0.6, 4.0)
    pictogram(a, 0, 1.95, 1.6, "GHS04")
    spray(b, 8, 1.35, 0.4, "20 °C", 3)
    spray(d, 16, 1.2, 0.85, "50 °C", 5)
    a.caption, b.caption, d.caption = "gas under pressure", "a can in the shade", "a can in the heat"
