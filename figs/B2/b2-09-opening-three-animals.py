"""B2, Chapter 9: opening three animals."""

import math

from _b2_09 import (
    GREY,
    INK,
    METAL,
    NITROGEN,
    RIGHT,
    SECOND,
    WATER,
    disc,
    molecule,
    page,
    tint,
    words,
)
from chb.figlib import FULL, figure


@figure("b2-09-opening-three-animals", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Three panels. A fish in water with the molecule NH3, a bird on a roof with the molecule of uric acid, which has four "
            "nitrogen atoms, and a mouse in grass with the molecule of urea, which has two.")
def opening_three_animals(c):
    page(c, FULL, 2.75)
    for k, t in enumerate(("in water: ammonia", "on a roof: uric acid", "in a field: urea")):
        x = 0.2 + 4.42 * k
        c.rounded_rect(x, 0.2, x + 4.2, 6.75, 0.15, color=METAL, width=0.8)
        words(c, x + 2.1, 0.6, t)
    c.polygon([(0.2, 3.5), (4.4, 3.5), (4.4, 5.9), (0.2, 5.9)], fill=WATER, color=None)
    c.path([(0.2 + 0.05 * i, 5.9 + 0.06 * math.sin(i / 3)) for i in range(85)], color="#60A5FA", width=1.2)
    body = [(2.3 + 1.05 * math.cos(math.radians(a)), 4.7 + 0.42 * math.sin(math.radians(a))) for a in range(0, 360, 8)]
    c.polygon([(3.2, 4.7), (3.85, 5.15), (3.7, 4.7), (3.85, 4.25)], fill=tint(SECOND, 0.4), color=INK, width=1.0)
    c.polygon([(2.1, 5.08), (2.5, 5.4), (2.85, 5.05)], fill=tint(SECOND, 0.4), color=INK, width=1.0)
    c.polygon(body, fill=tint(SECOND, 0.6), color=INK, width=1.1)
    c.circle((1.6, 4.8), 0.07, fill=INK, color=INK)
    c.path([(1.88 + 0.12 * math.cos(math.radians(a)), 4.7 + 0.3 * math.sin(math.radians(a))) for a in range(-80, 81, 10)], color=INK, width=0.9)
    x = 4.62
    c.polygon([(x, 3.5), (x + 4.2, 3.5), (x + 4.2, 4.0), (x + 2.1, 4.55), (x, 4.0)], fill=tint("#DC2626", 0.65), color=INK, width=1.0)
    c.segment((x + 2.0, 4.55), (x + 1.95, 5.0), color=INK, width=1.1)
    c.segment((x + 2.2, 4.55), (x + 2.2, 5.0), color=INK, width=1.1)
    c.polygon([(x + 2.8, 5.15), (x + 3.6, 4.85), (x + 3.5, 5.1), (x + 2.9, 5.4)], fill=tint(INK, 0.4), color=INK, width=1.0)
    c.polygon([(x + 2.1 + 0.85 * math.cos(math.radians(a)), 5.3 + 0.42 * math.sin(math.radians(a))) for a in range(0, 360, 8)], fill=tint(INK, 0.6), color=INK, width=1.1)
    c.polygon([(x + 1.05, 5.85), (x + 0.72, 5.75), (x + 1.05, 5.68)], fill="#F59E0B", color=INK, width=0.8)
    c.circle((x + 1.35, 5.78), 0.32, fill=tint(INK, 0.6), color=INK, width=1.1)
    c.circle((x + 1.25, 5.85), 0.05, fill=INK, color=INK)
    c.path([(x + 1.9, 5.4), (x + 2.3, 5.1), (x + 2.8, 5.25)], color=INK, width=1.0)
    x = 9.04
    c.segment((x, 4.0), (x + 4.2, 4.0), color=RIGHT, width=1.2)
    for i in range(21):
        u = x + 0.1 + 0.2 * i
        c.segment((u, 4.0), (u + 0.08 * (-1) ** i, 4.35 + 0.12 * (i % 3)), color=RIGHT, width=0.9)
    tail_ = [(x + 3.0 + 0.045 * i, 4.35 + 0.12 * math.sin(i / 4)) for i in range(22)]
    c.path(tail_, color=INK, width=1.2)
    c.polygon([(x + 0.75, 4.3), (x + 1.35, 4.8), (x + 1.75, 4.7), (x + 1.75, 4.15), (x + 1.0, 4.15)], fill=tint(GREY, 0.55), color=INK, width=1.1)
    c.polygon([(x + 2.2 + 0.85 * math.cos(math.radians(a)), 4.15 + 0.75 * math.sin(math.radians(a))) for a in range(0, 181, 6)], fill=tint(GREY, 0.55), color=INK, width=1.1)
    c.circle((x + 1.55, 4.9), 0.22, fill=tint(GREY, 0.55), color=INK, width=1.1)
    c.circle((x + 1.2, 4.5), 0.05, fill=INK, color=INK)
    disc(c, (2.3, 2.1), NITROGEN, 0.42)
    c.text((2.3, 2.1), r"$\mathrm{NH_3}$", gap=0, color="#1D4ED8")
    u = [(0, 1), (0, 2), (0.866, 0.5), (0.866, -0.5), (0, -1), (-0.866, -0.5), (-1.732, -1), (-0.866, 0.5), (1.817, -0.809), (2.405, 0), (3.405, 0), (1.817, 0.809)]
    molecule(c, (6.0, 2.62), "C1(=O)C2=C(NC(=O)N1)NC(=O)N2", [(a / 0.8660254, b) for a, b in u], 0.62, [(5, NITROGEN), (8, NITROGEN), (9, NITROGEN), (12, NITROGEN)])
    molecule(c, (10.45, 1.75), "NC(=O)N", [(0, 0), (1, 0.5), (1, 1.5), (2, 0)], 0.8, [(1, NITROGEN), (4, NITROGEN)])
