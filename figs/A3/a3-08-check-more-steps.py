"""A3, Chapter 8, fig:ppr-check-steps. Two strips with the same shares and different widths."""

from _a3_08 import FIRST, SECOND, model, oval, page, strip, words

from chb.figlib import FULL, figure

H = 3.0


@figure("a3-08-check-more-steps", size=(FULL, H), kind="drawing",
        alt="Two strips of 60 mm. On both the blue spot is at 24 mm and the ochre one at 36 mm. On strip A the spots are high and nearly touch each other. On strip"
            " B they are flat and have a wide gap.")
def steps(c):
    page(c, FULL, H)
    for x, name, ry in ((3.6, "strip A", 6.2), (9.6, "strip B", 2.4)):
        at = strip(c, x, 1.2, 1.9, 0.092, front=60, low=-8, high=68)
        for mm, ink in ((24, FIRST), (36, SECOND)):
            oval(c, x, at(mm), 0.42, 0.092 * ry, ink, 0.25, ring=ink == SECOND)
        words(c, x - 1.2, at(66), name, pos="left")
        for mm, t in ((0, "start"), (24, "24 mm"), (36, "36 mm"), (60, "60 mm")):
            words(c, x + 1.1, at(mm), t, "mutedtext", "right")
    model(c, 13.3, 7.3)
