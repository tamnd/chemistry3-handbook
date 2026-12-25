"""P7, Chapter 8, fig:wal-who-pays-for-the-leak. Two leaks and the pump with three sodium out and two potassium in."""

from _p7 import CATION, STRUT, page, tint
from _p7_08 import GOOD, MARK, places, potassium, sodium, wall, water

from chb.figlib import FULL, figure

OUT, IN = 3, 2


@figure("p7-08-who-pays-for-the-leak", size=(FULL, 3.0), kind="drawing",
        alt="A wall between the inside of a cell, with much potassium, and the outside, with much sodium. Through one door potassium leaks out, through another "
            "sodium leaks in. Below, a round machine in the wall sends three sodium ions out and two potassium ions in, and uses one ATP.")
def pays(c):
    page(c, FULL, 3.0)
    low, high, a, b = 1.15, 6.75, 6.55, 6.95
    water(c, 0.4, low, a, high)
    water(c, b, low, 13.05, high)
    y1, y2, y3 = 5.95, 4.75, 2.55
    wall(c, a, low, b, high, doors=(y1, y2), gap=0.44, block=0.26)
    c.circle(((a + b) / 2, y3), 1.05, color=GOOD, width=1.4, fill=tint(GOOD, 0.8))
    c.text(((a + b) / 2, y3), STRUT + "pump")
    keep = [(x, y) for x in (4.6, 5.2, 5.8, 7.7, 8.3, 8.9) for y in (y1, y2, 3.0, 2.0)]
    for k, p in enumerate(places(13, 0.8, low + 0.35, 4.0, high - 0.3, 0.75, 3, keep)):
        (potassium if k < 11 else sodium)(c, *p)
    for k, p in enumerate(places(13, 9.7, low + 0.35, 12.75, high - 0.3, 0.75, 7, keep)):
        (sodium if k < 12 else potassium)(c, *p)
    potassium(c, 5.55, y1)
    c.arrow((5.8, y1), (8.1, y1), color=CATION, width=1.4, layer=MARK)
    c.text((8.2, y1), STRUT + "leak", pos="right", gap=0)
    sodium(c, 7.95, y2)
    c.arrow((7.7, y2), (5.4, y2), color=CATION, width=1.4, layer=MARK)
    c.text((5.3, y2), STRUT + "leak", pos="left", gap=0)
    for k in range(OUT):
        sodium(c, 8.65 + 0.38 * k, 3.0)
    c.arrow((5.2, 3.0), (8.4, 3.0), color=CATION, width=1.4)
    for k in range(IN):
        potassium(c, 4.85 - 0.38 * k, 2.1)
    c.arrow((8.3, 2.1), (5.1, 2.1), color=CATION, width=1.4)
    c.text((1.9, high), STRUT + "inside", pos="above", gap=0)
    c.text((11.3, high), STRUT + "outside", pos="above", gap=0)
    potassium(c, 0.8, 0.55, 0.15)
    c.text((1.05, 0.55), STRUT + "potassium", pos="right", gap=0)
    sodium(c, 3.6, 0.55, 0.15)
    c.text((3.85, 0.55), STRUT + "sodium", pos="right", gap=0)
    c.text((6.0, 0.55), STRUT + "one turn of the pump: one ATP is used", pos="right", gap=0, color="mutedtext")
