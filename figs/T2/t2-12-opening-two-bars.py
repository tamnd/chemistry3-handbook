"""T2, Chapter 12, fig:mbr-opening-two-bars. The heat that boils a cubic metre of sea water away, and the least work, to one scale, with a lens."""

from _t2 import FILL, GREY, HEAT, MARK, WATER, page, words
from _t2_01 import rect
from _t2_12 import BOIL, FIRST

from chb.figlib import FULL, figure


@figure("t2-12-opening-two-bars", size=(FULL, 2.7), kind="drawing",
        alt="A long red bar for 627 kWh of heat. Below it a line so thin that it can hardly be seen. A lens shows it forty times "
            "larger, as a small bar for 0.72 kWh beside a longer pale bar for the 3 kWh of a real plant.")
def views(c):
    page(c, FULL, 2.7)
    long = 11.8
    k = long / BOIL
    rect(c, 0.8, 4.6, 0.8 + long, 5.6, colour=HEAT, fill=HEAT, k=0.6)
    words(c, 6.7, 5.1, "heat to boil it away: 627 kWh")
    words(c, 0.8, 6.15, "one cubic metre of fresh water from the sea", pos="right")
    c.segment((0.8, 2.0), (0.8, 3.0), color=WATER, width=1.0)
    x, y, r = 5.2, 2.2, 1.75
    c.circle((x, y), r, color="mutedtext", width=1.2, fill="white", layer=FILL)
    c.segment((0.86, 2.6), (x - 1.3, y + 1.15), color="mutedtext", width=0.6, dash="dashed")
    c.segment((0.86, 2.4), (x - 1.3, y - 1.15), color="mutedtext", width=0.6, dash="dashed")
    a = x - 1.15
    rect(c, a, y - 0.1, a + 40 * k * FIRST, y + 0.8, colour=WATER, fill=WATER, k=0.35, layer=MARK)
    rect(c, a, y - 1.05, a + 40 * k * 3, y - 0.25, colour=GREY, fill=GREY, k=0.75, layer=MARK)
    c.segment((a + 40 * k * FIRST + 0.05, y + 0.35), (7.4, y + 0.75), color=GREY, width=0.5, layer=MARK)
    c.segment((a + 40 * k * 3 + 0.05, y - 0.65), (7.4, y - 0.75), color=GREY, width=0.5, layer=MARK)
    words(c, 7.45, y + 0.75, "the least work: 0.72 kWh", pos="right", colour=WATER)
    words(c, 7.45, y - 0.75, "a real plant: about 3 kWh", pos="right")
    words(c, x, 0.22, "40 times larger", colour="mutedtext")
