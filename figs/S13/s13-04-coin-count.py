"""S13, Chapter 4, fig:iso-coin-count. From a coin of 5 g to the count of its atoms."""

from _s13 import page
from _s13_04 import HEAVY, U, WALL
from _s13_tags import box, link

from chb.figlib import FULL, figure, tint

ONE = float(WALL["Cu"]) * U * 1e3
N = 5 / ONE
assert f"{ONE:.3e}" == "1.055e-22" and f"{N:.1e}" == "4.7e+22"


@figure("s13-04-coin-count", size=(FULL, 1.9), kind="drawing",
        alt="A copper coin of 5 grams. An arrow with the words divide by the mass of one atom, 1.055 times ten to the minus 22 grams, "
            "leads to the count: 4.7 times ten to the 22 atoms.")
def coin(c):
    page(c, FULL, 1.9)
    c.circle((1.7, 2.6), 1.15, color=HEAVY, width=1.6, fill=tint(HEAVY, 0.55))
    c.circle((1.7, 2.6), 0.95, color=HEAVY, width=0.6)
    c.text((1.7, 2.6), "5 g", pos="center", size="large")
    c.text((1.7, 0.95), "pure copper", pos="center", color="mutedtext")
    a = (2.95, 2.6, 0.1, 0.1)
    b = box(c, 6.7, 2.6, 4.2, 1.5, ["divided by one atom:", r"$1.055 \times 10^{-22}$ g"])
    d = box(c, 11.5, 2.6, 3.2, 1.5, ["the count:", r"$4.7 \times 10^{22}$ atoms"], colour=HEAVY, strong=True)
    link(c, a, b)
    link(c, b, d)
    c.text((6.7, 1.35), "63.546 u, written in grams", pos="center", color="mutedtext", size="footnotesize")
