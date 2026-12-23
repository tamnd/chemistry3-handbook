"""E1, Chapter 1, fig:soa-problem-two-towns. Two invented households with the hardness of their water and their soap of a year."""

from _e1 import METAL, page
from _e1_01 import CREAM, STRUT, tint

from chb.figlib import FILL, FULL, figure

LITRES = 50 * 6.0
WORK = 2.0 * 50                              # g of soap for the washing itself, in a year
TOWNS = (("household 1", 80), ("household 2", 320))


def soap(hardness):
    return WORK + 2 * hardness / 1000 / 100.09 * 306.47 * LITRES


@figure("e1-01-problem-two-towns", size=(FULL, 2.2), kind="graph",
        alt="Two houses. Household 1 has water with 80 milligrams of calcium carbonate in a litre and uses 247 grams of soap in a year. Household 2 has water "
            "with 320 milligrams in a litre and uses 688 grams. A bar beside each house shows each amount in scale.")
def two_towns(c):
    page(c, FULL, 2.2)
    assert [round(soap(h)) for _, h in TOWNS] == [247, 688]
    for k, (name, h) in enumerate(TOWNS):
        x = 0.4 + 6.7 * k
        c.path([(x, 1.3), (x + 2.2, 1.3), (x + 2.2, 3.1), (x, 3.1)], closed=True, color="ink", width=1.1, fill="white", layer=FILL)
        c.path([(x - 0.2, 3.1), (x + 1.1, 4.2), (x + 2.4, 3.1)], closed=True, color="ink", width=1.1, fill=tint("#B45309", 0.7), layer=FILL)
        c.rounded_rect(x + 0.35, 1.3, x + 0.9, 2.4, 0.02, color="ink", width=0.8)
        c.rounded_rect(x + 1.3, 1.9, x + 1.85, 2.45, 0.02, color="ink", width=0.8)
        c.text((x + 1.1, 0.85), STRUT + name)
        for j, (v, most, fill, colour, unit, head) in enumerate(((h, 320, tint(METAL, 0.7), METAL, "mg/L", "hardness"), (soap(h), 688, CREAM, "#A08A50", "g", "soap, a year"))):
            u = x + 3.2 + 1.7 * j
            c.path([(u, 1.3), (u + 0.8, 1.3), (u + 0.8, 1.3 + 3.1 * v / most), (u, 1.3 + 3.1 * v / most)], closed=True, color=colour, width=0.9, fill=fill, layer=FILL)
            c.text((u + 0.4, 1.55 + 3.1 * v / most), STRUT + f"{v:.0f} {unit}")
            c.text((u + 0.4, 0.85), STRUT + head)
        c.segment((x + 2.9, 1.3), (x + 6.0, 1.3), color="ink", width=1.0)
