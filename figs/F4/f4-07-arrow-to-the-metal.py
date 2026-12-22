"""F4, Chapter 7, fig:arr-metal. Two ammonia molecules and two chloride ions round platinum, with arrows and with lines."""

from _f4_arrows import INK, arrow
from _f4_tags import STRUT, page

from chb.figlib import FULL, figure, molecules

H = 1.9
R = 1.2


@figure("f4-07-arrow-to-the-metal", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left: ammonia with its lone pair beside a platinum ion with the charge 2 plus. Middle: the flat square of platinum with two ammonia "
            "molecules, joined by arrows that point to platinum, and two chlorine atoms joined by lines. Right: the same square with "
            "four plain lines.")
def arrow_to_the_metal(c):
    page(c, FULL, H)
    y = 2.35
    molecules._letters(c, (0.85, y), "N", 3, "left")
    for s in (0.07, -0.07):
        c.point((1.13, y + s), color=INK, r=1.3)
    molecules._letters(c, (2.45, y), "Pt", color="ink")
    c.label((2.86, y + 0.2), "2+", pos="center")
    c.text((1.6, 0.35), STRUT + "the pair is ammonia's", pos="center", color="muted")
    for x, arrows, words in ((6.25, True, "two arrows, two lines"), (11.1, False, "four lines")):
        molecules._letters(c, (x, y), "Pt", color="ink")
        for dx, dy, sym, h, side in ((-1, 0, "N", 3, "left"), (0, 1, "N", 3, "right"), (1, 0, "Cl", 0, "right"), (0, -1, "Cl", 0, "right")):
            p = (x + R * dx * 1.1, y + R * dy)
            molecules._letters(c, p, sym, h, side)
            far, near = (0.24 if sym == "N" else 0.3) if dx else 0.22, 0.27 if dx else 0.22
            a, b = (p[0] - far * dx, p[1] - far * dy), (x + near * dx, y + near * dy)
            if arrows and sym == "N":
                c.path([a, b], width=0.9, arrow="->", color=INK)
            else:
                c.segment(a, b, width=0.8)
        c.text((x, 0.35), STRUT + words, pos="center", color="muted")
    arrow(c, "one-way", (3.4, y), 0.7, "muted")
    c.label((8.75, y), "=", pos="center")
