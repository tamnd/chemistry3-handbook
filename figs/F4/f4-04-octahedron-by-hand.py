"""F4, Chapter 4, fig:cpx-by-hand. An octahedron by hand, in five steps."""

from _f4_complex import SIX, ball, hashed, page, plain, wedge
from _f4_tags import COUNT, STRUT

from chb.figlib import FULL, figure

COLOURS = "real"
STEPS = ("the metal", "up and down", "two to the front", "two to the back", "the ligands")


@figure("f4-04-octahedron-by-hand", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Five drawings in a row, each with one step more. 1: the letter M. 2: a line up and a line down. 3: two filled wedges "
            "to the lower left and the lower right. 4: two bonds of short strokes to the upper left and the upper right. 5: a "
            "ball with the letter L at each of the six ends.")
def octahedron_by_hand(c):
    page(c, FULL, 1.75)
    for k, words in enumerate(STEPS):
        x, y, s, r = 1.35 + 2.69 * k, 2.55, 1.08, 0.27 if k == 4 else 0.12
        at = [(x + s * u, y + s * v) for u, v in SIX]
        if k >= 3:
            for p in at[4:]:
                hashed(c, (x, y), p, 0.3, r, w=0.1, colour=COUNT if k == 3 else "ink")
        if k >= 1:
            for p in at[:2]:
                plain(c, (x, y), p, 0.3, r, colour=COUNT if k == 1 else "ink")
        if k >= 2:
            for p in at[2:4]:
                wedge(c, (x, y), p, 0.3, r, w=0.1, colour=COUNT if k == 2 else "ink")
        if k == 0:
            c.label((x, y), r"\mathrm{M}", pos="center", color=COUNT)
        else:
            c.label((x, y), r"\mathrm{M}", pos="center")
        if k == 4:
            for p in at:
                ball(c, p, "L", r)
        c.text((x, 0.75), STRUT + str(k + 1), color=COUNT)
        c.text((x, 0.3), STRUT + words, color="mutedtext", size="footnotesize")
