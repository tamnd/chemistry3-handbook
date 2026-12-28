"""Q2, Chapter 6, fig:ens-check-name. Check question: five numbers of one output, and which step is which."""

from _q2_06 import FULL, GREY, SMALL, figure, page, table, words
from _q2_06_gases import climb

H = 2.1
W = climb("methane")
LAST = -298.15 * W["S"] / 1000
FIVE = [("A", W["push"]), ("B", LAST), ("C", W["zero"]), ("D", W["zero"] + W["warm"] + LAST), ("E", W["heat"])]
assert [f"{v:.1f}" for _, v in FIVE] == ["2.5", "-55.6", "113.4", "67.9", "7.5"], FIVE


@figure("q2-06-check-name-the-step", size=(FULL, H), kind="drawing",
        alt="A table with five numbers in kilojoules per mole and an empty column for the name of the step. A 2.5, B minus 55.6, C 113.4, D 67.9, E 7.5.")
def f(c):
    page(c, H)
    table(c, 1.2, 5.1, (2.0, 4.2, 4.8), ("number", "kJ/mol", "which step?"), [(a, f"{v:,.1f}".replace("-", "$-$"), r"$\ldots\ldots\ldots$") for a, v in FIVE], height=0.62)
    words(c, 6.73, 0.45, "methane at 298.15 K and 1 bar, counted from the bottom of the valley", size=SMALL, color=GREY)
