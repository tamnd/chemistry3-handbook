"""E1, Chapter 3, fig:tee-cell. One cell of hydroxyapatite from the measured places of its atoms, from the top and from the side."""

import math

from _e1 import page, tint
from _e1_03 import APATITE, CALCIUM, HYDROXIDE, PHOSPHATE, STRUT, place

from chb.figlib import FULL, figure

S = 0.385                                                   # cm for one angstrom
CORNERS = ((0, 0), (1, 0), (1, 1), (0, 1))

ALL = [(n, (q[0] + i, q[1] + j, q[2] + k)) for n, q in APATITE for i in (-2, -1, 0, 1, 2) for j in (-2, -1, 0, 1, 2) for k in (-1, 0, 1)]
gap = lambda p, q: math.dist(place(p), place(q))
GROUPS = [(q, [r for m, r in ALL if m[0] == "O" and gap(q, r) < 1.7]) for n, q in ALL if n == "P" and all(-1.1 < v < 1.4 for v in q[:2]) and 0 <= q[2] <= 1]
assert all(len(near) == 4 for _, near in GROUPS)
inside = lambda q: all(-0.02 <= v <= 1.02 for v in q)


def ring(x, y, z):
    """The three calcium ions around the pipe through (x, y) at one height."""
    out = [q for n, q in ALL if n == "Ca2" and abs(q[2] - z) < 0.01 and gap((q[0], q[1], 0), (x, y, 0)) < 2.6]
    assert len(out) == 3
    return out


@figure("e1-03-apatite-cell", size=(FULL, 2.6), kind="crystal",
        alt="One cell of the crystal twice. Seen along its long direction it is a rhombus: a hydroxide ion stands at each corner, with two triangles of calcium ions around "
            "it, and phosphate groups lie between. Seen from the side the hydroxide ions make a row, like balls in a pipe, and the triangles are flat lines.")
def cell(c):
    page(c, FULL, 2.6)
    def calcium(p):
        c.circle(p, 0.17, color=CALCIUM, fill=tint(CALCIUM, 0.55), width=0.8)
    def phosphate(at, q, near):
        for r in near:
            c.segment(at(q), at(r), color=PHOSPHATE, width=1.4)
            c.circle(at(r), 0.1, color=PHOSPHATE, fill="white", width=0.8)
        c.circle(at(q), 0.13, color=PHOSPHATE, fill=PHOSPHATE, width=0.6)
    def hydroxide(p):
        c.circle(p, 0.22, color=HYDROXIDE, fill=tint(HYDROXIDE, 0.6), width=0.9)
    top = lambda q: (3.0 + S * place(q)[0], 1.85 + S * place(q)[1])
    c.path([top((*q, 0)) for q in CORNERS], closed=True, color="muted", width=0.8)
    for q, near in GROUPS:
        if inside(q):
            phosphate(top, q, near)
    for n, q in ALL:
        if n == "Ca1" and inside(q):
            calcium(top(q))
    for x, y in CORNERS:
        for z in (0.25, 0.75):
            three = [top(q) for q in ring(x, y, z)]
            c.path(three, closed=True, color=CALCIUM, width=0.8, dash="dashed" if z > 0.5 else None)
            for p in three:
                calcium(p)
        hydroxide(top((x, y, 0)))
    # from the side: a slice through two pipes, 2.6 angstrom to the front and to the back
    side = lambda q: (8.75 + S * place(q)[0], 2.25 + S * 6.8745 * q[2])
    c.path([side((x, 0, z)) for x, z in CORNERS], closed=True, color="muted", width=0.8)
    for q, near in GROUPS:
        if abs(place(q)[1]) < 2.6 and -0.05 <= place(q)[0] / 9.4166 <= 1.05:
            phosphate(side, q, near)
    for x in (0, 1):
        for z in (0.25, 0.75):
            three = sorted(side(q) for q in ring(x, 0, z))
            c.segment(three[0], three[-1], color=CALCIUM, width=0.8)
            for p in three:
                calcium(p)
        for z in (0.1979, 0.6979):
            hydroxide(side((x, 0, z)))
    c.text((3.9, 6.25), STRUT + "along the pipe")
    c.text((10.55, 6.25), STRUT + "from the side, a slice")
    for x, colour, words in ((0.9, HYDROXIDE, r"hydroxide, $\mathrm{OH^-}$"), (5.2, CALCIUM, r"calcium, $\mathrm{Ca^{2+}}$"), (9.3, PHOSPHATE, r"phosphate, $\mathrm{PO_4^{3-}}$")):
        c.circle((x, 0.35), 0.17, color=colour, fill=tint(colour, 0.55) if colour != PHOSPHATE else colour, width=0.8)
        c.text((x + 0.3, 0.35), STRUT + words, pos="right", gap=0)
