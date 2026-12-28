"""T4, Chapter 11, fig:btx-waste-and-tonnes. Tonnes in a year and E factor, both in steps of ten. Boxes from Sheldon, dots placed by us."""

from _t4_11 import BACK, FULL, GREY, NITRO, PARA, RING, figure, math, page, plot, rect, tint, words

H = 3.6
BOXES = (("oil refining", 6, 8, 0.02, 0.1, GREY), ("base chemicals", 4, 6, 0.2, 5, RING), ("fine chemicals", 2, 4, 5, 50, NITRO), ("medicines", 1, 3, 25, 100, PARA))
DOTS = (("petrol", 7.6, 0.05), ("terephthalic acid", 5.9, 0.4), ("phenol", 5.3, 1.0), ("indigo", 4.4, 3.2), ("a dye for wool", 2.4, 12), ("a medicine", 1.4, 60))


@figure("t4-11-waste-and-tonnes", size=(FULL, H), kind="graph", aspect="auto",
        alt="A map with tonnes in a year from 10 to 100 million to the right and kilograms of waste for one kilogram upward from 0.01 to 100, both in steps of ten. Four boxes go from upper left to lower right: medicines, fine chemicals, base chemicals, oil refining. Six dots with names lie in them.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.8, 1.5, 12.9, 8.3), (1, 8), (-2, 2), xticks=[], yticks=[], xlabel="tonnes of one product in a year (1 Mt is a million tonnes)", ylabel="kilograms of waste for one kilogram")
    for v, t in zip(range(1, 9), ("10", "100", "1000", "10,000", "100,000", "1 Mt", "10 Mt", "100 Mt"), strict=True):
        p = at(v, -2)
        c.segment(p, (p[0], p[1] - 0.1), width=0.9)
        words(c, p[0] - (0.25 if v == 8 else 0), p[1] - 0.35, t)
    for v, t in zip(range(-2, 3), ("0.01", "0.1", "1", "10", "100"), strict=True):
        p = at(1, v)
        c.segment(p, (p[0] - 0.1, p[1]), width=0.9)
        words(c, p[0] - 0.17, p[1], t, pos="left", gap=0)
    for name, a, b, e0, e1, ink in BOXES:
        p, q = at(a, math.log10(e0)), at(b, math.log10(e1))
        rect(c, p[0], p[1], q[0], q[1], ink, 1.0, tint(ink, 0.8), layer=BACK)
    words(c, *at(6.1, -1.85), "oil refining", pos="right", colour="mutedtext", gap=0)
    words(c, *at(6.08, 0.45), "base chemicals", pos="right", colour=RING, gap=0)
    words(c, *at(4.08, 1.45), "fine chemicals", pos="right", colour=NITRO, gap=0)
    words(c, *at(3.08, 1.85), "medicines", pos="right", colour=PARA, gap=0)
    for name, u, e in DOTS:
        p = at(u, math.log10(e))
        c.circle(p, 0.09, color="ink", width=0.8, fill="ink")
        if name in ("terephthalic acid", "phenol"):
            words(c, p[0] - 0.17, p[1], name, pos="left", gap=0)
        elif name == "petrol":
            words(c, p[0] - 0.17, p[1], name, pos="left", gap=0)
        else:
            words(c, p[0] + 0.17, p[1], name, pos="right", gap=0)
