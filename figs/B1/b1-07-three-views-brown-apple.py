"""B1, Chapter 7, fig:enz-three-views. A cut apple: the brown face, the enzyme with its copper, the equation of the first step. The second panel is a
drawing and not to scale: the enzyme is about ten times wider than its substrate."""

import math

from _b1 import PROTEIN, STRUT, blob, tint
from chb.figlib import FULL, figure
from chb.figlib.particles import three_views

COLOURS = "real"
COPPER, OXYGEN, CARBON = "#C2703D", "#BE123C", "#374151"


def apple(c, x, y, r, flesh):
    """Half an apple with its cut face to the eye."""
    out = []
    for k in range(120):
        t = 2 * math.pi * k / 120
        q = r * (1 - 0.17 * math.exp(-((t - math.pi / 2) / 0.33) ** 2) - 0.07 * math.exp(-((t - 1.5 * math.pi) / 0.3) ** 2))
        out.append((x + 1.04 * q * math.cos(t), y + q * math.sin(t)))
    c.polygon(out, fill=flesh, color="#B91C1C", width=2.4)
    c.path([(x, y + 0.84 * r), (x + 0.12, y + 1.2 * r)], color="#5B3A1E", width=2.0)
    core = [(x + 0.3 * r * math.sin(t) ** 3 * 1.2, y - 0.04 * r + 0.36 * r * math.cos(t)) for t in (2 * math.pi * k / 60 for k in range(60))]
    c.path(core, color="#A07A4A", width=0.9, closed=True)
    for s in (-1, 1):
        c.path([(x + s * 0.13 * r + 0.07 * r * math.cos(t), y - 0.04 * r + 0.13 * r * math.sin(t)) for t in (2 * math.pi * k / 30 for k in range(30))],
               fill="#4A2C17", color="#4A2C17", closed=True, width=0.5)


def ring(c, x, y, r, ends, quinone=False):
    """A ring of six with R at the lower left and two oxygen atoms at the right."""
    p = [(x + r * math.cos(math.radians(60 * k + 30)), y + r * math.sin(math.radians(60 * k + 30))) for k in range(6)]
    c.path(p, color="ink", width=1.1, closed=True)
    inner = (1, 3) if quinone else (1, 3, 5)
    for k in inner:
        a, b = p[k], p[(k + 1) % 6]
        q = [(x + 0.8 * (u - x), y + 0.8 * (v - y)) for u, v in (a, b)]
        c.segment((q[0][0] * 0.92 + q[1][0] * 0.08, q[0][1] * 0.92 + q[1][1] * 0.08), (q[1][0] * 0.92 + q[0][0] * 0.08, q[1][1] * 0.92 + q[0][1] * 0.08), color="ink", width=1.1)
    for k, a in ((0, 30), (5, -30)):
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        q = (p[k][0] + 0.95 * u[0], p[k][1] + 0.95 * u[1])
        n = (-u[1], u[0])
        for s in ((-0.1, 0.1) if quinone else (0,)):
            c.segment((p[k][0] + s * n[0], p[k][1] + s * n[1]), (p[k][0] + 0.6 * u[0] + s * n[0], p[k][1] + 0.6 * u[1] + s * n[1]), color="ink", width=1.1)
        c.label((q[0] - 0.28, q[1]), r"\mathrm{%s}" % ends, pos="right", gap=0)
    k = 3
    c.segment(p[k], (p[k][0] - 0.6, p[k][1] - 0.35), color="ink", width=1.1)
    c.label((p[k][0] - 0.95, p[k][1] - 0.55), r"\mathrm{R}", pos="center")


@figure("b1-07-three-views-brown-apple", size=(FULL, 2.35), panels=3, kind="three-views",
        alt="Three views of a cut apple. What you see: half of an apple with a pale face, and the same half with a brown face after an hour. What the particles do: "
            "an enzyme with two copper atoms in its pocket, a flat ring with two O H groups, and a molecule of oxygen on the way in. What the symbols say: "
            "two molecules with a ring and two O H groups and one O2 give two rings with two C=O, and two molecules of water.")
def views(see, do, symbols):
    three_views(see, do, symbols, height=9)
    apple(see, 2.9, 6.2, 1.75, "#FBF3D9")
    apple(see, 6.9, 3.0, 1.75, "#C79A5E")
    see.arrow((5.0, 6.2), (6.4, 5.35), color="ink", width=1.2)
    see.text((5.9, 6.1), STRUT + "an hour", pos="right", gap=0)
    # the enzyme and its guests
    blob(do, 3.7, 4.3, 3.1, seed=4, k=0.75)
    do.circle((5.75, 4.5), 1.7, n=60, fill="white", color=PROTEIN, width=0.8)
    do.polygon([(6.3, 6.0), (9.0, 6.0), (9.0, 3.0), (6.3, 3.0)], fill="white", color=None)
    for y in (5.3, 3.7):
        do.circle((4.95, y), 0.72, n=40, fill=COPPER, color="ink", width=0.7)
        do.text((4.95, y), STRUT + "Cu", color="white", size="footnotesize", gap=0)
    for u in (0, 0.62):
        do.circle((8.0 + u, 6.9 - 0.2 * u), 0.42, n=40, fill=OXYGEN, color="ink", width=0.7)
    do.arrow((7.6, 6.35), (6.75, 5.5), color="ink", width=1.2)
    x, y = 8.1, 4.1
    do.polygon([(x + 0.62 * math.cos(math.radians(60 * k + 30)), y + 0.62 * math.sin(math.radians(60 * k + 30))) for k in range(6)], fill=tint(CARBON, 0.45),
               color=CARBON, width=1.2)
    for s in (-1, 1):
        do.segment((x - 0.52, y + 0.31 * s), (x - 1.0, y + 0.58 * s), color=CARBON, width=1.6)
        do.circle((x - 1.05, y + 0.6 * s), 0.27, n=30, fill=OXYGEN, color="ink", width=0.6)
    do.text((8.0, 8.1), STRUT + "oxygen", gap=0)
    do.text((8.1, 1.75), STRUT + "substrate", gap=0)
    do.text((3.0, 2.35), STRUT + "enzyme", color=PROTEIN, gap=0)
    # the equation of the first step
    symbols.label((1.0, 6.9), r"2", pos="center")
    ring(symbols, 3.1, 6.9, 0.85, "OH")
    symbols.label((6.0, 6.9), r"+\;\mathrm{O_2}", pos="right", gap=0)
    symbols.arrow((5.0, 5.35), (5.0, 4.15), color="ink", width=1.2)
    symbols.label((1.0, 2.6), r"2", pos="center")
    ring(symbols, 3.1, 2.6, 0.85, "O", quinone=True)
    symbols.label((5.6, 2.6), r"+\;\mathrm{2\,H_2O}", pos="right", gap=0)
