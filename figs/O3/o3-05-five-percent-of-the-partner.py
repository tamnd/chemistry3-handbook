"""O3, Chapter 5, fig:hid-five-percent. How much of B is used up at the end of a run, against the excess."""

from _o3 import GREY, POINT, STRUT
from _o3_05 import B_INK, graph, lg, page

from chb.figlib import FULL, figure


@figure("o3-05-five-percent-of-the-partner", size=(FULL, 2.15), kind="graph",
        alt="A straight falling line on two logarithmic axes. An excess of 10 loses 10 percent, 20 loses 5 percent, 100 loses 1 percent and 1000 loses 0.1 percent.")
def views(c):
    page(c, FULL, 2.15)
    f = graph(c, (2.2, 1.25, 11.6, 4.5), (0, 3), (-1, 2), "how many times as much B as A at the start", "B used up at the end, in percent",
              (0, 1, 2, 3), (-1, 0, 1, 2), ["1", "10", "100", "1000"], ["0.1", "1", "10", "100"])
    f.curve(([0, 3], [2, -1]), color=B_INK)
    for x, words, pos in ((10, r"10 times: 10\,\%", "right"), (20, r"20 times: 5\,\%", "left"), (100, r"100 times: 1\,\%", "right")):
        p = f(lg(x), lg(100 / x))
        c.circle(tuple(p), 0.085, fill="white", color=POINT, width=1.0)
        c.text((p[0] + (0.2 if pos == "right" else -0.2), p[1] + (0.2 if pos == "right" else -0.27)), STRUT + words, pos=pos)
    y = f(0, lg(5))[1]
    c.segment((2.2, y), tuple(f(lg(20), lg(5))), color=GREY, width=0.8, dash="dashed")
