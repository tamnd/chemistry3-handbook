"""Q1, Chapter 3, fig:ope-three-views-one-electron. One dot on a screen, the wave behind two slits, and the area that is a chance."""

import math

from _q1_03 import INK, PLUS, SQUARE, W95, electron, text, tint

from chb.figlib import BACK, FILL, figure
from chb.figlib.particles import three_views

H = 2.3
NIGHT = "#0B1020"


def pattern(u):
    return math.cos(math.pi * 5 * u) ** 2 * math.exp(-((u / 0.33) ** 2))


@figure("q1-03-three-views-one-electron", size=(W95, H), kind="three-views", panels=3,
        alt="Three views. What you see: a dark screen with one bright dot. What the particles do: rings of waves leave two slits, and behind them stands a curve with stripes. What the symbols say: a hill with a narrow "
            "filled strip under it, and the sign that the chance is the area under the square of psi from a to b.")
def views(see, do, symbols):
    three_views(see, do, symbols, height=9.0)
    see.path([(1.2, 1.5), (8.8, 1.5), (8.8, 8.2), (1.2, 8.2)], closed=True, color=None, fill=NIGHT, layer=FILL)
    see.circle((6.1, 5.3), 0.2, color=None, fill="#F1F6FF")
    text(see, 5, 0.7, "one dot", INK)
    for a, b in ((0.8, 3.3), (3.9, 6.1), (6.7, 8.8)):
        do.segment((3.0, a), (3.0, b), color=INK, width=2.4)
    for y in (3.6, 6.4):
        for r in (0.9, 1.8, 2.7):
            do.arc((3.0, y), r, -62, 62, color=tint(PLUS, 0.35), width=1.0)
    electron(do, 1.2, 5.0, 0.32)
    do.arrow((1.6, 5.0), (2.6, 5.0), color=INK, width=0.9)
    pts = [(6.6 + 2.4 * pattern(u), 5.0 + 7.4 * u) for u in [k / 200 - 0.5 for k in range(201)]]
    do.path([(6.6, 1.3), *pts, (6.6, 8.7)], closed=True, color=None, fill=tint(SQUARE, 0.75), layer=FILL)
    do.path(pts, color=SQUARE, width=1.3)
    do.segment((6.6, 1.0), (6.6, 8.9), color=INK, width=1.0)
    g = lambda x: 3.0 * math.exp(-((x - 5.0) / 2.1) ** 2)
    symbols.path([(1.0 + 0.04 * k, 4.9 + g(1.0 + 0.04 * k)) for k in range(201)], color=SQUARE, width=1.6)
    symbols.path([(5.7, 4.9), *[(5.7 + 0.05 * k, 4.9 + g(5.7 + 0.05 * k)) for k in range(21)], (6.7, 4.9)], closed=True, color=None, fill=tint(SQUARE, 0.45), layer=FILL)
    symbols.segment((0.9, 4.9), (9.2, 4.9), color=INK, width=0.8, layer=BACK)
    symbols.label((5.7, 4.9), "a", pos="below", gap=3)
    symbols.label((6.7, 4.9), "b", pos="below", gap=3)
    symbols.label((5.0, 2.3), r"\int_a^b \psi^2\,\mathrm{d}x", pos="center", box=(2.4, 1.0))
