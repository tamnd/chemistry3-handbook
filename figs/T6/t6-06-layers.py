"""T6, Chapter 6, fig:rwy-layers. Six layers as upright walls with holes, between a vessel and houses."""

from _t6 import GREY, MADE, REMOVED, page, rect, says, tint, words
from _t6_06 import LAYERS

from chb.figlib import FULL, figure


@figure("t6-06-layers", size=(FULL, 3.2), kind="drawing",
        alt="From left to right: a closed vessel with a warm mixture, six upright walls with the numbers 1 to 6, and three houses. "
            "Each wall has a hole at another height. A red arrow starts at the vessel, goes through the hole of the first wall and "
            "stops at the second. Below stand the names: 1 know the danger, 2 small amount and slow feed, 3 cooling with a second "
            "source, 4 alarm and watch, 5 a way out for the pressure, 6 people outside who know.")
def views(c):
    page(c, FULL, 3.2)
    rect(c, 0.4, 4.0, 1.8, 6.3, colour="ink", width=1.8, fill=tint(MADE, 0.75))
    words(c, 1.1, 3.55, "mixture")
    for k, hole in enumerate((5.2, 6.2, 4.5, 5.7, 4.2, 6.4)):
        x = 3.0 + 1.35 * k
        ink = REMOVED if k < 3 else ("#B45309" if k == 3 else GREY)
        for y0, y1 in ((3.9, hole - 0.22), (hole + 0.22, 7.0)):
            rect(c, x - 0.13, y0, x + 0.13, y1, colour=ink, width=1.2, fill=tint(ink, 0.7))
        words(c, x, 3.55, str(k + 1), colour=ink)
    c.path([(1.9, 5.2), (4.18, 5.2)], arrow="->", color=MADE, width=2.4)
    for x, h in ((11.3, 0.7), (12.1, 0.9), (12.9, 0.7)):
        c.path([(x - 0.3, 4.0), (x + 0.3, 4.0), (x + 0.3, 4.0 + h), (x, 4.4 + h), (x - 0.3, 4.0 + h)], closed=True, color="ink", width=1.3, fill=tint(GREY, 0.8))
    c.segment((0.3, 4.0), (1.9, 4.0), color="ink", width=0.8)
    c.segment((10.9, 4.0), (13.3, 4.0), color="ink", width=0.8)
    words(c, 12.1, 3.55, "town")
    for k, layer in enumerate(LAYERS):
        words(c, 0.5 + 6.6 * (k // 3), 2.6 - 0.62 * (k % 3), f"{k + 1}  {layer}", pos="right", gap=0, colour=REMOVED if k < 3 else ("#B45309" if k == 3 else GREY))
    says(c, 13.2, 0.35, "drawn by us, each layer has a hole")
