"""O2, Chapter 9, fig:bnz-dibromides. Two bromine atoms on a ring with fixed double bonds make four substances. Three were found."""

from _o2_09 import IN, OUT, RIGHT, WRONG, lines, out, page, panel, sticks, words

from chb.figlib import FULL, figure

H = 2.75


@figure("o2-09-how-many-dibromides", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four rings with two bromine atoms. In the first the neighbouring bromine atoms have a double bond between them, in the second a single bond. In the third they are one place "
            "further, and in the fourth they are opposite. A bracket joins the first two: one substance was found.")
def dibromides(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 6.75, 6.85, WRONG, 0.95)
    xs = (1.6, 4.85, 8.45, 11.75)
    places = ((0, 1), (0, 1), (0, 2), (0, 3))
    doubles = ((0, 2, 4), (1, 3, 5), (0, 2, 4), (0, 2, 4))
    for x, (a, b), d in zip(xs, places, doubles, strict=True):
        y = 4.35
        p = sticks(c, x, y, 6, d, bondlength=0.9)
        for k in (a, b):
            out(c, p[k], (x, y), "Br", 0.5, OUT, 0.26)
        if x < 6:
            c.path([p[0], p[1]], color=IN, width=2.6)
    for x, t in zip(xs, (["a double bond", "between them"], ["a single bond", "between them"], ["one place", "further"], ["opposite"]), strict=True):
        lines(c, x, 2.05, t)
    words(c, 3.42, 0.6, "found: one substance and not two", WRONG)
    words(c, xs[2], 0.6, "found: one", RIGHT)
    words(c, xs[3], 0.6, "found: one", RIGHT)
    words(c, 3.3, 3.95, r"$\neq$", WRONG)
