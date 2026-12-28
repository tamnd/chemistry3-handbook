"""M3, Chapter 4, section 1. Young's modulus of twelve materials."""

# names
import math

from _m3 import CERAMIC, COMPOSITE, METAL, POLYMER, arrow, dot, page, says, words
from _m3_04 import kind

from chb.figlib import BACK, FULL, figure
# end

H = 3.3
ROWS = (("rubber", 0.00105, 0.00105, POLYMER, "polymers"), ("polyethylene, dense", 0.97, 1.38, POLYMER, ""), ("polystyrene", 2.5, 3.5, POLYMER, ""),
        ("beech, along the grain", 9.5, 11.9, COMPOSITE, "composites"), ("mother of pearl", 70, 70, COMPOSITE, ""),
        ("aluminium", 68, 68, METAL, "metals"), ("brass", 106, 106, METAL, ""), ("copper", 110, 110, METAL, ""), ("steel", 200, 200, METAL, ""),
        ("window glass", 47.7, 83.6, CERAMIC, "ceramics and glass"), ("tungsten carbide", 600, 686, CERAMIC, ""), ("diamond", 1050, 1210, CERAMIC, ""))


@figure("m3-04-ladder-of-moduli", size=(FULL, H), kind="graph",
        alt="Twelve materials on a line with powers of ten from 0.001 to 1000 gigapascals. Polymers: rubber 0.001, dense polyethylene about 1.2, polystyrene about 3. Composites: beech about 11, mother of pearl 70. Metals: aluminium 68, brass 106, copper 110, steel 200. Ceramics and glass: window glass 48 to 84, tungsten carbide 600 to 686, diamond 1050 to 1210.")
def ladder(c):
    page(c, FULL, H)
    x0, x1, top, step = 4.2, 11.0, 7.75, 0.5

    def at(v):
        return x0 + (x1 - x0) * (math.log10(v) + 3) / 6.3

    y1 = top - step * 11 - 0.35
    for p, t in ((-3, "0.001"), (-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10"), (2, "100"), (3, "1000")):
        c.segment((at(10**p), y1), (at(10**p), top + 0.25), color="light", width=0.7, layer=BACK)
        words(c, at(10**p), y1 - 0.3, t)
    c.path([(x0, y1), (x1 + 0.2, y1)], arrow="->", width=1.0)
    words(c, (x0 + x1) / 2, y1 - 0.75, "Young's modulus in GPa", colour="mutedtext")
    for k, (name, lo, hi, colour, group) in enumerate(ROWS):
        y = top - step * k
        words(c, x0 - 0.2, y, name, pos="left", gap=0)
        if hi > lo:
            c.segment((at(lo), y), (at(hi), y), color=colour, width=5)
        dot(c, at(math.sqrt(lo * hi)), y, colour=colour, r=0.12)
        if group:
            words(c, x1 + 0.35, y, group, pos="right", gap=0, colour=colour)
            if k:
                c.segment((0.3, y + step / 2), (13.3, y + step / 2), color="light", width=0.6, layer=BACK)
    says(c, 13.35, 0.3, "measured by others, a thick line is a range")
