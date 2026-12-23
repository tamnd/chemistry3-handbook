"""S14, Chapter 3, fig:brg-problem-two-boxes. Two boxes to count: corners and centre, and corners and faces."""

from _s14_03 import MINUS, PLACES, PLUS, STEEL, STRUT, View, cube, page

from chb.figlib import FULL, figure


@figure("s14-03-problem-two-boxes", size=(FULL, 2.4), kind="crystal",
        alt="Two boxes. Box A has a large blue ball on each corner and one small red ball in the centre. Box B has equal grey balls on each corner and in the middle of each face.")
def two_boxes(c):
    page(c, FULL, 2.4)
    for x, name, kinds in ((3.3, "A", (("corners", MINUS, 0.36), ("centre", PLUS, 0.25))), (10.0, "B", (("corners", STEEL, 0.32), ("faces", STEEL, 0.32)))):
        v = View(x, 3.15, 1.5, az=24, el=16)
        cube(c, v, (-1, -1, -1), (1, 1, 1))
        balls = [(v.depth(tuple(q - 1 for q in p)), tuple(q - 1 for q in p), colour, r) for place, colour, r in kinds for p in PLACES[place]]
        for _, p, colour, r in sorted(balls):
            c.circle(v(p), r, color="white", width=0.7, fill=colour)
        c.text((x - 2.7, 5.4), STRUT + name, size="Large")
    c.circle((5.75, 0.95), 0.2, color="white", width=0.6, fill=MINUS)
    c.label((6.05, 0.95), r"\mathrm{X^{-}}", pos="right", gap=0)
    c.circle((5.75, 0.4), 0.14, color="white", width=0.6, fill=PLUS)
    c.label((6.05, 0.4), r"\mathrm{M^{+}}", pos="right", gap=0)
