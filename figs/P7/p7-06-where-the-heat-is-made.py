"""P7, Chapter 6, fig:ent-where-the-heat-is-made. A working cell, and the volts that stay in it."""

from _p7 import COPPER, STRUT, ZINC, liquid, page, plate, vessel
from _p7_06 import bar

from chb.figlib import FULL, figure, tint


@figure("p7-06-where-the-heat-is-made", size=(FULL, 3.0), kind="drawing",
        alt="Left: a cell with two plates in water. Arrows point to the two borders and to the water between them. Right: a column of volts, from below: the wire takes the working voltage, then "
            "comes the loss at the borders and in the water, up to the voltage at rest, and on top the part of the entropy, up to the thermoneutral voltage.")
def places(c):
    page(c, FULL, 3.0)
    liquid(c, 0.5, 1.2, 5.3, 4.4, 0.9)
    plate(c, 0.95, 1.45, 1.35, 5.4, ZINC)
    plate(c, 4.45, 1.45, 4.85, 5.4, COPPER)
    vessel(c, 0.5, 1.2, 5.3, 5.0)
    for x in (1.42, 4.38):
        c.segment((x, 1.5), (x, 4.35), width=2.4, color="accent")
    c.arrow((1.9, 2.9), (3.9, 2.9), width=1.0, both=True)
    c.text((2.9, 3.25), STRUT + "ions walk")
    c.text((2.9, 0.6), STRUT + "thick lines: the two borders", color="accent")
    x0, x1 = 6.6, 8.0
    steps = ((0.7, 3.5, "ink", 0.92, "the wire takes this as work"), (3.5, 4.5, "accent", 0.35, "borders: price of haste"), (4.5, 5.2, "accent", 0.7, "water: price of haste"), (5.2, 6.1, "ink", 0.55, "entropy of the reaction"))
    for y0, y1, ink, k, words in steps:
        bar(c, x0, y0, x1, y1, ink, tint(ink, k))
        c.text((x1 + 0.2, (y0 + y1) / 2), STRUT + words, pos="right", gap=0)
    for y, sign in ((0.7, "0"), (3.5, "$U$"), (5.2, "$E$"), (6.1, r"$E_\mathrm{tn}$")):
        c.segment((x0 - 0.12, y), (x0, y), width=0.9)
        c.text((x0 - 0.12, y), sign, pos="left", gap=3)
    c.text(((x0 + x1) / 2, 6.6), STRUT + "volts")
