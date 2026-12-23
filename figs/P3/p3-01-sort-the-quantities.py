"""P3, Chapter 1, fig:zer-sort. Twelve quantities in two columns, and the test with two equal blocks."""

from _p3 import GREY, HEAT, STRUT, WORK, page, tint
from _p3_01 import STEEL

from chb.figlib import FULL, figure

W, H = FULL, 2.85
EXT = ("mass", "volume", "amount", "number of atoms", "energy", "heat capacity")
INT = ("temperature", "pressure", "density", "concentration", "molar volume", "boiling point")


@figure("p3-01-sort-the-quantities", size=(W, H), kind="drawing",
        alt="Two columns. Extensive: mass, volume, amount, number of atoms, energy, heat capacity. Intensive: temperature, pressure, density, concentration, molar volume, boiling point. Below is "
            "the test: two steel blocks of 20 grams and 20 degrees are pushed together. Together they have 40 grams, and still 20 degrees.")
def sort(c):
    page(c, W, H)
    for x0, name, words, colour in ((0.15, "extensive: it doubles", EXT, WORK), (6.95, "intensive: it stays", INT, HEAT)):
        c.rounded_rect(x0, 2.95, x0 + 6.35, 7.1, 0.12, color=colour, width=0.9, fill=tint(colour, 0.95))
        c.text((x0 + 3.17, 6.72), STRUT + name, color=colour)
        for k, w in enumerate(words):
            x, y = x0 + 1.65 + 3.05 * (k % 2), 5.95 - 1.12 * (k // 2)
            c.rounded_rect(x - 1.42, y - 0.4, x + 1.42, y + 0.4, 0.1, color=GREY, width=0.7, fill="white")
            c.text((x, y), STRUT + w)
    y = 0.95
    for x in (1.2, 3.6):
        c.polygon([(x - 0.5, y), (x + 0.5, y), (x + 0.5, y + 1.0), (x - 0.5, y + 1.0)], fill=tint(STEEL, 0.55), color=STEEL, width=1.0)
        c.text((x, y - 0.4), STRUT + "20 g, 20 °C")
    c.text((2.4, y + 0.5), "$+$")
    c.arrow((4.7, y + 0.5), (6.1, y + 0.5), color="ink", width=1.3)
    for x in (7.3, 8.3):
        c.polygon([(x - 0.5, y), (x + 0.5, y), (x + 0.5, y + 1.0), (x - 0.5, y + 1.0)], fill=tint(STEEL, 0.55), color=STEEL, width=1.0)
    c.text((9.2, y + 0.75), STRUT + "40 g: extensive", pos="right", gap=0, color=WORK)
    c.text((9.2, y + 0.2), STRUT + "20 °C: intensive", pos="right", gap=0, color=HEAT)
    c.text((7.8, y - 0.4), STRUT + "together")
