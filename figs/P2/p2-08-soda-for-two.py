"""P2, Chapter 8, fig:pro-soda-for-two. The baking soda that two bottles with the same pH take, as areas."""

import math

from _p2_08 import ACID, BASE, weak_h

from chb.figlib import FULL, figure, tint

SODA = 84.0                                            # g/mol, NaHCO3
LITTLE, MUCH = weak_h(0.83) * SODA, 0.83 * SODA        # g for a litre
assert round(LITTLE, 2) == 0.32 and round(MUCH) == 70 and round(MUCH / LITTLE) == 219


@figure("p2-08-soda-for-two", size=(FULL, 2.0), kind="graph",
        alt="Two bottles with pH 2.42. Beside each is a square whose area is the mass of baking soda that its litre takes. For hydrochloric acid "
            "with 0.0038 moles in a litre it is a tiny square, 0.32 grams. For vinegar with 0.83 moles in a litre it is a large one, 70 grams.")
def soda_for_two(c):
    side = 6.0
    small = side * math.sqrt(LITTLE / MUCH)
    for x0, name, amount, s, colour, mass in ((0, "hydrochloric acid", "0.0038", small, ACID, "0.32"), (9.8, "vinegar", "0.83", side, BASE, "70")):
        c.path([(x0, 0), (x0 + 2.6, 0), (x0 + 2.6, 4.2), (x0 + 1.8, 5.2), (x0 + 1.8, 6.2), (x0 + 0.8, 6.2), (x0 + 0.8, 5.2), (x0, 4.2)], closed=True, width=1.0)
        c.path([(x0, 3.6), (x0, 0), (x0 + 2.6, 0), (x0 + 2.6, 3.6)], closed=True, color=None, fill=tint(colour, 0.75))
        c.label((x0 + 1.3, 1.9), r"\mathrm{pH}\ 2.42", pos="center", size="footnotesize")
        c.text((x0, 7.1), f"{name}, {amount} mol/L", pos="right", gap=0)
        c.polygon([(x0 + 3.6, 0), (x0 + 3.6 + s, 0), (x0 + 3.6 + s, s), (x0 + 3.6, s)], fill=tint(colour, 0.75), color=colour, width=0.9)
        if s > 1:
            c.text((x0 + 3.6 + s / 2, s / 2), f"{mass} g", pos="center")
        else:
            c.text((x0 + 3.6 + s, s / 2), f"{mass} g", pos="right", gap=5)
