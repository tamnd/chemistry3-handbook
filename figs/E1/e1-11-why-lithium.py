"""E1, Chapter 11, fig:led-why-lithium. Grams of metal for one mole of electrons, from the atomic masses."""

from _e1 import METAL, page
from _e1_11 import box, words

from chb.figlib import FULL, figure, tint

ROWS = (("lithium", 6.94, 1), ("sodium", 22.990, 1), ("zinc", 65.38, 2), ("lead", 207.2, 2))
assert [f"{m / z:.3g}" for _, m, z in ROWS] == ["6.94", "23", "32.7", "104"]


@figure("e1-11-why-lithium", size=(FULL, 1.6), kind="graph",
        alt="Four bars for the grams of metal that bring one mole of electrons: lithium 6.9, sodium 23, zinc 33 and lead 104. The bar of lithium is by far the "
            "shortest.")
def why_lithium(c):
    page(c, FULL, 1.6)
    for k, (name, m, z) in enumerate(ROWS):
        y, g = 3.3 - 0.95 * k, m / z
        words(c, 1.75, y + 0.3, name, pos="left")
        box(c, 1.95, y, 1.95 + g * 0.095, y + 0.6, fill=METAL if k == 0 else tint("#6B7280", 0.45), color="ink", width=0.7)
        words(c, 2.05 + g * 0.095, y + 0.3, f"{g:.1f} g" if g < 10 else f"{g:.0f} g", pos="right")
