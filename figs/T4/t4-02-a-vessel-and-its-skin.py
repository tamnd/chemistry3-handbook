"""T4, Chapter 2, fig:fed-a-vessel-and-its-skin. Eight small tanks and one large tank of the same volume, with their walls."""

from _t4_02 import FULL, GREY, MASS, figure, page, rect, tank, words


@figure("t4-02-a-vessel-and-its-skin", size=(FULL, 2.8), kind="drawing",
        alt="On the left eight small tanks, on the right one tank that is twice as wide and twice as high. Both hold the same volume. A bar below shows the wall: 8 parts for the small tanks and 4 parts for the "
            "large one.")
def views(c):
    page(c, FULL, 2.8)
    r = 0.62
    for i in range(8):
        tank(c, 1.1 + 1.55 * (i % 4), 4.35 - 2.0 * (i // 4), r)
    tank(c, 10.4, 2.45, 2 * r)
    words(c, 3.4, 6.65, "eight small tanks")
    words(c, 10.4, 6.65, "one large tank")
    for x, n in ((1.0, 8), (9.2, 4)):
        for k in range(n):
            rect(c, x + 0.6 * k, 0.95, x + 0.6 * k + 0.6, 1.3, colour=MASS, fill=MASS, k=0.5, width=0.7)
    words(c, 3.4, 0.45, "wall: 8 parts")
    words(c, 10.4, 0.45, "wall: 4 parts")
    words(c, 7.65, 4.0, ["the same", "volume"], colour="mutedtext")
    c.segment((7.65, 0.9), (7.65, 3.4), color=GREY, width=0.6, dash="dotted")
    c.segment((7.65, 4.6), (7.65, 6.4), color=GREY, width=0.6, dash="dotted")
