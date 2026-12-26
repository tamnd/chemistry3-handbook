"""T2, Chapter 8, fig:eqs-history-coffey. A still with two towers in the manner of the 1830s, cut open."""

from _t2 import GREY, STILL, WATER
from _t2_08 import MAIN, MARK, page, rect, tint, words

from chb.figlib import FULL, figure


@figure("t2-08-history-coffey", size=(FULL, 3.55), kind="story",
        alt="Two square towers of wood, cut open. In the left one liquid runs down over six plates with holes and steam climbs "
            "through them. A pipe takes the vapour over to the right tower, where it climbs past a cold pipe in bends, and drops run "
            "back from it.")
def views(c):
    page(c, FULL, 3.55)
    def tower(x):
        rect(c, x, 0.9, x + 4.0, 7.9, colour=None, fill="#C9A46A", k=0.35)
        c.polygon([(x + 0.28, 1.18), (x + 3.72, 1.18), (x + 3.72, 7.62), (x + 0.28, 7.62)], fill="#FFFFFF", color="#6B4A1E", width=1.2, layer=MAIN)
        c.polygon([(x, 0.9), (x + 4.0, 0.9), (x + 4.0, 7.9), (x, 7.9)], fill=None, color="#6B4A1E", width=1.4, layer=MAIN)
        for h in (2.5, 4.4, 6.3):
            for a, b in ((x, x + 0.28), (x + 3.72, x + 4.0)):
                c.segment((a, h), (b, h), color="#6B4A1E", width=0.8)


    tower(1.0)
    tower(7.6)
    for i in range(6):
        y = 2.0 + 0.9 * i
        a, b = (1.28, 4.2) if i % 2 else (1.8, 4.72)
        for k in range(12):
            d = (b - a) / 12
            c.segment((a + d * k, y), (a + d * (k + 0.6), y), color="ink", width=2.0, layer=MARK)
        c.polygon([(a, y + 0.05), (b, y + 0.05), (b, y + 0.2), (a, y + 0.2)], fill=tint(STILL, 0.45), color=None, width=0, layer=MARK)
        e = b + 0.16 if i % 2 else a - 0.16
        c.arrow((e, y + 0.35), (e, y - 0.45), color=STILL, width=1.2)
        for x in (2.4, 3.6):
            c.arrow((x, y + 0.32), (x, y + 0.72), color=WATER, width=1.1)
    words(c, 0.8, 1.6, "steam", pos="left", colour=WATER)
    c.arrow((0.3, 1.25), (1.7, 1.25), color=WATER, width=1.8)
    c.path([(3.0, 7.75), (3.0, 8.45), (6.75, 8.45), (6.75, 1.6), (8.2, 1.6)], color=WATER, width=1.8, arrow="->")
    pipe = [(11.9, 7.1)]
    for i in range(7):
        ends = [(10.9, 7.1 - 0.75 * i), (8.3, 7.1 - 0.75 * i)]
        pipe += ends if i % 2 == 0 else ends[::-1]
    c.path(pipe, color=GREY, width=3.2, layer=MARK)
    for i in range(6):
        for x in (8.8, 9.6, 10.4):
            c.circle((x + (0.3 if i % 2 else 0), 6.75 - 0.75 * i), 0.055, fill=STILL, color=STILL, width=0.3, layer=MARK)
    words(c, 6.55, 4.4, "vapour", pos="left", colour=WATER)
    words(c, 12.0, 7.1, ["cold", "pipe"], pos="right")
