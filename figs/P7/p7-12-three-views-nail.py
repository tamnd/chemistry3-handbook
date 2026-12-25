"""P7, Chapter 12, fig:pou-three-views-nail. A nail in salt water: what you see, the particles, the symbols."""

from _p7 import CATION, METAL, STRUT, WATER, electron, liquid, page, plate, tint, vessel
from _p7_12 import OXIDIZED

from chb.figlib import BACK, FULL, MARK, figure

COLOURS = "real"
O = "#DC2626"


@figure("p7-12-three-views-nail", size=(FULL, 2.6), kind="three-views",
        alt="Left: an iron nail in a glass, brown water around its lower part. Middle: a wall of iron atoms; at the top an iron ion with two plus charges leaves, two electrons stay in the "
            "metal, and lower down an oxygen molecule takes electrons. Right: two arrows of equal length, the current of iron up and the current of oxygen down.")
def three(c):
    page(c, FULL, 2.6)
    y0, y1 = 1.0, 5.6
    liquid(c, 0.5, y0, 3.6, 4.5)
    c.path([(1.1, y0 + 0.05), (3.0, y0 + 0.05), (2.8, 1.75), (2.3, 2.3), (1.75, 2.3), (1.3, 1.75)], closed=True, color=None, fill=tint(OXIDIZED, 0.55), layer=BACK)
    plate(c, 1.93, y0 + 0.35, 2.17, 4.0)
    c.path([(1.93, y0 + 0.35), (2.05, y0 + 0.08), (2.17, y0 + 0.35)], closed=True, width=0.7, fill=tint(METAL, 0.15))
    plate(c, 1.75, 4.0, 2.35, 4.14)
    vessel(c, 0.5, y0, 3.6, 5.3)
    c.text((2.05, 0.6), STRUT + "you see")
    # the particles
    c.path([(6.15, y0), (9.0, y0), (9.0, y1), (6.15, y1)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
    for k in range(7):
        for j in range(3):
            if (k, j) != (5, 2):
                c.circle((4.8 + 0.62 * j, y0 + 0.31 + 0.655 * k), 0.3, width=0.5, fill=tint(METAL, 0.5), layer=BACK)
    top, low = y0 + 0.31 + 0.655 * 5, y0 + 0.31 + 0.655 * 1.5
    c.circle((7.2, top), 0.33, color=CATION, width=0.9, fill=tint(CATION, 0.85), layer=MARK)
    c.label((7.2, top), "2+", pos="center", color=CATION)
    c.arrow((6.3, top), (6.82, top), width=0.9)
    c.label((7.55, top), r"\mathrm{Fe^{2+}}", pos="right")
    for dx, dy in ((-0.22, 0.13), (-0.06, -0.14)):
        electron(c, 6.04 + dx, top + dy, 0.12)
    c.arrow((5.73, top - 0.42), (5.73, low + 0.72), width=1.8, color="#0F766E", layer=MARK)
    for dy in (-0.16, 0.16):
        c.circle((7.0, low + dy), 0.25, width=0.8, fill=tint(O, 0.45), layer=MARK)
    for dy in (-0.2, 0.2):
        electron(c, 6.03, low + dy, 0.12)
    c.arrow((6.2, low), (6.68, low), width=0.9)
    c.label((7.35, low), r"\mathrm{O_2}", pos="right")
    c.text((6.7, 0.6), STRUT + "the particles")
    # the symbols
    x0, mid = 9.9, 3.3
    c.segment((x0, mid), (13.2, mid), width=0.9)
    c.label((x0, mid), "0", pos="left", gap=2)
    c.arrow((10.6, mid), (10.6, mid + 1.7), width=2.0, color=OXIDIZED)
    c.arrow((12.1, mid), (12.1, mid - 1.7), width=2.0, color="#86198F")
    c.text((10.75, mid + 1.2), STRUT + "iron gives", pos="right", gap=1)
    c.text((11.95, mid - 1.2), STRUT + "oxygen takes", pos="left", gap=1)
    c.text((11.5, y1 - 0.05), r"$j_1 + j_2 = 0$")
    c.text((11.5, 0.6), STRUT + "the symbols")
