"""S15, Chapter 10, fig:lit-soda-in-litres. 5.0 g of soda and its gas."""

from _s15 import MARK, page, spoon
from _s15_10 import F, MASS, VM, words

from chb.figlib import FULL, figure, tint

assert f"{2.62 / MASS['CO2'] * VM:.3g}" == "1.48"


@figure("s15-10-soda-in-litres", size=(0.95 * FULL, 2.1), kind="drawing",
        alt="Left a spoon with 5.0 g of baking soda. An arrow. Right the shape of a large bottle with a dashed border and no wall: 1.48 L of carbon dioxide at 25 degrees and 1 bar.")
def draw(c):
    page(c, 0.95 * FULL, 2.1)
    spoon(c, 2.4, 3.0, w=2.6)
    words(c, 2.6, 1.9, ["5.0 g", "of baking soda"])
    c.arrow((5.2, 3.0), (7.4, 3.0), width=1.2)
    c.path([(8.6, 0.6), (10.5, 0.6), (10.5, 3.5), (9.9, 4.1), (9.9, 4.8), (9.2, 4.8), (9.2, 4.1), (8.6, 3.5)], closed=True, width=1.1, dash="dashed", color="muted", fill=tint(MARK, 0.9))
    words(c, 9.55, 2.7, ["1.48 L", "of gas", F["CO2"]])
