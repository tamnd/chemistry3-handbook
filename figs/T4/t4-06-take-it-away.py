"""T4, Chapter 6, Section 5. The gas before and after the trioxide was taken out."""

from _t4_06 import COOL, FULL, GREY, MASS, RIGHT, figure, page, panel, pt, says, words

H = 2.7


@figure("t4-06-take-it-away", size=(FULL, H), kind="particles",
        alt="Two boxes with molecules. On the left, at equilibrium, many molecules of sulfur trioxide with two of sulfur dioxide and three of oxygen, and two arrows of the same length, there and back. On the right only the two molecules of sulfur dioxide and the three of oxygen are left, with one long arrow there. An arrow between the boxes says that strong acid takes the trioxide out.")
def way(c):
    page(c, FULL, H)
    few = (((0.65, 4.12), "SO2", 0), ((0.61, 2.3), "O2", 40), ((2.66, 5.14), "O2", 55), ((3.57, 2.26), "SO2", 45), ((4.49, 4.19), "O2", 40))
    many = (((0.61, 5.05), 60), ((0.64, 3.28), 5), ((1.66, 5.14), 40), ((1.58, 4.22), 100), ((1.57, 2.27), 115), ((2.54, 4.18), 105), ((2.58, 3.2), 35), ((2.6, 2.25), 85), ((3.59, 4.22), 80), ((3.54, 3.22), 45), ((4.52, 5.14), 10), ((4.55, 3.25), 110))
    for x0, full in ((0.1, True), (8.1, False)):
        panel(c, x0, 1.65, x0 + 5.2, 5.75)
        for (x, y), s, t in few:
            pt.molecule(c, (x0 + x, y), s, r=0.17, turn=t)
        if full:
            for (x, y), t in many:
                pt.molecule(c, (x0 + x, y), "SO3", r=0.17, turn=t)
    words(c, 2.7, 6.2, "behind bed 3")
    words(c, 10.7, 6.2, "after the washing")
    c.path([(5.5, 3.7), (7.9, 3.7)], color=COOL, width=2.0, arrow="->")
    words(c, 6.7, 4.35, ["strong acid", "takes SO₃"], colour=COOL)
    for y0, xs in ((1.2, (1.7, 3.7)), (0.95, (3.7, 1.7))):
        c.path([(xs[0], y0), (xs[1], y0)], color=GREY, width=1.6, arrow="->")
    words(c, 2.7, 0.45, "there and back: no change")
    c.path([(9.2, 1.08), (12.2, 1.08)], color=RIGHT, width=2.0, arrow="->")
    words(c, 10.7, 0.45, "only there: it goes on")
