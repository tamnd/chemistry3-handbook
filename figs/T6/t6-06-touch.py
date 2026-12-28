"""T6, Chapter 6, fig:rwy-touch. The line of a larger cube that only touches the curve, ten degrees above the wall."""

from _t6 import GREY, page, says, words
from _t6_06 import LAST, TOUCH, blue, fast, heats, hoop, red, same

from chb.figlib import FULL, figure


@figure("t6-06-touch", size=(FULL, 3.0), kind="graph",
        alt="The same red curve with a flatter blue line. The line meets the curve at one single point, at 310 kelvins and 2.8 "
            "watts, and is below the curve everywhere else.")
def views(c):
    page(c, FULL, 3.0)
    at = heats(c, (1.5, 1.6, 9.2, 6.2), ts=(297, 323), tt=(300, 305, 310, 315, 320), top=8, yy=(0, 2, 4, 6, 8))
    red(c, at, 297, 323, top=8)
    blue(c, at, LAST, top=6.2, right=323)
    hoop(c, at(TOUCH, fast(TOUCH)))
    same(fast(TOUCH), 2.8, 1)
    same(TOUCH, 310, 0)
    a = at(TOUCH, 0)
    c.path([a, (a[0], at(0, fast(TOUCH))[1] - 0.17)], color=GREY, width=0.9, dash="dashed")
    c.path([(at(300, 0)[0], at(0, 0.45)[1]), (a[0], at(0, 0.45)[1])], arrow="<->", color=GREY, width=0.9)
    words(c, (at(300, 0)[0] + a[0]) / 2 + 0.35, at(0, 0.9)[1], "10 K", colour=GREY)
    words(c, 9.7, 5.4, ["One meeting,", "and only one."], pos="right", gap=0)
    words(c, 9.7, 3.6, ["One degree more,", "and it goes on", "by itself."], pos="right", gap=0)
    says(c, 13.2, 0.35, "computed, the last cube that can stand still")
