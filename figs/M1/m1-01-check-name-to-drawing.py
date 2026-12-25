"""M1, Chapter 1, fig:btl-check-name-to-drawing. Three names and three empty brackets."""

from _m1_01 import brackets, page, words

from chb.figlib import FULL, figure


@figure("m1-01-check-name-to-drawing", size=(FULL, 1.25), kind="structure",
        alt="Three empty pairs of brackets with an open bond at each side. The names under them are polytetrafluoroethylene, polypropylene and poly(4-methylstyrene).")
def empty(c):
    page(c, FULL, 1.25)
    for x, t in ((2.3, "polytetrafluoroethylene"), (6.73, "polypropylene"), (11.1, "poly(4-methylstyrene)")):
        for s in (-1, 1):
            c.segment((x + s * 0.95, 1.85), (x + s * 1.55, 1.85), color="ink", width=0.8)
        brackets(c, x - 1.25, 1.05, x + 1.25, 2.65, "n")
        words(c, x, 0.45, t)
