"""P9, Chapter 11: strips of paper, the two ways to turn, chains and rings with marked ends."""

from _p9_rcl import (
    AGAINST,
    BLUE,
    DONE,
    FULL,
    GREY,
    INK,
    RED,
    SAME,
    bond,
    chain4,
    chain6,
    coefficient,
    curl,
    figure,
    orbital,
    page,
    pair,
    photon,
    polar,
    ring4,
    ring6,
    star,
    turned,
    way,
    words,
)

COLOURS = "real"                         # the red and the blue side of a strip of paper


def strip(c, x, y, angle, red_up=True, wide=1.7, thick=0.22):
    """A strip of paper seen from its end, with one red and one blue side."""
    for k, color in ((1, RED if red_up else BLUE), (-1, BLUE if red_up else RED)):
        pts = [turned(x, y, u, v, angle) for u, v in ((-wide / 2, 0), (wide / 2, 0), (wide / 2, k * thick), (-wide / 2, k * thick))]
        c.polygon(pts, fill=color, color=INK, width=0.6)


@figure("p9-11-opening-red-on-red", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Two panels with the ends of two strips of paper. Left: both strips lie with the red side up, the arrows turn them against each other, and they end upright with red facing red. Right: one lies with red up and one with blue up, both arrows go like the hands of a clock, and they end upright with red facing red.")
def opening(c):
    """P9, Chapter 11, fig:rcl-opening."""
    page(c, FULL, 2.35)
    for x, red, turns, name in ((3.4, True, (90, -90), "against each other"), (10.1, False, (90, 90), "both the same way")):
        words(c, x, 5.6, name)
        for side, r, t in ((-1, True, turns[0]), (1, red, turns[1])):
            u = x + 1.35 * side
            strip(c, u, 3.95, 0, r)
            curl(c, u, 3.75, t > 0, r=1.0, color=INK, a=125, b=55)
            strip(c, x + 0.42 * side, 1.25, t, r)
        way(c, (x, 3.4), (x, 2.45), color=GREY)
    c.segment((6.75, 0.3), (6.75, 5.7), color=GREY, width=0.6, dash="dashed")


@figure("p9-11-three-views-a-ring-closes", size=(FULL, 2.3), aspect="auto", kind="three-views",
        alt="Left: two strips of paper stand upright, red facing red. Middle: butadiene, a chain of four carbon atoms with two double bonds, an arrow, and cyclobutene, a ring of four with one double bond. Right: the four atoms of the chain with the lobes of the second orbital, blue above on the left half and orange above on the right half.")
def views(c):
    """P9, Chapter 11, fig:rcl-three-views."""
    page(c, FULL, 2.3)
    strip(c, 1.35, 3.3, 90, True)
    strip(c, 2.15, 3.3, -90, True)
    words(c, 1.75, 0.6, "two strips of paper")
    x, y, s = 5.0, 3.3, 0.8
    p2, p3 = (x, y + s / 2), (x, y - s / 2)
    p1, p4 = polar(*p2, s, 30), polar(*p3, s, -30)
    bond(c, p2, p3)
    bond(c, p2, p1, double=-1)
    bond(c, p3, p4, double=1)
    way(c, (6.15, 3.3), (7.0, 3.3))
    h, x = 0.45, 7.85
    q = [(x - h, y + h), (x - h, y - h), (x + h, y - h), (x + h, y + h)]
    bond(c, q[1], q[0], double=-1)
    for a, b in ((1, 2), (2, 3), (3, 0)):
        bond(c, q[a], q[b])
    words(c, 6.6, 0.6, "a chain and a ring")
    for r in range(1, 5):
        orbital(c, 9.6 + 0.85 * r, 3.3, coefficient(4, 2, r), 1.7)
    c.segment((10.45, 3.3), (13.0, 3.3), color=GREY, width=0.8)
    words(c, 11.7, 0.6, "a wave with signs")


@figure("p9-11-same-way-other-way", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="Two rows, each with three pictures of the two ends from the front: flat, after 45 degrees and after 90 degrees. Upper row: both ends turn like the hands of a clock, the left black mark ends above and the right one below. Lower row: the left end turns like the hands and the right one against them, and both black marks end above.")
def ways(c):
    """P9, Chapter 11, fig:rcl-same-way."""
    page(c, FULL, 3.1)
    for y, turns, name in ((5.7, (1, 1), SAME), (2.0, (1, -1), AGAINST)):
        words(c, 0.3, y + 1.6, "\\textbf{" + name + "}", pos="right")
        for x, a in ((2.3, 0), (6.75, 45), (11.2, 90)):
            pair(c, x, y, (turns[0] * a, turns[1] * a), wide=2.0 - 0.55 * a / 90)
            if a == 0:
                for side, t in ((-1, turns[0]), (1, turns[1])):
                    curl(c, x + side, y, t > 0, r=0.9)
        for x in (4.25, 8.7):
            way(c, (x, y), (x + 0.65, y), color=GREY)
    words(c, 2.3, 0.35, "the flat chain")
    words(c, 6.75, 0.35, "halfway")
    words(c, 11.2, 0.35, "the ring")


@figure("p9-11-check-name-the-turn", size=(FULL, 1.6), aspect="auto", kind="drawing",
        alt="Four pairs of ends from the front, A to D, each with two arrows and black marks outside. A: both arrows like the hands of a clock. B: the left one like the hands, the right one against them. C: both against the hands. D: the left one against the hands and the right one like them.")
def name_it(c):
    """P9, Chapter 11, fig:rcl-check-name."""
    page(c, FULL, 1.6)
    for k, (a, b) in enumerate(((1, 1), (1, 0), (0, 0), (0, 1))):
        x = 1.75 + 3.32 * k
        words(c, x, 3.3, "\\textbf{" + "ABCD"[k] + "}")
        pair(c, x, 1.55, wide=1.5, size=0.55, arm=0.48)
        curl(c, x - 0.75, 1.6, a == 1, r=0.82)
        curl(c, x + 0.75, 1.6, b == 1, r=0.82)
        if k:
            c.segment((x - 1.66, 0.4), (x - 1.66, 3.9), color=GREY, width=0.6, dash="dashed")


@figure("p9-11-marked-ends", size=(FULL, 3.0), aspect="auto", kind="structure",
        alt="On the left the chain with both methyl groups outside, and two arrows. Upper way, the same way: the ends from the front with one black mark up and one down, and a ring of four with one full and one dashed wedge, named trans. Lower way, against each other: both marks up, and a ring with two full wedges, named cis.")
def marked(c):
    """P9, Chapter 11, fig:rcl-marked."""
    page(c, FULL, 3.0)
    chain4(c, 1.6, 3.8)
    words(c, 1.6, 1.75, "(2\\textit{E},4\\textit{E})")
    for y, turns, name, front, ring in ((5.6, (90, 90), SAME, (True, False), "trans"), (1.9, (90, -90), AGAINST, (True, True), "cis")):
        way(c, (3.0, 3.8 + (0.35 if y > 3 else -0.35)), (4.4, y + (-0.3 if y > 3 else 0.3)), color=DONE)
        pair(c, 6.4, y, turns, wide=1.45)
        words(c, 6.4, y + 1.35, name)
        way(c, (8.2, y), (9.4, y), color=GREY)
        ring4(c, 10.9, y, front)
        words(c, 12.6, y, ring)


def road(c, light):
    """The ring and the chain, and between them the ends with the signs of the orbital that decides."""
    page(c, FULL, 1.95)
    ups = [coefficient(4, 3 if light else 2, r) for r in (1, 4)]
    pair(c, 6.7, 2.9, (0, 0) if light else (90, 90), ups, wide=2.0 if light else 1.45)
    if light:
        for side, t in ((-1, 1), (1, 0)):
            curl(c, 6.7 + side, 2.9, t == 1, r=0.95)
    words(c, 6.7, 0.85, "orbital 3: equal ends" if light else "orbital 2: opposite ends")
    words(c, 6.7, 0.35, AGAINST if light else SAME)


@figure("p9-11-heat-one-way", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Left: the trans ring with one full and one dashed wedge. Middle: the ends from the front in the ring, turned by a quarter, with the blue lobes facing each other, one black mark up and one down. Right: the chain with both methyl groups outside. The arrows go from the ring to the chain and are marked warmth.")
def heat_way(c):
    """P9, Chapter 11, fig:rcl-heat-way."""
    road(c, False)
    ring4(c, 1.6, 2.9, (True, False))
    words(c, 1.6, 0.6, "trans ring")
    way(c, (3.1, 2.9), (4.5, 2.9), color=INK)
    words(c, 3.8, 3.3, "warmth")
    way(c, (8.9, 2.9), (10.3, 2.9), color=INK)
    chain4(c, 11.9, 2.9)
    words(c, 11.9, 0.6, "chain, both outside")


@figure("p9-11-light-the-other", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Left: the chain with both methyl groups outside and a photon that comes to it. Middle: the flat ends from the front with both blue lobes above, the left end turns like the hands of a clock and the right one against them. Right: the cis ring with two full wedges.")
def light_way(c):
    """P9, Chapter 11, fig:rcl-light-way."""
    road(c, True)
    chain4(c, 1.6, 2.9)
    words(c, 1.6, 0.6, "chain, both outside")
    photon(c, (2.9, 4.35), (2.2, 3.55), 300)
    words(c, 3.05, 4.35, "a photon", pos="right")
    way(c, (3.1, 2.9), (4.5, 2.9), color=INK)
    star(c, 3.8, 3.3)
    way(c, (8.9, 2.9), (10.3, 2.9), color=INK)
    ring4(c, 11.9, 2.9)
    words(c, 11.9, 0.6, "cis ring")


@figure("p9-11-check-which-ring", size=(FULL, 2.9), aspect="auto", kind="structure",
        alt="Upper row: chain A of four atoms with both methyl groups outside, chain B with one outside and one inside, chain C of six atoms with three double bonds and both methyl groups outside. Lower row: ring 1 of four with one full and one dashed wedge, ring 2 of four with two full wedges, ring 3 of six with two full wedges, ring 4 of six with one full and one dashed wedge.")
def which_ring(c):
    """P9, Chapter 11, fig:rcl-check-ring."""
    page(c, FULL, 2.9)
    for x, name in ((2.2, "A"), (6.7, "B"), (11.2, "C")):
        words(c, x - 1.35, 6.6, "\\textbf{" + name + "}")
    chain4(c, 2.2, 5.5)
    chain4(c, 6.7, 5.5, (True, False))
    chain6(c, 11.2, 5.5)
    c.segment((0.4, 3.65), (13.0, 3.65), color=GREY, width=0.6, dash="dashed")
    for k in range(4):
        x = 1.75 + 3.32 * k
        words(c, x - 1.2, 2.75, "\\textbf{" + str(k + 1) + "}")
        (ring4 if k < 2 else ring6)(c, x, 1.55, (True, k in (1, 2)))


@figure("p9-11-check-six-atoms", size=(FULL, 1.6), aspect="auto", kind="drawing",
        alt="Six atoms in a row with the lobes of one orbital. Atoms 1 and 2 have blue above, atoms 3 and 4 have orange above, atoms 5 and 6 have blue above. The lobes at atoms 2 and 5 are the smallest.")
def six_atoms(c):
    """P9, Chapter 11, fig:rcl-check-six."""
    page(c, FULL, 1.6)
    c.segment((1.7, 2.2), (11.75, 2.2), color=GREY, width=0.9)
    for r in range(1, 7):
        x = 1.7 + 2.01 * (r - 1)
        orbital(c, x, 2.2, coefficient(6, 3, r), 2.6)
        words(c, x, 0.4, str(r))
