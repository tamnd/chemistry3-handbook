"""B1, Chapter 10, fig:swe-coat. A membrane with two proteins and their chains of sugar, 3 million times larger. The number and the places of the chains are invented."""

import numpy as np
from _b1 import page
from _b1_10 import ALPHA, BETA, CENTRE, GREY, OTHER, arrow, polar, ruler, say, tile
from chb.figlib import FULL, figure

H, NM = 3.45, 0.3                                          # NM: cm for one nanometre, 3 million times larger
UNIT = 0.5 * NM
PROTEIN, LIPID = "#0F766E", "#B7791F"
STEM = (BETA, BETA, CENTRE)


def chain(c, p, angle, rng):
    """A branched chain of ten units: a stem of three, then two arms with three and four."""
    at = np.asarray(p, float) + UNIT * polar(angle)
    for k in range(3):
        tile(c, at, UNIT / 2, angle, GREY, STEM[k], width=0.3)
        at = at + UNIT * polar(angle)
    for s, n in ((-1, 3), (1, 4)):
        a, q = angle + s * (38 + rng.uniform(-6, 6)), at - UNIT * polar(angle)
        for k in range(n):
            q = q + UNIT * polar(a - s * 6 * k)
            tile(c, q, UNIT / 2, a, GREY, (CENTRE, BETA, OTHER, ALPHA)[k], width=0.3)


@figure("b1-10-sugar-coat", size=(FULL, H), kind="drawing",
        alt="A cut through the outside of a cell. Below a membrane, a double row of lipids 4 nanometres thick. Two proteins stand in it. One is long and reaches about 20 nanometres outward, and eight short branched chains of small coloured hexagons stand on both of its sides. The other one is round and carries three such chains. A ruler shows 10 nanometres.")
def f(c):
    page(c, FULL, H)
    rng = np.random.default_rng(10)
    top, low = 2.2, 2.2 - 4 * NM
    for x in np.arange(0.35, 13.3, 0.24):
        if abs(x - 4.0) < 0.42 or abs(x - 9.3) < 0.75:
            continue
        for y, s in ((top - 0.08, -1), (low + 0.08, 1)):
            for d in (-0.04, 0.04):
                c.segment((x + d, y), (x + d, y + s * 0.47), color=LIPID, width=0.5)
            c.circle((x, y), 0.09, color="white", width=0.3, fill=LIPID)
    y = np.linspace(low - 0.25, top + 20 * NM, 60)
    mid = 4.0 + 0.22 * np.sin((y - top) * 1.3) * (y > top)
    half = 0.27 + 0.09 * np.sin(y * 4.2)
    c.polygon(np.concatenate([np.column_stack([mid - half, y]), np.column_stack([mid + half, y])[::-1]]), color=PROTEIN, width=0.8, fill="#CFE7E3")
    for k in range(8):
        j = int(np.interp(top + 0.75 + 0.7 * k, y, np.arange(60)))
        s = 1 if k % 2 == 0 else -1
        chain(c, (mid[j] + s * half[j], y[j]), (12 if s > 0 else 168) + s * rng.uniform(-8, 22), rng)
    t = np.linspace(0, 2 * np.pi, 80)[:-1]
    r = 1.0 + 0.05 * np.sin(5 * t)
    c.polygon(np.column_stack([9.3 + 0.62 * r * np.cos(t), 1.95 + 1.35 * r * np.sin(t)]), color=PROTEIN, width=0.8, fill="#CFE7E3")
    for a in (35, 88, 148):
        p = np.array([9.3 + 0.62 * np.cos(np.radians(a)), 1.95 + 1.35 * np.sin(np.radians(a))])
        chain(c, p, 90 + 0.75 * (a - 90), rng)
    say(c, 13.25, 8.2, "3 million times larger", GREY, "left")
    ruler(c, 10.2, 7.1, NM, 10, "10 nm")
    say(c, 6.35, 7.0, "protein", PROTEIN, "right")
    arrow(c, (6.25, 7.0), (4.35, 7.45), PROTEIN, 0.7)
    say(c, 6.35, 5.2, "a chain of ten sugar units", "ink", "right")
    arrow(c, (6.25, 5.2), (5.35, 5.3), "ink", 0.7)
    c.path([(11.9, low), (11.9, top)], color="white", width=5)
    c.path([(11.9, low), (11.9, top)], color="ink", width=0.9, arrow="<->")
    say(c, 11.9, top + 0.35, "membrane, 4 nm", LIPID)
    say(c, 0.2, top + 0.4, "outside", GREY, "right")
    say(c, 0.2, low - 0.4, "inside", GREY, "right")
