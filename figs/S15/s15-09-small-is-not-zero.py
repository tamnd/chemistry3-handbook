"""S15, Chapter 9, fig:mlr-small-is-not-zero. One glass of water at the action level for lead."""

from _s15 import MARK, page
from _s15_09 import N_A, WALL, tumbler, words

from chb.figlib import FULL, figure

GRAMS = 0.015e-3 * 0.2
ATOMS = GRAMS / WALL["Pb"] * N_A
assert f"{GRAMS:.6f}" == "0.000003"
assert f"{ATOMS:.1e}" == "8.7e+15"


@figure("s15-09-small-is-not-zero", size=(FULL, 1.7), kind="drawing",
        alt="A glass with 0.2 L of water. Beside it two numbers: 0.000003 g of lead, and 8,700,000,000,000,000 atoms of lead.")
def f(c):
    page(c, FULL, 1.7)
    tumbler(c, 1.8, 0.9, 2.1, 2.9, 0.75)
    words(c, 1.8, 0.45, "0.2 L of water")
    for y, name, value in ((3.1, "The mass of the lead:", "0.000003 g"), (1.5, "The number of lead atoms:", "8,700,000,000,000,000")):
        words(c, 4.2, y + 0.3, name, pos="right", gap=0)
        words(c, 4.2, y - 0.3, value, pos="right", gap=0, color=MARK, size="large")
