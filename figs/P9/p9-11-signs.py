"""P9, Chapter 11: the orbitals with their signs, for one chain, for two molecules, and the way from the electrons to the product."""

from _p9_rcl import (
    AGAINST,
    BAD,
    DONE,
    FULL,
    GREY,
    INK,
    MINUS,
    PLUS,
    SAME,
    STAR,
    card,
    coefficient,
    curl,
    figure,
    grid,
    level,
    math,
    np,
    orbital,
    page,
    pair,
    photon,
    ring4,
    star,
    way,
    words,
)


@figure("p9-11-four-waves-on-four-atoms", size=(FULL, 3.6), aspect="auto", kind="orbital",
        alt="The four orbitals of butadiene, one above the other. The upper lobes from left to right are, in orbital 1, blue four times; in orbital 2, blue, blue, orange, orange; in orbital 3, blue, orange, orange, blue; in orbital 4, blue, orange, blue, orange. A thin curve goes through them, and dashed lines stand where it is zero.")
def waves(c):
    """P9, Chapter 11, fig:rcl-four-waves."""
    page(c, FULL, 3.6)
    step = 1.55
    for j in range(1, 5):
        y = 1.2 + 2.22 * (j - 1)
        words(c, 0.4, y, f"orbital {j}", pos="right")
        c.segment((2.9, y), (2.9 + 5 * step, y), color=GREY, width=0.8)
        x = np.linspace(0, 5, 120)
        c.path([(2.9 + step * u, y + 1.55 * math.sqrt(0.4) * math.sin(j * u * math.pi / 5)) for u in x], color=GREY, width=0.9)
        for k in range(1, j):
            u = 2.9 + step * 5 * k / j
            c.segment((u, y - 1.0), (u, y + 1.0), color=INK, width=0.8, dash="dashed")
        for r in range(1, 5):
            orbital(c, 2.9 + step * r, y, coefficient(4, j, r), 1.5)
        words(c, 11.0, y, ("no node", "1 node", "2 nodes", "3 nodes")[j - 1], pos="right")
    c.arrow((13.1, 0.9), (13.1, 8.2), color=GREY, width=1.3)
    words(c, 13.1, 8.6, "energy")


@figure("p9-11-boxes-dark-and-light", size=(FULL, 2.9), aspect="auto", kind="energy-profile",
        alt="Two ladders of four levels. In the dark two electrons are on level 1 and two on level 2, and the ends of orbital 2 have blue above on the left and orange above on the right. After the photon level 2 and level 3 have one electron each, and the ends of orbital 3 have blue above on both sides.")
def boxes(c):
    """P9, Chapter 11, fig:rcl-boxes."""
    page(c, FULL, 2.9)
    for x, name, fill, j in ((1.6, "in the dark", (2, 2, 0, 0), 2), (8.2, "after the photon", (2, 1, 1, 0), 3)):
        words(c, x + 2.0, 6.95, "\\textbf{" + name + "}")
        for k in range(4):
            level(c, x, 1.3 + 1.4 * k, electrons=fill[k], color=DONE if k == j - 1 else INK)
            words(c, x - 0.65, 1.3 + 1.4 * k, str(k + 1), pos="left", color=GREY)
        y = 1.3 + 1.4 * (j - 1)
        way(c, (x + 0.65, y), (x + 1.35, 3.6), color=DONE, width=1.1)
        pair(c, x + 2.95, 3.4, ups=[coefficient(4, j, r) for r in (1, 4)], wide=1.75)
        words(c, x + 2.95, 2.25, f"the ends of orbital {j}")
        words(c, x + 2.95, 1.75, "opposite" if j == 2 else "equal", color=DONE)
    photon(c, (9.0, 2.7), (9.0, 4.1), 300)
    star(c, 11.7, 6.95)


@figure("p9-11-ends-that-must-agree", size=(FULL, 2.75), aspect="auto", kind="orbital",
        alt="Two panels. Left, in the dark: the upper lobes are blue on the left and orange on the right, both arrows go like the hands of a clock, and after the turn blue meets blue. Right, with a photon: both upper lobes are blue, the arrows go against each other, and after the turn blue meets blue.")
def agree(c):
    """P9, Chapter 11, fig:rcl-ends-agree."""
    page(c, FULL, 2.75)
    for x, name, j, turns, how in ((3.4, "in the dark: orbital 2", 2, (90, 90), SAME), (10.1, "with a photon: orbital 3", 3, (90, -90), AGAINST)):
        ups = [coefficient(4, j, r) for r in (1, 4)]
        words(c, x, 6.6, name)
        pair(c, x, 4.65, ups=ups, wide=2.3)
        for side, t in zip((-1, 1), turns, strict=True):
            curl(c, x + 1.15 * side, 4.65, t > 0, r=0.95)
        way(c, (x, 3.75), (x, 2.75), color=GREY)
        words(c, x + 0.3, 3.25, how, pos="right")
        pair(c, x, 1.55, turns, ups, wide=1.25)
        words(c, x, 0.3, "blue meets blue: a bond", color=DONE)
    c.segment((6.75, 0.2), (6.75, 6.6), color=GREY, width=0.6, dash="dashed")


