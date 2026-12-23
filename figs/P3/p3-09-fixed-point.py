"""P3, Chapter 9, fig:ice-cell. A triple point cell, cut open."""

from _p3_09 import GAS, GLASS, HEAT, ICE, POOL, SOLID, STEAM, WATER, page, rect, words

from chb.figlib import WIDE, figure


@figure("p3-09-fixed-point", size=(WIDE, 3.0), aspect="auto", kind="apparatus",
        alt="A sealed glass cylinder with a tube that goes in from above. Water fills most of it, a coat of ice sits round the tube, and vapour stands above the water. A thermometer is in the tube. It shows 273.16 kelvin.")
def cell(c):
    page(c, WIDE, 3.0)
    x, r, t = 3.4, 1.75, 0.5
    c.path([(x - r, 6.1), (x - r, 1.0), (x - 0.8 * r, 0.45), (x + 0.8 * r, 0.45), (x + r, 1.0), (x + r, 6.1)], closed=True, fill=GAS, color=None)
    c.path([(x - r, 5.0), (x - r, 1.0), (x - 0.8 * r, 0.45), (x + 0.8 * r, 0.45), (x + r, 1.0), (x + r, 5.0)], closed=True, fill=POOL, color=None)
    c.path([(x - t - 0.42, 5.15), (x - t - 0.5, 3.0), (x - t - 0.35, 1.35), (x, 0.95), (x + t + 0.35, 1.35), (x + t + 0.5, 3.0), (x + t + 0.42, 5.15)], closed=True, fill=SOLID, color=ICE, width=1.0)
    c.segment((x - r, 5.0), (x - t - 0.42, 5.0), color=WATER, width=1.0)
    c.segment((x + t + 0.42, 5.0), (x + r, 5.0), color=WATER, width=1.0)
    rect(c, x - t, 1.55, x + t, 7.1, "white", None)
    c.path([(x - t, 7.1), (x - t, 1.55), (x + t, 1.55), (x + t, 7.1)], color="ink", width=1.4)
    c.path([(x - t, 6.1), (x - r, 6.1), (x - r, 1.0), (x - 0.8 * r, 0.45), (x + 0.8 * r, 0.45), (x + r, 1.0), (x + r, 6.1), (x + t, 6.1)], color="ink", width=1.4)
    c.segment((x, 1.95), (x, 7.4), color=HEAT, width=3.4)
    for y, words_, col, to in ((5.6, "vapour, 612 Pa", STEAM, x + 1.3), (4.3, "water", WATER, x + 1.5), (3.2, "a coat of ice", ICE, x + 0.75)):
        c.segment((to, y), (5.9, y), color=col, width=0.8)
        words(c, 6.05, y, words_, col, pos="right")
    words(c, 6.05, 7.0, "273.16 K", HEAT, pos="right", size="normalsize")
    c.segment((x + 0.1, 7.0), (5.9, 7.0), color=HEAT, width=0.8)
    words(c, 6.05, 1.3, "sealed glass", "mutedtext", pos="right")
    c.segment((x + r, 1.3), (5.9, 1.3), color="muted", width=0.8)
    assert GLASS
