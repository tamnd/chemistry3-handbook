"""P3, Chapter 2, fig:acc-one-spoon. Five amounts of energy on a logarithmic scale (nistsucrose2026, energizer2018)."""

from math import log10

from _p3 import HEAT, MATTER, STRUT, WORK, page, tint
from _p3_02 import WATER_C

from chb.figlib import FULL, figure

W, H = FULL, 2.6
ROWS = (("a book of 1 kg, lifted by 1 m", 1 * 9.81 * 1, "9.8 J", WORK), ("5 g of water, 40 °C colder", 5 * WATER_C * 40, "840 J", HEAT),
        ("60 kg, one floor up", 60 * 9.81 * 3, "1.8 kJ", WORK), ("an AA cell", 10800, "11 kJ", WORK), ("4 g of sugar with oxygen", 66000, "66 kJ", MATTER))
assert [round(r[1], 1) for r in ROWS[:3]] == [9.8, 836.0, 1765.8]


@figure("p3-02-energy-of-one-spoon", size=(W, H), kind="graph",
        alt="Five bars on a logarithmic scale from 1 joule to 100 kilojoules. A book of 1 kilogram lifted by 1 metre: 9.8 joules. Five grams of water that cool by 40 degrees: 840 joules. A person of 60 kilograms one floor up: "
            "1.8 kilojoules. An AA cell: 11 kilojoules. Four grams of sugar with oxygen: 66 kilojoules.")
def spoon(c):
    page(c, W, H)
    x0, step = 5.2, 1.36
    for k, t in enumerate(("1 J", "10 J", "100 J", "1 kJ", "10 kJ", "100 kJ")):
        c.segment((x0 + k * step, 0.95), (x0 + k * step, 6.1), color="light", width=0.6, layer=0)
        c.text((x0 + k * step, 0.6), STRUT + t)
    c.segment((x0, 0.95), (x0 + 5 * step + 0.3, 0.95), color="ink", width=1.0)
    for k, (words, joules, value, colour) in enumerate(ROWS):
        y, b = 5.55 - k, x0 + step * log10(joules)
        c.polygon([(x0, y - 0.27), (b, y - 0.27), (b, y + 0.27), (x0, y + 0.27)], fill=tint(colour, 0.5), color=colour, width=0.9)
        c.text((x0 - 0.15, y), STRUT + words, pos="left", gap=0)
        c.text((b + 0.12, y), STRUT + value, pos="right", gap=0, color=colour)
