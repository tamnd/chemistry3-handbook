"""Figures of P9 Chapter 13, Section 5 and the table of the summary: three fates at a filter, a dye with oxygen, first steps, six tools."""

from _p9_lgt import (
    CABBAGE,
    CAT,
    DONE,
    FILL,
    FULL,
    GLOW,
    GREY,
    HEAT,
    INK,
    ION,
    STAR,
    VIOLET,
    bold,
    card,
    figure,
    grid,
    np,
    page,
    star,
    tint,
    wavy,
    words,
)


@figure("p9-13-three-things-a-filter-can-do", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Three fields. In each one a violet arrow for a photon meets a layer. Heat: a molecule in the layer sends out grey wavy arrows. Thrown aside: the photon bounces off a round grain and leaves to the upper right. Something reacts on: a broken molecule with two dots lies in the layer.")
def filters(c):
    """P9, Chapter 13, fig:lgt-filter. A sketch without shares."""
    page(c, FULL, 2.5)
    for k, (s, t) in enumerate((("it ends as heat", "ready for the next photon"), ("it is thrown aside", "a grain of a mineral"), ("it leaves something", "the filter wears out"))):
        x = 0.05 + 4.47 * k
        card(c, x, 0.1, x + 4.4, 6.25)
        words(c, x + 2.2, 5.8, bold(s))
        words(c, x + 2.2, 0.55, t)
        c.polygon([(x + 0.25, 1.15), (x + 4.15, 1.15), (x + 4.15, 3.15), (x + 0.25, 3.15)], fill=tint(STAR, 0.88), color=STAR, width=0.8, layer=FILL)
        c.arrow((x + 0.7, 5.3), (x + 1.95, 2.75), color=VIOLET, width=2.2)
        if k == 1:
            c.circle((x + 2.2, 2.3), 0.5, color=ION, fill=tint(ION, 0.75), width=1.2)
            c.arrow((x + 2.4, 2.85), (x + 3.7, 5.2), color=VIOLET, width=2.2)
            continue
        if k == 0:
            hexagon(c, x + 2.2, 2.3, 0.45)
            for a in (0, 180, 230, 310):
                u = np.radians(a)
                wavy(c, (x + 2.2 + 0.55 * np.cos(u), 2.3 + 0.55 * np.sin(u)), (x + 2.2 + 1.35 * np.cos(u), 2.3 + 1.05 * np.sin(u)), turns=2, color=HEAT)
        else:
            hexagon(c, x + 1.95, 2.2, 0.42)
            c.point((x + 2.55, 2.2), color=INK, r=2.2)
            c.segment((x + 3.05, 2.2), (x + 3.6, 2.45), color=INK, width=1.8)
            c.point((x + 2.88, 2.2), color=INK, r=2.2)


def hexagon(c, x, y, r):
    a = np.radians(np.arange(30, 390, 60))
    c.polygon([(x + r * np.cos(v), y + r * np.sin(v)) for v in a], fill=tint(CABBAGE, 0.75), color=CABBAGE, width=1.4, layer=FILL)


@figure("p9-13-sensitizer-meets-oxygen", size=(FULL, 2.85), aspect="auto", kind="drawing",
        alt="An energy map in two parts. Left, the dye: a level at rest, a level with a star above it, a straight arrow up. From the upper level a dashed arrow leads sideways to a somewhat lower level, the triplet. Right, the oxygen: the usual oxygen below and singlet oxygen 94 kilojoules per mole above it. A wavy arrow leads down from the triplet of the dye to its ground state, another one up in the oxygen, and both are joined by an arrow with the words: energy goes over.")
def oxygen(c):
    """P9, Chapter 13, fig:lgt-sensitizer. The levels of the dye are a sketch; the 94 kJ/mol of oxygen are drawn on the same scale as its triplet at about 150."""
    page(c, FULL, 2.85)
    one = 3.9 / 180                       # cm for one kJ/mol
    y0 = 1.15
    top, trip, ox = y0 + 180 * one, y0 + 150 * one, y0 + 94 * one
    c.segment((0.5, y0), (6.4, y0), color=INK, width=3.0)
    c.segment((0.5, top), (3.0, top), color=GLOW, width=3.0)
    c.segment((4.2, trip), (6.4, trip), color=STAR, width=3.0)
    star(c, 0.85, top + 0.4, 0.22)
    star(c, 6.1, trip + 0.4, 0.22)
    words(c, 1.95, top + 0.38, "singlet")
    words(c, 5.2, trip + 0.38, "triplet")
    c.arrow((1.7, y0), (1.7, top), color=CAT, width=2.4)
    words(c, 1.85, 2.7, "1  photon", pos="right", color=CAT)
    c.arrow((3.05, top), (4.15, trip), color=INK, width=1.5, dash="dashed")
    words(c, 3.65, top + 0.72, "2  a spin turns")
    wavy(c, (5.3, trip), (5.3, y0 + 0.05), turns=6, color=HEAT)
    c.segment((9.2, y0), (12.0, y0), color=INK, width=3.0)
    c.segment((9.2, ox), (12.0, ox), color=DONE, width=3.0)
    c.arrow((10.6, y0), (10.6, ox), color=DONE, width=2.0)
    words(c, 10.75, (y0 + ox) / 2, "94 kJ/mol", pos="right", color=DONE)
    words(c, 10.6, ox + 0.4, "singlet oxygen", color=DONE)
    c.arrow((6.0, 2.35), (9.9, 2.35), color=DONE, width=1.6)
    words(c, 7.8, 2.75, "3  energy goes over", color=DONE)
    words(c, 3.45, 0.6, bold("the dye"))
    words(c, 10.6, 0.6, bold("oxygen beside it"))
    words(c, 10.6, 6.0, "and the dye is at rest again", color=GREY)


@figure("p9-13-check-first-step", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Two columns. Left, stories: A a sun filter, B a dye in a cell with oxygen, C psoralen between the steps of DNA, D a substance in the skin under sunlight. Right, first steps: 1 a ring of four atoms closes, 2 a hydrogen atom moves, then heat, 3 a ring opens, 4 a spin turns, then energy goes to oxygen.")
def first(c):
    """P9, Chapter 13, fig:lgt-check-first. Answers: A2, B4, C1, D3."""
    page(c, FULL, 2.4)
    words(c, 3.0, 5.7, bold("story"))
    words(c, 10.4, 5.7, bold("first step"))
    left = ("a sun filter", "a dye in a cell, with oxygen", "psoralen in DNA", "a substance in the skin")
    right = ("a ring of four atoms closes", "a hydrogen atom moves, then heat", "a ring opens", ("a spin turns, then energy", "goes to oxygen"))
    for k in range(4):
        y = 4.7 - 1.2 * k
        card(c, 0.1, y - 0.5, 5.9, y + 0.5)
        words(c, 0.4, y, bold("ABCD"[k]), pos="right")
        words(c, 1.0, y, left[k], pos="right")
        card(c, 7.3, y - 0.5, 13.35, y + 0.5)
        words(c, 7.6, y, bold(str(k + 1)), pos="right")
        t = right[k] if isinstance(right[k], tuple) else (right[k],)
        for j, s in enumerate(t):
            words(c, 8.15, y + 0.23 * (len(t) - 1) - 0.46 * j, s, pos="right")
        c.point((6.1, y), color=GREY, r=2.0)
        c.point((7.1, y), color=GREY, r=2.0)


@figure("p9-13-summary-first-step-and-gain", size=(FULL, 3.45), aspect="auto", kind="drawing",
        alt="A table with four columns. Film: an atom of silver, the bath about a billion times, the wall of the grain. Chip: an acid, a hundred cuts and more, the way that the acid walks. Print: a bond is cut, no gain, most photons only warm the dye. Synthesis: an electron jumps, no gain, the electron can go home. Body: a spin or a ring, no gain, singlet oxygen lives three microseconds in water. Fuel: electron and hole, no gain, the colour of the powder.")
def table(c):
    """P9, Chapter 13, fig:lgt-summary."""
    page(c, FULL, 3.45)
    none = "none"
    grid(c, (0.2, 2.3, 5.4, 9.1), 8.4, ("tool", "first step", "gain", "what sets the limit"), (
        ("film", "an atom of silver", ("the bath: about", "a billion times"), ("the end of the grain", "stops the bath")),
        ("chip", "an acid is born", ("the acid: many cuts", "for one photon"), ("few photons scatter,", "and the acid walks")),
        ("print", "a bond is cut", none, ("most photons only", "warm the dye")),
        ("synthesis", "an electron jumps", (none + ", unless a", "chain begins"), ("the electron can", "go home")),
        ("body", ("a spin turns, a ring", "closes or opens"), "one step, no gain", ("singlet oxygen acts", "where it is born")),
        ("fuel", ("an electron and", "a hole"), none, ("the colour of", "the powder")),
    ), 1.2, first=1.0, colors={(0, 2): STAR, (1, 2): STAR, (2, 2): GREY, (5, 2): GREY, **{(k, 0): GLOW for k in range(6)}}, gap=0.44)


