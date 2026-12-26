"""O3, Chapter 11, fig:ipr-half-life-against-water. The half-life on a scale of powers of ten, against the share of water."""

from _o3_11 import GREY, HALF, INKS, ORDER, STRUT, dots, graph, lg, page, words
from chb.figlib import FULL, figure


@figure("o3-11-half-life-against-water", size=(FULL, 2.75), kind="graph",
        alt="Eight points that fall from the upper left to the lower right. Without water half of the substance has reacted after 83 days, and in pure water after 21 seconds. The first step, from no water to 10 percent, is the largest one.")
def views(c):
    page(c, FULL, 2.75)
    f = graph(c, (1.7, 1.35, 11.0, 5.85), (0, 100), (1, 7), "water, percent by volume", "half-life in seconds", range(0, 101, 20), range(1, 8), None,
              ["10"] + [rf"$10^{k}$" for k in range(2, 8)])
    xs, ys = [100 - p for p in ORDER], [lg(HALF[p]) for p in ORDER]
    f.curve((xs, ys), color=INKS[0], width=1.0, dash="dashed")
    dots(c, f, xs, ys)
    for t, name in ((60, "1 minute"), (3600, "1 hour"), (86400, "1 day"), (30 * 86400, "30 days")):
        q = f(100, lg(t))
        c.segment((q[0], q[1]), (q[0] + 0.2, q[1]), color=GREY, width=0.8)
        words(c, q[0] + 0.3, q[1], name, "mutedtext")
    q = f(0, lg(HALF[100]))
    words(c, q[0] + 0.2, q[1] + 0.02, "83 days")
    q = f(10, lg(HALF[90]))
    words(c, q[0] + 0.2, q[1] + 0.12, "4.6 days, 18 times as fast")
    q = f(100, lg(HALF[0]))
    c.text((q[0] - 0.55, q[1] - 0.07), STRUT + "21 s", pos="left", gap=0)
