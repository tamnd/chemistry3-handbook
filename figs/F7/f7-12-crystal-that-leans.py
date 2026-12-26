"""F7, Chapter 12, fig:brk-leans. A cell of barium titanate, regular and with the titanium ion out of the middle."""

import itertools

from _f7_11 import arrow3, cube
from _f7_12 import DARK, TURN, WRONG, ball, bond, page, paint

from chb.figlib import FULL, figure

FACES = tuple(tuple(s * (j == k) for j in range(3)) for k in range(3) for s in (1, -1))


@figure("f7-12-crystal-that-leans", size=(FULL, 2.9), kind="crystal",
        alt="Two cells. Each has eight barium ions at the corners, six oxygen ions at the middles of the faces and a titanium ion inside. Left, the titanium ion sits at the centre. Right, the cell is a little taller and the titanium ion has moved up toward the oxygen ion on top, with an arrow for the electric moment. A list of the three kinds of ions stands between them.")
def cells(c):
    page(c, FULL, 2.9)
    for x, up in ((2.5, 0.0), (10.9, 0.24)):
        v = (28, 16, 1.32, (x, 4.05))
        tall = 1.05 if up else 1.0

        def put(p, tall=tall):
            return p[0], p[1], p[2] * tall
        parts = cube(c, v, 1.0, color="#94A3B8", width=1.0)
        for p in itertools.product((1, -1), repeat=3):
            parts += ball(c, v, put(p), 0.17, fill="#86EFAC", edge="#15803D")
        ti = (0, 0, up)
        for p in FACES:
            parts += bond(c, v, ti, put(p), color="#CBD5E1", width=1.4) + ball(c, v, put(p), 0.15, fill="#FCA5A5", edge="#B91C1C")
        parts += ball(c, v, ti, 0.2, fill="#94A3B8", edge=DARK)
        paint(parts)
        if up:
            paint(arrow3(c, (0, 0, 1, (12.9, 4.0)), (0, 0, -0.7), (0, 0, 1.5), color=WRONG, width=2.4))
        c.text((x, 0.95), ("the centre is there", "the centre is lost")[up > 0], size="small", tick=True)
        c.text((x, 0.4), "one shape" if not up else "one of six ways", size="small", color="mutedtext", tick=True)
    for y, fill, edge, r, word in ((5.3, "#86EFAC", "#15803D", 0.2, r"\mathrm{Ba^{2+}}"), (4.5, "#94A3B8", DARK, 0.24, r"\mathrm{Ti^{4+}}"), (3.7, "#FCA5A5", "#B91C1C", 0.18, r"\mathrm{O^{2-}}")):
        c.circle((6.05, y), r, fill=fill, color=edge, width=0.9)
        c.label((6.45, y), word, pos="right", gap=0, size="small")
    c.arrow((5.7, 2.6), (7.5, 2.6), color=TURN, width=1.6)
    c.text((6.6, 2.15), "cooler", size="small")
