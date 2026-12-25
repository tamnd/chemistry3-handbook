"""M1, Chapter 11, fig:tac-methyl-away. Why one face of propene fits better, in the usual model: a wall beside the metal pushes the chain to one side, and the methyl group of the new monomer goes to the other side."""

from _m1_11 import CRYSTAL, GREY, ONE, cross, flat, hook, page, panel, tint, words
from chb.figlib import FULL, figure


@figure("m1-11-methyl-points-away", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Two panels with a violet metal atom, a grey wall above right and a chain that leans to the left. Left panel: the methyl group of the monomer points down, away from the chain, with a green hook. Right panel: it points up into the chain, with a red cross.")
def methyl_points_away(c):
    page(c, FULL, 2.9)
    for x0, good in ((0.15, True), (6.95, False)):
        panel(c, x0, 0.9, x0 + 6.35, 7.0, k=0.97)
        m = (x0 + 1.5, 3.3)
        c.polygon([(x0 + 0.35, 4.7), (x0 + 1.75, 4.7), (x0 + 1.75, 6.55), (x0 + 0.35, 6.55)], fill=tint(GREY, 0.7), color=GREY, width=1.1)
        words(c, x0 + 1.05, 5.62, "wall")
        way = [(m[0] + 1.2, 4.5), (x0 + 3.25, 5.4), (x0 + 4.35, 5.4), (x0 + 4.9, 6.2)]
        c.path([m, *way], color="ink", width=1.8)
        for p in way:
            c.circle(p, 0.14, fill="#4B5563", color="white", width=0.4)
        words(c, x0 + 5.2, 6.2, "chain", pos="right")
        a, b = (m[0] + 1.6, 3.0), (m[0] + 2.75, 3.0)
        c.segment(m, (a[0] - 0.1, a[1] + 0.02), color=ONE, width=1.3, dash="dashed")
        for t in (-0.06, 0.06):
            c.segment((a[0], a[1] + t), (b[0], b[1] + t), color=ONE, width=1.5)
        q = (b[0] + 0.55, b[1] + (-0.95 if good else 1.2))
        c.segment(b, q, color=ONE, width=1.6)
        for p in (a, b):
            c.circle(p, 0.14, fill=ONE, color="white", width=0.4)
        c.circle(q, 0.36, fill=ONE, color="white", width=0.6)
        words(c, q[0] + 0.45, q[1], "CH$_3$", pos="right", colour=ONE)
        c.circle(m, 0.38, fill=CRYSTAL, color="white", width=0.6)
        words(c, m[0], 2.55, "metal", colour=CRYSTAL)
        (hook if good else cross)(c, x0 + 0.55, 1.4)
        words(c, x0 + 0.95, 1.4, "room on this side" if good else "it meets the chain", pos="right")
    words(c, 0.2, 0.4, "a flat drawing of a model", pos="right", colour=GREY)
