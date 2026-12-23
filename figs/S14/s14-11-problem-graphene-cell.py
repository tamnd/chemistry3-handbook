"""S14, Chapter 11, fig:gia-problem-graphene-cell. The rhomb of a layer of graphite that repeats."""

import math

from _s14_11 import AWAY, CARBON, FLAT, LINE, LONE, MARK, STRUT, inside, line, page, sixes, step, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

B = 1.35                                            # cm on the page for 142 pm


@figure("s14-11-problem-graphene-cell", size=(WIDE, 2.5), kind="crystal",
        alt="A piece of a layer with rings of six. A rhomb is laid over it, with an atom at each of its four corners and one atom inside. One side is marked 246 pm, the angle 60 degrees, and one line between two atoms 142 pm.")
def problem_graphene_cell(c):
    page(c, WIDE, 2.5)
    x0, y0, wide, high = box = (0.05, 1.15, 10.7, 5.1)
    w = B * 3 ** 0.5
    assert round(FLAT * 3 ** 0.5 * 100) == 246
    o = (2.95, y0 + 0.5)
    corner = [o, (o[0] + w, o[1]), (o[0] + 1.5 * w, o[1] + 1.5 * B), (o[0] + 0.5 * w, o[1] + 1.5 * B)]
    c.polygon(corner, fill=tint(MARK, 0.8), color=None)
    knots = [q for q in sixes(B, 13, (o[0] - 2 * w, o[1] - 3 * B)) if inside(q, box, 0.0)]
    for x, y, k in sixes(B, 13, (o[0] - 2 * w, o[1] - 3 * B)):
        for e in AWAY[k]:
            line(c, (x, y), step((x, y), e, B), box, width=1.6)
    c.path(corner, closed=True, color=MARK, width=1.8)
    p = (o[0] + 2 * w, o[1])
    c.segment(p, (p[0], p[1] + B), color=LONE, width=3.2)
    c.text((p[0] + 0.25, p[1] + B / 2), STRUT + "142 pm", pos="right", color=LONE, gap=0)
    for q in knots:
        if inside(q, box, 0.18):
            c.circle(q[:2], 0.17, n=36, fill=CARBON, color="white", width=0.6)
    for q in corner:
        assert any(math.dist(q, k[:2]) < 1e-6 for k in knots)
    c.path([(x0, y0), (x0 + wide, y0), (x0 + wide, y0 + high), (x0, y0 + high)], closed=True, color="muted", width=0.7)
    ph.dimension(c, (o[0], 0.8), (o[0] + w, 0.8), None)
    c.text((o[0] + w / 2, 0.38), STRUT + "246 pm", color=MARK)
    c.path([step(o, a, 0.62) for a in range(0, 61, 4)], color=MARK, width=1.2)
    c.text(step(o, 28, 1.05), STRUT + "60°", color=MARK)
