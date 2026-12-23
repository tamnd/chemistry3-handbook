"""O1, Chapter 9, fig:eli-three-views. Ethoxide and 2-bromo-2-methylpropane: the balloon, the particles, the equation."""

import math

import numpy as np
from _o1_09 import CENTRE, GO, IN, OUT, arrow, ball, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("o1-09-three-views-elimination", size=(FULL, 2.5), panels=3, kind="three-views",
        alt="Three views of the elimination. What you see: a tube with a clear liquid and a balloon on top that fills. What the particles do: an "
            "ethoxide ion with a blue oxygen ball touches a hydrogen atom of a methyl group, and on the other side the brown bromine "
            "ball leaves the central carbon atom. What the symbols say: C4H9Br and C2H5O minus give C4H8, C2H5OH and Br minus.")
def three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=10.0)
    ch.conserved({"C4H9Br": 1, "C2H5O-": 1}, {"C4H8": 1, "C2H5OH": 1, "Br-": 1})
    r = 0.8
    low = [(5 + r * math.cos(t), 1.6 + r * math.sin(t)) for t in np.linspace(math.pi, 2 * math.pi, 30)]
    see.path([(5 - r, 2.9), *low, (5 + r, 2.9)], closed=True, fill=tint("#E9C46A", 0.72), color=None)
    see.path([(5 - r, 5.0), *low, (5 + r, 5.0)], color="ink", width=1.2)
    see.polygon([(4.1, 4.8), (5.9, 4.8), (5.3, 5.5), (4.7, 5.5)], fill=tint("#E9A23B", 0.4), color="ink", width=1.0)
    see.path([(5 + 1.75 * math.sin(t) * (1 - 0.18 * math.cos(t)), 7.35 - 1.95 * math.cos(t)) for t in np.linspace(0.12, 2 * math.pi - 0.12, 80)], closed=True,
             fill=tint("#E9A23B", 0.55), color="ink", width=1.1)
    for x, y in ((4.7, 1.6), (5.3, 2.3), (4.75, 2.6)):
        see.circle((x, y), 0.13, fill="white", color="muted", width=0.6)
    k, m = np.array([6.1, 4.6]), np.array([4.1, 4.6])
    others = [k + [1.6, 1.0], k + [1.75, -0.65]]
    for p in others:
        do.segment(k, p, color="muted", width=1.4)
    do.segment(k, m, color="muted", width=1.4)
    do.segment(k, k + [0.1, -1.9], color="muted", width=1.2, dash="dashed")
    h = [m + [-0.1, 1.15], m + [-1.05, 0.15], m + [-0.55, -0.95]]
    for p in h:
        do.segment(m, p, color="muted", width=1.1)
    for p, colour, size in ((others[0], "#9CA3AF", 0.62), (others[1], "#9CA3AF", 0.62), (m, "#9CA3AF", 0.62), (k, CENTRE, 0.62)):
        ball(do, p, size, colour)
    for p in h[1:]:
        ball(do, p, 0.36, "white")
    ball(do, h[0], 0.4, tint(GO, 0.35))
    ball(do, k + [0.12, -2.3], 0.82, OUT, r"$\mathrm{Br}$")
    o = h[0] + [-0.35, 1.15]
    do.segment(o, o + [-1.2, 0.55], color="muted", width=1.3)
    do.segment(o + [-1.2, 0.55], o + [-2.3, -0.1], color="muted", width=1.3)
    ball(do, o + [-1.2, 0.55], 0.6, "#9CA3AF")
    ball(do, o + [-2.3, -0.1], 0.6, "#9CA3AF")
    ball(do, o, 0.62, IN, r"$\mathrm{O}$")
    arrow(do, k + [1.15, -2.4], k + [2.4, -2.9], OUT, 1.3)
    symbols.label((5, 8.4), r"\mathrm{C_4H_9Br}", pos="center")
    symbols.label((5, 6.9), r"\mathrm{{}+C_2H_5O^-}", pos="center")
    symbols.path([(5, 6.0), (5, 5.0)], width=0.9, arrow="->")
    symbols.label((5, 4.1), r"\mathrm{C_4H_8}", pos="center", color=CENTRE)
    symbols.label((5, 2.7), r"\mathrm{{}+C_2H_5OH}", pos="center")
    symbols.label((5, 1.3), r"\mathrm{{}+Br^-}", pos="center")