def beads(c, x, y, signs, gap=0.42, r=0.15):
    """A row of balls in the colours of the signs."""
    for k, s in enumerate(signs):
        color = PLUS if s > 0 else MINUS
        c.circle((x + gap * k, y), r, color=color, fill=color, width=0.5)


@figure("p9-11-nodes-count", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="A table with four rows. Orbital 1: signs plus plus plus plus, no change, equal ends, against each other. Orbital 2: plus plus minus minus, 1 change, opposite ends, the same way. Orbital 3: plus minus minus plus, 2 changes, equal ends, against each other. Orbital 4: plus minus plus minus, 3 changes, opposite ends, the same way.")
def nodes(c):
    """P9, Chapter 11, fig:rcl-nodes."""
    page(c, FULL, 1.95)
    rows = [(str(j), "", str(j - 1), "equal" if j % 2 else "opposite", AGAINST if j % 2 else SAME) for j in (1, 2, 3, 4)]
    grid(c, (0.4, 2.3, 5.2, 7.5, 9.7), 4.55, ("Orbital", "Upper lobes", "Changes", "Ends", "The turn"), rows, 0.86, first=0.88)
    for k in range(4):
        beads(c, 2.5, 4.55 - 0.88 - 0.86 * k, [coefficient(4, k + 1, r) for r in (1, 2, 3, 4)])


def ethene(c, y, signs, x=0.0, wide=2.6, value=0.95):
    """Ethene from its side: two atoms with their lobes. The signs are those of the upper lobes."""
    c.segment((x - wide / 2, y), (x + wide / 2, y), color=INK, width=1.6)
    for k, s in enumerate(signs):
        orbital(c, x + wide * (k - 0.5), y, s * value)


@figure("p9-11-plates-that-do-not-stick", size=(FULL, 2.5), aspect="auto", kind="orbital",
        alt="Two molecules of ethene from the side, one above the other. The lower one shows its full orbital with blue above at both atoms. The upper one shows its empty orbital, blue below at the left atom and orange below at the right atom. Between them on the left stands: fits, on the right: fails.")
def plates(c):
    """P9, Chapter 11, fig:rcl-plates."""
    page(c, FULL, 2.5)
    ethene(c, 1.5, (1, 1), 6.0, 3.4, 1.1)
    ethene(c, 4.75, (-1, 1), 6.0, 3.4, 1.1)
    c.segment((4.3, 2.72), (4.3, 3.53), color=DONE, width=1.8, dash="dashed")
    words(c, 4.0, 3.12, "fits", pos="left", color=DONE)
    words(c, 8.0, 3.12, "fails", pos="right", color=BAD)
    words(c, 9.4, 4.75, "empty orbital of the one", pos="right")
    words(c, 9.4, 1.5, "full orbital of the other", pos="right")
    words(c, 0.4, 3.12, "in the dark", pos="right")


@figure("p9-11-one-electron-up", size=(FULL, 2.75), aspect="auto", kind="orbital",
        alt="Left: two pairs of levels. The lower molecule has one electron on each of its levels after a photon, the upper molecule has two electrons on its lower level. Right: the two molecules from the side. The lobes that face each other are blue and blue at the left atoms, and orange and orange at the right atoms, and both ends fit.")
def one_up(c):
    """P9, Chapter 11, fig:rcl-one-up."""
    page(c, FULL, 2.75)
    for y, fill, name in ((4.2, (2, 0), "partner"), (0.95, (1, 1), "excited")):
        level(c, 2.9, y, electrons=fill[0])
        level(c, 2.9, y + 1.35, electrons=fill[1])
        words(c, 0.4, y + 0.7, name, pos="right", color=INK if fill[1] == 0 else STAR)
    photon(c, (2.2, 0.95), (2.2, 2.2), 300)
    star(c, 1.0, 1.15)
    ethene(c, 1.75, (1, -1), 7.6, 3.4, 1.1)
    ethene(c, 5.0, (-1, 1), 7.6, 3.4, 1.1)
    way(c, (3.6, 5.55), (5.2, 5.2), color=GREY, width=1.0)
    way(c, (3.6, 2.3), (5.2, 1.95), color=GREY, width=1.0)
    for u in (5.9, 9.3):
        c.segment((u, 2.97), (u, 3.78), color=DONE, width=1.8, dash="dashed")
    words(c, 5.6, 3.37, "fits", pos="left", color=DONE)
    words(c, 9.6, 3.37, "fits", pos="right", color=DONE)
    words(c, 10.6, 5.0, "its empty orbital", pos="right")
    words(c, 10.6, 1.75, "the orbital with", pos="right")
    words(c, 10.6, 1.28, "the lifted electron", pos="right")


