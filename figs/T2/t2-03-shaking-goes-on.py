"""T2, Chapter 3, fig:cdc-shaking-goes-on. A row of atoms on springs; the left one shakes hard."""

from _t2_03 import FULL, GREY, HEAT, atom, figure, flux, goes, page, words


def spring(c, x0, x1, y):
    n = 8
    c.path([(x0, y)] + [(x0 + (x1 - x0) * (i + 0.5) / n, y + (0.09 if i % 2 else -0.09)) for i in range(n)] + [(x1, y)], color=GREY, width=0.8)


@figure("t2-03-shaking-goes-on", size=(FULL, 1.75), kind="particles",
        alt="Seven atoms in a row with springs between them. The first atom has three arcs on each side, the next ones two, then one, and "
            "the last ones have none. A wavy arrow over the row goes from left to right.")
def views(c):
    page(c, FULL, 1.75)
    y = 1.9
    for i in range(7):
        x = 1.3 + 1.83 * i
        if i < 6:
            spring(c, x + 0.3, x + 1.53, y)
    for i in range(7):
        atom(c, 1.3 + 1.83 * i, y, 0.3, (3, 2, 2, 1, 1, 0, 0)[i] / 3)
    flux(c, (1.0, 3.2), (12.6, 3.2), "heat", width=1.6)
    words(c, 6.8, 3.75, "the heat goes on", colour=HEAT)
    words(c, 1.3, 0.75, ["shakes", "hard"])
    words(c, 12.28, 0.75, ["shakes", "a little"])
    words(c, 6.8, 0.75, "each atom stays at its place")
