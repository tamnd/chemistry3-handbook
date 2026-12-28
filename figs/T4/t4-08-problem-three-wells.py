"""T4, Chapter 8: a heap, three wells, and the sulfate in their water over five years"""

from _t4_08 import arrow, dot, graph, GREY, GYPSUM_INK, heap, MASS, page, RIGHT, ROCK_INK, says, tint, water, words, WRONG

from chb.figlib import FULL, figure

H = 3.2


@figure("t4-08-problem-three-wells", size=(FULL, H), aspect="auto", kind="graph",
        alt="Above, a heap from the side with ground water that flows to the right under it. Well 1 stands before the heap, well 2 stands 50 metres behind it, well 3 stands 300 metres behind it. Below, a graph of the sulfate in milligrams a litre for years 1 to 5. Wells 1 and 3 stay near 40. Well 2 has 43 and 45 in the first two years, then 120, 280 and 430.")
def f(c):
    page(c, FULL, H)
    c.polygon([(0.2, 5.3), (13.3, 5.3), (13.3, 6.55), (0.2, 6.55)], fill=tint(ROCK_INK, 0.8), color=None)
    c.polygon([(0.2, 5.3), (13.3, 5.3), (13.3, 5.85), (0.2, 5.85)], fill=tint(MASS, 0.6), color=None)
    heap(c, 2.6, 6.2, 6.55, 1.0)
    arrow(c, [(3.2, 5.57), (5.4, 5.57)], colour=MASS, width=1.6)
    for x, name, ink in ((1.4, "well 1", RIGHT), (6.8, "well 2", WRONG), (12.2, "well 3", MASS)):
        c.polygon([(x - 0.1, 5.45), (x + 0.1, 5.45), (x + 0.1, 6.85), (x - 0.1, 6.85)], fill="#ffffff", color=ink, width=1.2)
        words(c, x, 7.2, name, colour=ink)
    words(c, 7.05, 6.85, "50 m behind the heap", pos="right", colour=GREY)
    words(c, 11.95, 6.85, "300 m", pos="left", colour=GREY)
    f = graph(c, (0.7, 5.3), (0, 480), (1.5, 1.35, 10.9, 4.35), (1, 2, 3, 4, 5), (0, 100, 200, 300, 400), "year", "sulfate, milligrams in a litre", down=0.7)
    LINES = (("well 1", RIGHT, (41, 39, 40, 42, 40)), ("well 3", MASS, (38, 40, 41, 39, 41)), ("well 2", WRONG, (43, 45, 120, 280, 430)))
    for name, ink, values in LINES:
        c.path([f(k, v) for k, v in enumerate(values, 1)], color=ink, width=1.5)
        for k, v in enumerate(values, 1):
            dot(c, *f(k, v), "invented", ink, 3.0)
    words(c, 11.05, f(0, 430)[1], "well 2", pos="right", colour=WRONG)
    words(c, 11.05, f(0, 40)[1], "wells 1 and 3", pos="right", colour=MASS)
    says(c, 13.3, 0.35, "invented")
