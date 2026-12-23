"""S13, Chapter 10, fig:tre-acid-base-first-look. What is in the water: an ion with one H more, or an ion with one H less."""

from _s13 import page
from _s13_10 import JUICE, cup, heap

from chb.figlib import FULL, figure

H2O = [("H", -1.02, -0.75), ("H", 1.02, -0.75), ("O", 0, 0)]
MORE = [("H", -1.1, -0.65), ("H", 1.1, -0.65), ("H", 0, 1.3), ("O", 0, 0)]
LESS = [("H", 0, 1.3), ("O", 0, 0)]
SPOTS = ((0.9, 0.75), (2.35, 0.7), (3.4, 1.05), (0.75, 1.75), (2.0, 1.85), (3.2, 2.1))


@figure("s13-10-acid-base-first-look", size=(FULL, 2.1), kind="particles",
        alt="Three cups, each with a few molecules of water. In the red cup, an acid, there is also an ion of water with one H more and a plus "
            "charge. In the middle cup there is only water. In the green cup, a base, there is an ion with one O, one H and a minus charge.")
def cups(c):
    page(c, FULL, 2.1)
    for x, ph, ion, low in ((0.75, 3, MORE, r"acid: more $\mathrm{H_3O^+}$"), (5.15, 7, None, "water"), (9.55, 10, LESS, r"base: more $\mathrm{OH^-}$")):
        cup(c, x, 1.0, 3.2, 3.6, JUICE[ph], full=0.78, strong=0.72, low=low)
        for i, (dx, dy) in enumerate(SPOTS):
            here = ion if ion and i in (1, 3) else H2O
            heap(c, x + dx * 0.8 - 0.07, 1.0 + dy, here, r=0.23)
            if here is not H2O:
                c.label((x + dx * 0.8 + 0.28, 1.0 + dy + 0.3), "+" if ion is MORE else "-", pos="center")
