"""T1, Chapter 2, Section 5. From the basis of 100 mol to the flow of the plant with one factor."""

from _t1 import MASS, page, words
from _t1_02 import card

from chb.figlib import FULL, figure

H = 2.9
GAS = {"N₂": (24.75, 28.014), "H₂": (74.25, 2.016), "Ar": (1.00, 39.95)}
KG = sum(n * m for n, m in GAS.values()) / 1000
FACTOR = 1000 / KG
assert (f"{KG:.3f}", f"{FACTOR:.1f}") == ("0.883", "1132.5")
BIG = [f"{float(f'{n * FACTOR:.3g}'):,.0f}" for n, _ in GAS.values()]
assert BIG == ["28,000", "84,100", "1,130"], BIG


@figure("t1-02-scale-up-and-down", size=(FULL, H), kind="drawing",
        alt="Left: the small sum with the basis 100 moles: nitrogen 24.75, hydrogen 74.25, argon 1.00 moles, mass 0.883 kilograms. An arrow with times 1132.5. Right: the plant in one hour: nitrogen 28,000, hydrogen 84,100, argon 1130 moles, mass 1000 kilograms. Below, a second arrow without a factor: share of argon 1 percent, molar mass 8.83 grams per mole, the same on both sides.")
def way(c):
    page(c, FULL, H)
    left = [f"{n:.2f} mol" for n, _ in GAS.values()] + [f"{KG:.3f} kg"]
    right = [f"{t.replace('1,130', '1130')} mol" for t in BIG] + ["1000 kg"]
    card(c, 0.3, 2.35, 4.9, 7.1, "basis: 100 mol")
    card(c, 8.5, 2.35, 13.15, 7.1, "the plant, each hour")
    for k, name in enumerate((*GAS, "all")):
        y = 5.95 - 0.92 * k
        words(c, 0.7, y, name, pos="right")
        words(c, 4.6, y, left[k], pos="left")
        words(c, 8.9, y, name, pos="right")
        words(c, 12.85, y, right[k], pos="left")
        c.arrow((5.1, y), (8.3, y), color=MASS, width=1.1)
        words(c, 6.7, y + 0.28, "× 1132.5", colour=MASS)
    card(c, 0.3, 0.2, 13.15, 1.95)
    words(c, 6.73, 1.5, "no factor: they do not say how much there is", colour="mutedtext")
    words(c, 6.73, 0.8, "argon 1.00 percent; one mole weighs 8.83 g")
