"""Q2, Chapter 10, fig:irn-check-mind. Five findings after the labels are back."""

from _q2_10 import FULL, HYBRID, card, page, words

from chb.figlib import figure

FOUND = (("A", "In a warm room the stuff of bottle A is a gas."),
         ("B", "Hartree-Fock with its own factor puts the four numbers in the same order."),
         ("C", "Both bottles have a band near 1460 cm$^{-1}$."),
         ("D", "A new film from bottle B has a tall band near 1720 cm$^{-1}$."),
         ("E", "With a width of 80 cm$^{-1}$ all four numbers go up."))


@figure("q2-10-check-what-would-change", size=(FULL, 2.3), kind="drawing",
        alt="Five cards. A: in a warm room the stuff of bottle A is a gas. B: Hartree-Fock with its own factor gives the same order. C: both bottles have a "
            "band near 1460. D: a new film from bottle B has a tall band near 1720. E: with a width of 80 all four numbers go up.")
def fig(c):
    page(c, FULL, 2.3)
    for i, (k, s) in enumerate(FOUND):
        y = 4.75 - 1.05 * i
        card(c, 0.2, y, 1.0, y + 0.75, k, color=HYBRID)
        words(c, 1.35, y + 0.37, s, pos="right")
