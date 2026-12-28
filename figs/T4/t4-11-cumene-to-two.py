"""T4, Chapter 11, fig:btx-cumene-to-two. Benzene and propene, cumene, phenol and propanone, with the atoms in colour. No conditions."""

from _t4_11 import FULL, GREY, OXY, RING, arrow, bond, f, figure, hexa, page, words

H = 2.55
BRANCH = "#6D28D9"


def branch(c, at, a, colour, top=""):
    """The middle carbon of the branch at the angle a of the ring, with its two CH3. Gives its place."""
    m = at(a, 0.72)
    c.segment(at(a), (m[0], m[1] - 0.17), width=1.2)
    c.text(m, f("C") if top else f("CH"), pos="center", color=colour, gap=0)
    return m


@figure("t4-11-cumene-to-two", size=(FULL, H), kind="structure",
        alt="Benzene in green and propene in violet join to cumene, a green ring with a violet branch of three carbon atoms. Then oxygen, O2 in red, comes in. Phenol leaves, the green ring with a red OH, "
            "and propanone, the violet three carbon atoms with a red O.")
def draw(c):
    page(c, FULL, H)
    y = 3.9
    hexa(c, 0.9, y, 0.55, turn=30, colour=RING, width=1.7)
    c.text((1.95, y), "$+$", pos="center")
    c.text((3.05, y), f("C3H6"), pos="center", color=BRANCH)
    words(c, 0.95, 2.5, "benzene", colour=RING)
    words(c, 3.05, 2.5, "propene", colour=BRANCH)
    arrow(c, [(3.75, y), (4.75, y)], colour="ink")
    x = 6.1
    at = hexa(c, x, y - 0.3, 0.55, turn=30, colour=RING, width=1.7)
    m = branch(c, at, 90, BRANCH)
    for s, t in ((-1, "H3C"), (1, "CH3")):
        c.segment((m[0] + 0.24 * s, m[1] + 0.06), (m[0] + 0.5 * s, m[1] + 0.3), color=BRANCH, width=1.2)
        c.text((m[0] + 0.52 * s, m[1] + 0.42), f(t), pos="right" if s > 0 else "left", color=BRANCH, gap=0)
    words(c, x, 2.5, "cumene")
    arrow(c, [(7.5, y), (9.0, y)], colour="ink")
    c.text((8.2, y + 0.38), f("O2"), pos="center", color=OXY)
    at = hexa(c, 10.1, y - 0.2, 0.55, turn=30, colour=RING, width=1.7)
    c.segment(at(90), at(90, 0.4), width=1.2)
    c.text(at(90, 0.6), f("OH"), pos="center", color=OXY)
    c.text((11.2, y), "$+$", pos="center")
    px, py = 12.4, y - 0.1
    c.text((px, py), f("C"), pos="center", color=BRANCH, gap=0)
    bond(c, (px, py + 0.18), (px, py + 0.62), 2, colour="ink")
    c.text((px, py + 0.82), f("O"), pos="center", color=OXY, gap=0)
    for s, t in ((-1, "H3C"), (1, "CH3")):
        c.segment((px + 0.17 * s, py - 0.1), (px + 0.48 * s, py - 0.32), color=BRANCH, width=1.2)
        c.text((px + 0.55 * s, py - 0.55), f(t), pos="center", color=BRANCH, gap=0)
    words(c, 10.1, 2.5, "phenol", colour=RING)
    words(c, 12.4, 2.5, "propanone", colour=BRANCH)
    for x0, x1, t in ((0.3, 7.0, "step 1: the ring gets a branch"), (7.6, 13.3, "step 2: air parts the two")):
        c.path([(x0, 1.75), (x0, 1.6), (x1, 1.6), (x1, 1.75)], color=GREY, width=0.9)
        words(c, (x0 + x1) / 2, 1.1, t, colour="mutedtext")
