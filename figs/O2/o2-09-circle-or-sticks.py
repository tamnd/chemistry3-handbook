"""O2, Chapter 9, fig:bnz-circle-or-sticks. The circle and the sticks, and what each of them shows and hides."""

from _o2_09 import RIGHT, WRONG, cross, hook, page, panel, sticks, words

from chb.figlib import FULL, figure

H = 2.1


@figure("o2-09-circle-or-sticks", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left, a ring with a circle in it: it shows that all sides are equal, and it hides how many electrons there are. Right, a ring with three double bonds: it shows six electrons in "
            "three pairs, and it hides that all sides are equal.")
def both_ways(c):
    page(c, FULL, H)
    for x, d, good, bad in ((0.1, (), "six equal sides", "how many electrons"), (6.85, (0, 2, 4), "three pairs", "the equal sides")):
        panel(c, x, 0.1, x + 6.5, 5.2)
        sticks(c, x + 1.4, 2.65, 6, d, bondlength=1.15, width=1.5)
        if not d:
            c.circle((x + 1.4, 2.65), 0.68, color="ink", width=1.5)
        words(c, x + 2.7, 4.35, "shows", "muted", "right")
        hook(c, x + 2.87, 3.75, 0.15)
        words(c, x + 3.12, 3.75, good, RIGHT, "right")
        words(c, x + 2.7, 2.35, "hides", "muted", "right")
        cross(c, x + 2.87, 1.75, 0.12)
        words(c, x + 3.12, 1.75, bad, WRONG, "right")
