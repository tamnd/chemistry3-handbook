"""T3, Chapter 1, fig:www-problem-after-the-end. The filling of 400 t in each of 25 years, with room for the line of the content."""

from _t3 import GREY, MASS, page, words
from _t3_01 import graph, rect
from chb.figlib import FULL, figure


@figure("t3-01-problem-after-the-end", size=(FULL, 2.75), kind="graph",
        alt="A graph from the year 0 to 45. Twenty-five blue-grey bars, each 400 tonnes high, stand from the year 1 to 25. After "
            "that there are no bars. A second scale on the frame reaches to 8000 tonnes, and the line of the content is missing.")
def views(c):
    page(c, FULL, 2.75)
    f = graph(c, (1.6, 1.25, 12.8, 5.7), (0, 45), (0, 8000), range(0, 46, 5), range(0, 8001, 2000), "years", "tonnes")
    for n in range(1, 26):
        p, q = f(n - 0.85, 0), f(n - 0.15, 400)
        rect(c, p[0], p[1], q[0], q[1], MASS, MASS, 0.45, 0.6)
    words(c, *f(1, 1050), "filled in: 400 t in each year", pos="right", colour=MASS)
    words(c, *f(26, 5200), ["What is in the floors?", "Draw the line here."], pos="right", colour=GREY)
    c.arrow(f(26, 1500), f(25.1, 250), color=GREY, width=0.8)
    words(c, *f(26.3, 1750), "the last filling", pos="right", colour=GREY)
