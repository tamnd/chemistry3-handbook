"""O1, Chapter 13, fig:oxy-check-plan. Three ethers for the check question."""

from _o1_13 import page, shape, words

from chb.figlib import FULL, figure

H = 1.2
THREE = ("methoxycyclohexane", "1-ethoxybutane", "2-ethoxy-2-methylbutane")


@figure("o1-13-check-plan-an-ether", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three ethers. 1: methoxycyclohexane. 2: 1-ethoxybutane. 3: 2-ethoxy-2-methylbutane.")
def check_plan(c):
    page(c, FULL, H)
    for k, name in enumerate(THREE):
        x = 2.3 + 4.45 * k
        shape(c, name, x, 1.45)
        words(c, x - 2.0, 2.7, f"{k + 1}", "accent")
