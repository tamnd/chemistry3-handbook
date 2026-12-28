from _p8 import EDGE, GRAIN, GREY, REPEL, STRUT, WATER, page, tint
from _p8_curve import arc

from chb.figlib import BACK, FILL, FULL, MARK, figure

COLOURS = "real"
ICE = "#DCEAF7"


@figure("p8-02-ice-in-a-hole", size=(FULL, 2.5), kind="drawing",
        alt="A straight hole in a grey solid, cut along its length and full of water. A light rod of ice lies in its middle, with a round "
            "end. A thin layer of liquid water is between the ice and the wall. Arrows mark the radius of the hole and the smaller radius "
            "of the ice.")
def ice(c):
    page(c, FULL, 2.5)
    y, h, r, x0, x1, end = 3.3, 1.25, 0.88, 0.5, 12.9, 8.0
    c.polygon([(x0, 1.2), (x1, 1.2), (x1, 5.4), (x0, 5.4)], color=None, fill=tint(GRAIN, 0.5), layer=BACK)
    c.polygon([(x0, y - h), (x1, y - h), (x1, y + h), (x0, y + h)], color=None, fill=tint(WATER, 0.45), layer=FILL)
    for k in (-1, 1):
        c.segment((x0, y + k * h), (x1, y + k * h), color=GREY, width=1.4)
    c.path([(x0, y - r), *arc(end, y, r, -90, 90), (x0, y + r)], closed=True, color=None, fill=ICE, layer=FILL + 1)
    c.path([(x0, y - r), *arc(end, y, r, -90, 90), (x0, y + r)], color=EDGE, width=1.8, layer=MARK)
    c.text((4.9, y + 0.42), "ice")
    c.text((11.0, y), "water")
    c.text((4.7, 5.08), "silica")
    c.arrow((end, y), arc(end, y, r, 40, 0)[0], color=REPEL, width=1.6, layer=MARK)
    c.text((end - 0.05, y - 0.25), STRUT + "radius of the ice", pos="left", gap=0, color=REPEL)
    c.arrow((1.6, y), (1.6, y + h), color="ink", width=1.4, layer=MARK)
    c.text((1.75, y), STRUT + "radius of the hole", pos="right", gap=0, size="small")
    c.segment((6.2, y - (h + r) / 2), (6.8, 0.8), color="muted", width=0.5, layer=MARK)
    c.text((6.8, 0.7), STRUT + "this layer stays liquid, 0.60 nm", pos="right", gap=2)
    c.segment(arc(end, y, r, 5, 0)[0], (9.6, 5.75), color="muted", width=0.5, layer=MARK)
    c.text((9.6, 5.85), STRUT + "round end: its radius decides", pos="right", gap=2, size="small")
