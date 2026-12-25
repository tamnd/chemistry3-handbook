"""P6, Chapter 14, fig:top-what-changes. Six quantities of a reaction, with an empty box for each: does a catalyst change it?"""

from _p6_14 import FULL, GREY, page, rect, SMALL, words

from chb.figlib import figure


@figure("p6-14-check-what-changes", size=(FULL, 2.5), kind="drawing",
        alt="Six rows in two columns, each with an empty box: kT/h, the open states of the valley, the open states of the top, the "
        "height of the top, the equilibrium constant, and the rate constant of the way back.")
def f(c):
    page(c, FULL, 2.5)
    items = ("$kT/h$", "$q_\\mathrm{A}$ and $q_\\mathrm{B}$", "$q^\\ddagger$", "$\\Delta E_0^\\ddagger$",
             "$K$ of the balance", "$k_\\mathrm{r}$ of the way back")
    notes = ("the traffic", "states of the valley", "states at the top", "height of the top", "forward over back", "from right to left")
    for i, (s, n) in enumerate(zip(items, notes)):
        x, y = 0.6 + 6.5 * (i // 3), 4.6 - 1.45 * (i % 3)
        rect(c, x, y - 0.28, x + 0.56, y + 0.28, width=1.3)
        words(c, x + 0.85, y + 0.02, s, pos="right")
        words(c, x + 3.45, y + 0.02, n, pos="right", size=SMALL, color=GREY)
    words(c, 6.7, 5.75, "a catalyst comes: a new way with a new top. What changes?")
