"""S13, Chapter 3, fig:zed-problem-broken-cards. Four cards of neutral atoms with five holes."""

from _s13 import page
from _s13_03 import card

from chb.figlib import FULL, figure


@figure("s13-03-problem-broken-cards", size=(FULL, 1.8), kind="map",
        alt=("Four cards. Card 1: Z 8, N 8, A lost and marked (a), electrons 8. Card 2: Z lost (b), N 18, A 35, electrons lost (c). "
             "Card 3: Z 8, N lost (d), A 18, electrons 8. Card 4: Z 18, N 22, A lost (e), electrons 18."))
def broken(c):
    page(c, FULL, 1.8)
    cards = (("8", "8", "(a)", "8"), ("(b)", "18", "35", "(c)"), ("8", "(d)", "18", "8"), ("18", "22", "(e)", "18"))
    for k, row in enumerate(cards):
        card(c, 0.25 + 3.28 * k, 0.2, 3.1, 4.15, f"Card {k + 1}", tuple(zip(("Z", "N", "A", "electrons"), row, strict=True)), split=0.55)
