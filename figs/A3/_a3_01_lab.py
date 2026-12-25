"""The card of the lab lab:ins-stripes: eight fields of 32 mm with stripes that repeat every 4 mm, and an instrument for cloudy water."""

from _a3 import STRUT, tint
from _a3_01 import BODY, diode, lamp, screen

INK, PAPER, EDGE = "#000000", "#FFFFFF", "#9CA3AF"
# the white share of the width of each field, and its name. Turned upside down, the bright side of the window falls on the other half.
CARD = ((1.0, "1"), (0.25, "1/4"), (0.625, "5/8"), (0.0, "0")), ((0.375, "3/8"), (0.75, "3/4"), (0.125, "1/8"), (0.5, "1/2"))
PERIOD, REPEATS = 0.4, 8                  # centimetres


def stripes(c, x, y, h, white, period=PERIOD, repeats=REPEATS, ink=INK, paper=PAPER):
    """A field of upright stripes with its lower left corner at (x, y). In each repeat the black part comes first."""
    w = period * repeats
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=paper, color=EDGE, width=0.4)
    if white <= 0:
        c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=ink, color=ink, width=0.01)
    elif white < 1:
        for k in range(repeats):
            a = x + k * period
            b = a + period * (1 - white)
            c.polygon([(a, y), (b, y), (b, y + h), (a, y + h)], fill=ink, color=ink, width=0.01)


def cloud_meter(c, names=False):
    """An instrument for cloudy water from above: a lamp, a round cup, a diode beside it at a right angle, a converter and a screen."""
    c.rounded_rect(0.1, 0.1, 10.7, 5.6, 0.2, color=BODY, width=1.6, fill="#F7F8FA")
    x, y = 4.7, 3.75
    c.polygon([(1.5, y - 0.22), (x + 0.85, y - 0.22), (x + 0.85, y + 0.22), (1.5, y + 0.22)], fill="#FFF3BF", color="#FFF3BF", width=0.2)
    lamp(c, 1.25, y, 0.34)
    c.polygon([(9.9, y - 0.5), (10.1, y - 0.5), (10.1, y + 0.5), (9.9, y + 0.5)], fill="#111827", color="#111827", width=0.5)
    c.polygon([(x + 0.85, y - 0.22), (9.9, y - 0.22), (9.9, y + 0.22), (x + 0.85, y + 0.22)], fill="#FFF3BF", color="#FFF3BF", width=0.2)
    c.circle((x, y), 0.85, fill="#D9EDFB", color="#5B6472", width=1.6, opacity=0.6)
    d = (x, 1.95)
    c.polygon([(d[0] - 0.45, d[1] - 0.24), (d[0] + 0.45, d[1] - 0.24), (d[0] + 0.45, d[1]), (d[0] - 0.45, d[1])], fill=tint("#0F6868", 0.45), color="#0F6868", width=1.2)
    c.path([(d[0] - 0.2, d[1] - 0.24), (d[0] - 0.2, 0.75), (6.2, 0.75)], color="#0F6868", width=1.1)
    c.path([(d[0] + 0.2, d[1] - 0.24), (d[0] + 0.2, 1.1), (6.2, 1.1)], color="#0F6868", width=1.1)
    c.rounded_rect(6.2, 0.5, 7.5, 1.4, 0.08, fill="#D1D5DB", color=BODY, width=1.2)
    c.segment((7.5, 0.95), (8.2, 0.95), color=BODY, width=1.1)
    screen(c, 9.1, 0.95, "?" if not names else "number", w=1.8, h=0.85)
    if names:
        c.text((1.25, y - 0.95), STRUT + "source", color="#A16207")
        c.text((x, y + 1.2), STRUT + "sample", color="#1D4ED8")
        c.text((d[0] - 0.65, d[1] - 0.12), STRUT + "detector", pos="left", gap=0, color="#0F6868")
        c.arrow((x, y - 0.25), (x, 2.05), color="#86198F", width=1.4)
        c.text((x + 0.75, 2.75), STRUT + "selector: only light", pos="right", gap=0, color="#86198F")
        c.text((x + 0.75, 2.25), STRUT + "that turns aside", pos="right", gap=0, color="#86198F")
        c.text((9.75, y + 0.85), STRUT + "black end", pos="left", gap=0, color="mutedtext")
    else:
        c.text((1.25, y - 0.95), STRUT + "lamp")
        c.text((x, y + 1.2), STRUT + "cup")
        c.text((d[0] - 0.65, d[1] - 0.12), STRUT + "diode", pos="left", gap=0)
        c.text((6.85, 1.75), STRUT + "converter")
        c.text((9.75, y + 0.85), STRUT + "black end", pos="left", gap=0)


__all__ = ["CARD", "EDGE", "INK", "PAPER", "PERIOD", "REPEATS", "cloud_meter", "stripes"]
