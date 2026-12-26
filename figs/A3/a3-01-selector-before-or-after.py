"""A3, Chapter 1, fig:ins-order. The selector before the cup, or behind it with a row of detectors."""

from _a3 import STRUT, page, tint
from _a3_01 import cell, diode, lamp
from chb.figlib import FULL, figure

COLOURS = "real"
SIX = ("#6D28D9", "#2563EB", "#0891B2", "#16A34A", "#D97706", "#DC2626")


@figure("a3-01-selector-before-or-after", size=(FULL, 2.65), kind="drawing",
        alt="Two rows. Above: a lamp, a selector, one green ray through a cup, one detector. Below: a lamp, light of six colours goes through the cup "
            "together, then a selector parts them, and a row of six detectors takes one colour each.")
def order(c):
    page(c, FULL, 2.65)
    y = 5.0
    c.text((0.1, y + 1.3), STRUT + "one colour at a time", pos="right", gap=0)
    lamp(c, 1.0, y, 0.34)
    for k, ink in enumerate(SIX):
        d = 0.085 * (2.5 - k)
        c.segment((1.75, y + d), (4.0, y + d), color=ink, width=1.8)
    c.segment((5.0, y), (10.9, y), color=SIX[3], width=2.2)
    cell(c, 7.2, y - 0.75, 0.9, 1.4, fill="#8CBCEB")
    c.segment((7.2, y), (8.1, y), color=SIX[3], width=1.6)
    c.rounded_rect(4.0, y - 0.55, 5.0, y + 0.55, 0.1, fill=tint("#86198F", 0.85), color="#86198F", width=1.3)
    diode(c, 10.95, y, h=0.8)
    for x, w in ((1.0, "lamp"), (4.5, "selector"), (7.65, "cup"), (11.2, "one detector")):
        c.text((x, y - 1.1), STRUT + w, color="mutedtext")
    c.segment((0.1, 3.35), (13.36, 3.35), color="light", width=0.6)
    y = 1.5
    c.text((0.1, y + 1.4), STRUT + "all colours at once", pos="right", gap=0)
    lamp(c, 1.0, y, 0.34)
    cell(c, 4.05, y - 0.75, 0.9, 1.4, fill="#8CBCEB")
    for k, ink in enumerate(SIX):
        d = 0.085 * (2.5 - k)
        c.segment((1.75, y + d), (7.2, y + d), color=ink, width=1.8)
        up = 0.4 * (2.5 - k)
        c.segment((8.2, y + d), (10.9, y + up), color=ink, width=1.8)
        c.polygon([(10.95, y + up - 0.16), (11.25, y + up - 0.16), (11.25, y + up + 0.16), (10.95, y + up + 0.16)], fill=tint("#0F6868", 0.45), color="#0F6868", width=1.0)
    c.rounded_rect(7.2, y - 0.55, 8.2, y + 0.55, 0.1, fill=tint("#86198F", 0.85), color="#86198F", width=1.3)
    c.path([(4.05, y + 0.65), (4.05, y - 0.75), (4.95, y - 0.75), (4.95, y + 0.65)], color="#5B6472", width=1.6)
    for x, w in ((1.0, "lamp"), (4.5, "cup"), (7.7, "selector")):
        c.text((x, y - 1.1), STRUT + w, color="mutedtext")
    c.text((11.45, y + 0.2), STRUT + "a row of", pos="right", gap=0, color="mutedtext")
    c.text((11.45, y - 0.25), STRUT + "detectors", pos="right", gap=0, color="mutedtext")
