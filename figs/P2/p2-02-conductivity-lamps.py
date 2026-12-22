"""P2, Chapter 2, fig:sol-conductivity-lamps. Three glasses in the same circuit: salt, sugar, ethanoic acid."""

import math

from _p2_02 import ACID, CLEAR, anion, cation, glass, places, sugar, tint

from chb.figlib import FULL, figure
from chb.figlib import elements as el

GLOW = "#E0A100"


@figure("p2-02-conductivity-lamps", size=(FULL, 2.75), panels=3, kind="apparatus",
        alt="Three glasses, each in a circuit with a battery and a lamp. Salt water has free ions and the lamp is "
            "bright. Sugar water has whole molecules and the lamp is dark. In ethanoic acid nearly all molecules are "
            "whole, two ions are free, and the lamp is dim.")
def conductivity_lamps(*panels):
    names = ("salt: bright", "sugar: dark", "ethanoic acid: dim")
    for c, words, rays in zip(panels, names, (10, 0, 4), strict=True):
        glass(c, 0, 0, 7.2, 5.6, 0.86, fill=CLEAR)
        for x in (0.75, 6.45):
            c.polygon([(x - 0.17, 0.7), (x + 0.17, 0.7), (x + 0.17, 6.3), (x - 0.17, 6.3)], fill=tint("muted", 0.35),
                      width=0.5)
        # the circuit: battery at the left, lamp at the right
        c.path([(0.75, 6.3), (0.75, 8.2), (2.1, 8.2)], width=0.8)
        c.path([(2.4, 8.2), (4.5, 8.2)], width=0.8)
        c.segment((2.1, 7.5), (2.1, 8.9), width=0.9)
        c.segment((2.4, 7.85), (2.4, 8.55), width=2.0)
        c.path([(5.9, 8.2), (6.45, 8.2), (6.45, 6.3)], width=0.8)
        strong = {10: 0.35, 4: 0.8, 0: 1.0}[rays]
        c.circle((5.2, 8.2), 0.7, width=0.9, fill="white" if not rays else tint(GLOW, strong))
        for s in (-1, 1):
            c.segment((5.2 - 0.49, 8.2 - 0.49 * s), (5.2 + 0.49, 8.2 + 0.49 * s), width=0.7)
        if rays:
            long = 0.55 if rays == 10 else 0.28
            for turn in (32, 61, 90, 119, 148, 242, 270, 298):
                a = math.radians(turn)
                c.segment((5.2 + 0.95 * math.cos(a), 8.2 + 0.95 * math.sin(a)),
                          (5.2 + (0.95 + long) * math.cos(a), 8.2 + (0.95 + long) * math.sin(a)), color=GLOW,
                          width=1.3 if rays == 10 else 0.7)
        c.text((3.6, -0.75), words)
        c.view(-0.4, 7.6, -1.3, 9.9)
    a, b, d = panels
    spots = places(1.1, 0.1, 6.1, 4.7, [0.34] * 5 + [0.46] * 5, seed=3, gap=0.12)
    for p in spots[:5]:
        cation(a, p, 0.34)
    for p in spots[5:]:
        anion(a, p, 0.46)
    for k, p in enumerate(places(1.1, 0.1, 6.1, 4.7, [0.72] * 5, seed=6, gap=0.04)):
        sugar(b, p, 0.62, 47 * k)
    spots = places(1.1, 0.1, 6.1, 4.7, [0.36, 0.46] + [0.58] * 7, seed=9, gap=0.08)
    for k, p in enumerate(spots[2:]):
        t = math.radians(63 * k)
        q = (p[0] + 0.42 * math.cos(t), p[1] + 0.42 * math.sin(t))
        d.circle(q, 0.2, width=0.5, fill="white")
        d.circle((p[0] - 0.08 * math.cos(t), p[1] - 0.08 * math.sin(t)), 0.42, width=0.5, fill=tint(ACID, 0.35))
    anion(d, spots[1], 0.42, colour=tint(ACID, 0.35))
    cation(d, spots[0], 0.3, colour=el.colour("H"))
