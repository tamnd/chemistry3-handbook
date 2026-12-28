"""Q2, Chapter 6, fig:ens-check-name. Check question: five numbers of one output, and which step is which."""

from _q2_06 import FULL, GREY, SMALL, figure, page, table, words
from _q2_06_runs import climb, gas

H = 2.1
W = climb(gas("ammonia"))
FIVE = [("A", W["push"]), ("B", -298.15 * W["S"] / 1000), ("C", W["zero"]), ("D", W["E"]), ("E", W["heat"])]


@figure("q2-06-check-name-the-step", size=(FULL, H), kind="drawing",
        alt="ALT")
def f(c):
    page(c, H)
    table(c, 1.2, 5.1, (2.0, 4.2, 4.8), ("number", "kJ/mol", "which step?"), [(a, f"{v:,.1f}".replace("-", "$-$"), r"$\ldots\ldots\ldots$") for a, v in FIVE], height=0.62)
    words(c, 6.73, 0.45, "ammonia at 298.15 K and 1 bar, B3LYP-D4 and def2-SVP", size=SMALL, color=GREY)
