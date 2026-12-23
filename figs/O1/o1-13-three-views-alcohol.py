"""O1, Chapter 13, fig:oxy-three-views. A drop of ethanol that dries on a hand, in three views."""

import math

from _o1_13 import tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

SKIN, GREY, RED = "#E8B796", "#6B7280", "#D9534F"


def ethanol(c, x, y, deg, s=0.62):
    """A molecule as a small model: two carbon balls, an oxygen ball and the hydrogen atom of the OH."""
    a = math.radians(deg)
    u, n = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
    at = lambda p, q: (x + s * (p * u[0] + q * n[0]), y + s * (p * u[1] + q * n[1]))
    spots = [at(-1.1, -0.15), at(0, 0.25), at(1.05, -0.2), at(1.75, 0.3)]
    for p, r, colour in ((spots[3], 0.24, "white"), (spots[0], 0.5, GREY), (spots[1], 0.5, GREY), (spots[2], 0.42, RED)):
        c.circle(p, r * s / 0.62, fill=colour, color="ink", width=0.6)
    return spots


@figure("o1-13-three-views-alcohol", size=(FULL, 2.55), panels=3, kind="three-views",
        alt="Three views of a drop of ethanol that dries. What you see: a small drop on a finger, with vapour that rises from it. What the "
            "particles do: molecules lie close together at the bottom, and three fly off with all their bonds whole. What the symbols say: "
            "the formula of ethanol as a liquid, an arrow, and the same formula as a gas.")
def three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=10.0)
    ch.conserved({"C2H6O": 1}, {"C2H6O": 1})
    # the finger, with its nail on the far side, and the drop
    see.path([(0.0, 1.2), (6.6, 1.2), (8.6, 1.6), (9.3, 2.9), (8.6, 4.1), (6.6, 4.5), (0.0, 4.5)], fill=SKIN, color="ink", width=1.0, smooth=True)
    for x in (2.9, 3.25):
        see.path([(x, 1.35), (x + 0.15, 1.9), (x, 2.5)], color=tint("#7A4A21", 0.3), width=0.7, smooth=True)
    drop = [(5.0 + 1.5 * math.cos(t), 4.45 + (0.95 * math.sin(t))) for t in [math.pi * k / 24 for k in range(25)]]
    see.polygon(drop, fill="#CFE6F2", color="ink", width=1.0)
    see.path([(4.25, 4.95), (4.6, 5.15)], color="white", width=1.6)
    for x in (4.0, 5.0, 6.0):
        see.path([(x + 0.28 * math.sin(2.4 * h), 5.9 + 0.75 * h - 0.25 * abs(x - 5)) for h in [k / 10 for k in range(28)]], color="muted", width=0.9, arrow="->")
    see.text((5.0, 8.9), "cool, and gone soon")
    do.segment((0.3, 4.75), (9.7, 4.75), color="light", width=0.7, dash="dashed")
    for x, y, deg in ((1.5, 1.2, 10), (4.4, 1.1, 170), (7.5, 1.3, 25), (2.0, 2.9, 200), (5.2, 2.85, 15), (8.3, 3.1, 160), (3.4, 4.0, 5), (6.6, 4.1, 185)):
        ethanol(do, x, y, deg)
    for x, y, deg in ((2.0, 6.7, 40), (5.3, 8.0, 100), (8.1, 6.3, 200)):
        ethanol(do, x, y, deg)
        do.path([(x + 0.9, y + 0.75), (x + 1.35, y + 1.7)], color="accent", width=1.0, arrow="->")
    symbols.label((5, 7.7), r"\mathrm{CH_3CH_2OH}\,(\ell)", pos="center")
    symbols.path([(5, 6.5), (5, 4.6)], width=0.9, arrow="->")
    symbols.label((5, 3.4), r"\mathrm{CH_3CH_2OH}\,(\mathrm{g})", pos="center")
    symbols.text((5, 1.7), "the same molecule")