@figure("p9-11-check-two-or-four", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="A table of four pairs. Ethene with ethene, 2 and 2 electrons: highest full orbital of the first with equal ends, lowest empty orbital of the second with opposite ends. Butadiene with ethene, 4 and 2: opposite, opposite. Butadiene with butadiene, 4 and 4: opposite, equal. Hexatriene with butadiene, 6 and 4: equal, equal.")
def two_or_four(c):
    """P9, Chapter 11, fig:rcl-check-pairs."""
    page(c, FULL, 2.3)
    rows = [("1", "ethene and ethene", "2 + 2", "", ""), ("2", "butadiene and ethene", "4 + 2", "", ""), ("3", "butadiene and butadiene", "4 + 4", "", ""), ("4", "hexatriene and butadiene", "6 + 4", "", "")]
    heads = ("", "Pair", "Electrons", "", "")
    grid(c, (0.3, 0.9, 5.7, 7.9, 10.8), 5.0, heads, rows, 0.88, first=1.35)
    for x, a, b in ((7.9, "First partner:", "highest full"), (10.8, "Second partner:", "lowest empty")):
        words(c, x, 5.25, "\\textbf{" + a + "}", pos="right")
        words(c, x, 4.75, b, pos="right")
    ends = (((1, 1), (1, -1)), ((1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (1, 1)))
    for k, two in enumerate(ends):
        for x, s in zip((8.1, 11.0), two, strict=True):
            y = 5.0 - 1.35 - 0.88 * k
            c.segment((x, y), (x + 1.1, y), color=GREY, width=1.0)
            beads(c, x, y, s, gap=1.1, r=0.17)


@figure("p9-11-problem-hexatriene", size=(FULL, 3.3), aspect="auto", kind="orbital",
        alt="Six cards with six atoms each. The colours of the upper lobes from left to right: A blue, blue, orange, orange, blue, blue. B blue, orange, blue, blue, orange, blue. C all blue. D blue, orange, blue, orange, blue, orange. E blue, orange, orange, blue, blue, orange. F blue, blue, blue, orange, orange, orange.")
def six_cards(c):
    """P9, Chapter 11, fig:rcl-problem-six."""
    page(c, FULL, 3.3)
    for k, (name, j) in enumerate(zip("ABCDEF", (3, 5, 1, 6, 4, 2), strict=True)):
        x, y = 0.3 + 6.6 * (k % 2), 7.0 - 2.72 * (k // 2)
        card(c, x, y - 1.2, x + 6.25, y + 1.2, color=GREY)
        words(c, x + 0.35, y + 0.75, "\\textbf{" + name + "}")
        c.segment((x + 1.0, y), (x + 5.6, y), color=GREY, width=0.8)
        for r in range(1, 7):
            orbital(c, x + 1.0 + 0.92 * (r - 1), y, coefficient(6, j, r), 1.95)


@figure("p9-11-summary-signs-decide", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="Two rows with four steps. In the dark: two full levels, ends with opposite signs, both turn the same way, trans ring. With a photon: one electron lifted to the third level, ends with equal signs, they turn against each other, cis ring.")
def summary(c):
    """P9, Chapter 11, fig:rcl-summary."""
    page(c, FULL, 3.1)
    for x, s in ((1.5, "electrons"), (4.6, "signs at the ends"), (8.2, "the turn"), (11.7, "the product")):
        words(c, x, 7.5, "\\textbf{" + s + "}")
    for y, fill, j, turns, how, front, ring in ((5.4, (2, 2, 0), 2, (90, 90), SAME, (True, False), "trans"), (1.9, (2, 1, 1), 3, (90, -90), AGAINST, (True, True), "cis")):
        for k in range(3):
            level(c, 1.5, y - 0.85 + 0.85 * k, electrons=fill[k], color=DONE if k == j - 1 else INK)
        ups = [coefficient(4, j, r) for r in (1, 4)]
        pair(c, 4.6, y, ups=ups, wide=1.65, size=0.6, arm=0.55)
        words(c, 4.6, y - 1.15, "opposite" if j == 2 else "equal")
        pair(c, 8.2, y, turns, ups, wide=1.25, size=0.6, arm=0.55)
        words(c, 8.2, y - 1.15, how)
        ring4(c, 11.7, y, front, 0.85)
        words(c, 11.7, y - 1.15, ring)
        for u in (2.55, 6.3, 9.7):
            way(c, (u, y), (u + 0.5, y), color=GREY)
    photon(c, (0.75, 1.9), (0.75, 2.75), 300)
    star(c, 0.45, 2.3)
    c.segment((0.3, 3.65), (13.2, 3.65), color=GREY, width=0.6, dash="dashed")
