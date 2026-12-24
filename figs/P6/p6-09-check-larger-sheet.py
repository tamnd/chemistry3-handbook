"""P6, Chapter 9, fig:lef-check-larger. Three places for the sheet with 49 molecules."""

from _p6_09 import FULL, LIEB, MANY, MARK, SMALL, WAY, each, graph, page, tint, words
from chb.figlib import figure

W = 0.8 * FULL


@figure("p6-09-check-larger-sheet", size=(W, 2.8), kind="graph",
        alt="Molecules from 0 to 60, ways for each molecule from 1.50 to 1.79. Dots at 9, 16, 25 and 36 fall to 1.587; the dot for 4 lies "
            "far above. A line at Lieb's number. At 49 molecules three rings: A at the height of the dot for 36, B a little lower, C "
            "below the line.")
def f(c):
    page(c, W, 2.8)
    g = graph(c, (1.6, 1.3, 10.3, 6.2), (0, 60), (1.5, 1.79), [0, 10, 20, 30, 40, 50], [1.5, 1.6, 1.7], "molecules in the sheet",
              "ways for each molecule")
    c.segment(g(0, LIEB), g(60, LIEB), color=MANY, width=1.4)
    words(c, *g(1, LIEB - 0.012), "Lieb's number", pos="right", size=SMALL, color=MANY)
    for n in (9, 16, 25, 36):
        c.circle(g(n, each(n)), 0.1, color=MANY, fill=tint(MANY, 0.3), width=1.0, layer=MARK)
    c.segment(g(4, 1.752), g(4, 1.785), color=MANY, width=1.2, arrow="->")
    words(c, *g(5.2, 1.775), "4 molecules: 2.060", pos="right", size=SMALL, color=MANY)
    assert f"{each(49):.3f}" == "1.574"
    for s, v in (("A", each(36)), ("B", each(49)), ("C", 1.522)):
        c.circle(g(49, v), 0.1, color=WAY, fill="white", width=1.4, layer=MARK)
        words(c, g(49, v)[0] + 0.32, g(49, v)[1] + (0.06 if s == "A" else -0.05 if s == "B" else 0), s, color=WAY)
