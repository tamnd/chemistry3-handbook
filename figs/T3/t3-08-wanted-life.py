"""T3, Chapter 8, fig:dgr-wanted-life. How long five things are used and how long they last where they are lost, on a scale of tens."""

from _t3 import GREY, MARK, RIGHT, WRONG, page, says, words
from _t3_03 import Paper
from _t3_08 import left, water

from chb.figlib import FULL, figure


@figure("t3-08-wanted-life", size=(FULL, 3.4), kind="graph",
        alt="Five lines on a scale from one minute to a thousand years. A thin bag is used for half an hour and lasts for decades. "
            "A drinking straw is used for minutes. Washing powder is used for an hour and is gone in days. A fishing line is used "
            "for two years and lasts for centuries. A water pipe is used for 80 years and lasts a little longer.")
def views(c):
    page(c, FULL, 3.4)
    MIN, HOUR, DAY = 1, 60, 1440
    Y = 365.25 * DAY
    f = Paper(c, (3.3, 12.7), (1.65, 7.7), (1, 1000 * Y), (0, 5), xlog=True)
    f.bottom([MIN, HOUR, DAY, 30 * DAY, Y, 10 * Y, 100 * Y, 1000 * Y], names=["minute", "hour", "day", "month", "year", "10", "100", "1000 y"], grid=True)
    for k, (name, used, lasts) in enumerate((("thin bag", 30, 50 * Y), ("drinking straw", 10, 100 * Y), ("fishing line", 2 * Y, 300 * Y), ("water pipe", 80 * Y, 150 * Y), ("washing powder", HOUR, 7 * DAY))):
        y = 7.1 - 1.12 * k
        a, b = f.at(used, 0)[0], f.at(lasts, 0)[0]
        c.segment((a, y), (b, y), color=GREY, width=1.4, dash="dotted")
        c.circle((a, y), 0.14, fill=RIGHT, color=RIGHT, layer=MARK)
        c.polygon([(b - 0.14, y - 0.14), (b + 0.14, y - 0.14), (b + 0.14, y + 0.14), (b - 0.14, y + 0.14)], fill="white", color=WRONG, width=1.6, layer=MARK)
        words(c, 3.1, y, name, pos="left")
    c.circle((0.5, 0.5), 0.12, fill=RIGHT, color=RIGHT)
    words(c, 0.75, 0.5, "used", pos="right", colour=RIGHT)
    c.polygon([(2.2, 0.38), (2.44, 0.38), (2.44, 0.62), (2.2, 0.62)], fill="white", color=WRONG, width=1.6)
    words(c, 2.6, 0.5, "lasts where it is lost", pos="right", colour=WRONG)
    says(c, 13.1, 0.5, "our round numbers")
