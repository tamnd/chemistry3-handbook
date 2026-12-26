"""O2, Chapter 12, fig:amn-umbrella. The pyramid of trimethylamine turns inside out."""

from _o2_12 import both, lines, page, pyramid

from chb.figlib import FULL, figure

H = 1.9


@figure("o2-12-umbrella-turn", size=(FULL, H), aspect="auto", kind="orbital",
        alt="Three drawings of a nitrogen atom with three groups in a row. On the left it stands above the three groups with its pair pointing up. In the middle all four atoms lie in one plane and "
            "the pair is half above and half below. On the right the nitrogen atom hangs below the groups with its pair pointing down.")
def umbrella(c):
    page(c, FULL, H)
    for x, up, y, say in ((2.2, 1, 2.4, ("the pair is above",)), (6.73, 0, 2.75, ("flat for a moment",)), (11.26, -1, 3.1, ("the pair is below",))):
        pyramid(c, x, y, 1.25, up)
        lines(c, x, 0.45, say)
    for x in (4.05, 8.6):
        both(c, (x, 2.75), 0.8)
