"""S15, Chapter 12, fig:sig-find-the-impossible. Four answers from a test."""

from _s15 import STRUT, page
from _s15_12 import N_A, card

from chb.figlib import FULL, figure

assert f"{0.05 / 18.02 * N_A:.1e}" == "1.7e+21" and f"{10.0 / 58.44:.3f}" == "0.171" and f"{1000 / 18.02:.1f}" == "55.5"
CARDS = (("a drop of water:", r"1.7 \times 10^{-21}", "molecules"), ("10.0 g of table salt:", "0.171", "mol"), ("percent yield:", "140", "percent"), ("1 L of water:", "55.5", "mol"))


@figure("s15-12-find-the-impossible", size=(FULL, 1.35), kind="drawing",
        alt=("Four cards. A drop of water has 1.7 times ten to the minus 21 molecules. 10.0 g of table salt are 0.171 mol. Percent yield: "
             "140 percent. 1 L of water is 55.5 mol."))
def draw(c):
    page(c, FULL, 1.35)
    for k, (top, number, words) in enumerate(CARDS):
        x = 1.8 + 3.29 * k
        card(c, x - 1.6, 0.2, x + 1.6, 3.2)
        c.text((x, 2.65), STRUT + top)
        c.label((x, 1.7), number, pos="center", size="large")
        c.text((x, 0.8), STRUT + words)
