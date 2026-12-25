"""P7, Chapter 12, fig:pou-salt-breaks-in. A hole in the skin, from the side."""

import math

from _p7 import METAL, STRUT, WATER, electron, ion, page, tint

from chb.figlib import BACK, FULL, MARK, figure

O = "#DC2626"


@figure("p7-12-salt-breaks-in", size=(FULL, 2.8), kind="particles",
        alt="A block of metal under water with a thin skin on top. In the middle the skin has a gap and under it lies a round pit. Metal ions with two plus charges leave the pit, chloride "
            "ions move into it. Electrons run in the metal to both sides, and oxygen molecules take them at the skin.")
def salt(c):
    page(c, FULL, 2.8)
    top, m, r = 3.6, 6.73, 1.75
    c.path([(0.3, top), (13.16, top), (13.16, 6.9), (0.3, 6.9)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
    arc = [(m + r * math.cos(a), top + 1.25 * r * math.sin(a)) for a in (math.pi + math.pi * k / 40 for k in range(41))]
    c.path([(0.3, 0.7), (0.3, top), *arc, (13.16, top), (13.16, 0.7)], closed=True, width=0.6, fill=tint(METAL, 0.45), layer=BACK)
    c.path(arc, closed=True, color=None, fill=tint("#CA8A04", 0.72), layer=BACK)
    for a, b in ((0.3, m - 0.75), (m + 0.75, 13.16)):
        c.path([(a, top), (b, top), (b, top + 0.16), (a, top + 0.16)], closed=True, width=0.5, fill="#92400E", layer=MARK)
    for x, y, up in ((m - 0.95, 2.6, 0), (m + 0.15, 2.0, 0), (m - 0.3, 4.75, 1)):
        ion(c, x, y, 1, 0.2)
        if up:
            c.arrow((x, 3.0), (x, 4.45), width=0.9, layer=MARK)
            c.label((x - 0.2, y + 0.05), r"\mathrm{M^{2+}}", pos="left", gap=2)
    for x, y, down in ((m + 0.95, 2.75, 0), (m - 0.5, 2.05, 0), (m + 0.4, 4.75, 1)):
        ion(c, x, y, -1, 0.2)
        if down:
            c.arrow((x, 4.45), (x, 3.0), width=0.9, layer=MARK)
            c.label((x + 0.2, y + 0.05), r"\mathrm{Cl^-}", pos="right", gap=2)
    c.text((m, 1.0), STRUT + "in the pit: salty, acidic")
    for s in (-1, 1):
        for d in (2.35, 3.05, 3.75):
            electron(c, m + s * d, 2.75, 0.13)
        c.arrow((m + s * 4.0, 2.75), (m + s * 4.6, 3.45), width=0.9, layer=MARK)
        for d in (4.55, 4.95):
            c.circle((m + s * d, 4.55), 0.24, width=0.8, fill=tint(O, 0.45), layer=MARK)
        c.arrow((m + s * 4.75, 4.25), (m + s * 4.75, 3.85), width=0.9, layer=MARK)
        c.label((m + s * 4.75, 4.85), r"\mathrm{O_2}", pos="above", gap=1)
    c.text((0.5, 3.98), STRUT + "skin", pos="right", gap=0)
    c.text((0.6, 1.0), STRUT + "metal", pos="right", gap=0)
    c.text((0.5, 6.5), STRUT + "salt water, pH as before", pos="right", gap=0)
