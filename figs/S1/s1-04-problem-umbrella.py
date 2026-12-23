"""S1, Chapter 4, fig:wet-problem-umbrella. Umbrellas of plastic, paper, wool and stone."""

from _s1 import card, page, thing

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-04-problem-umbrella", size=(FULL, 1.75), kind="drawing",
        alt="Four cards with umbrellas: a white one of paper with lines, a grey one of stone, a red one of plastic, and a pink one of wool.")
def problem_umbrella(c):
    page(c, FULL, 1.75)
    for k, m in enumerate(("paper", "stone", "plastic", "wool")):
        x = 0.1 + 3.36 * k
        thing(card(c, x, 0.05, x + 3.2, 4.4, m, fill="#FFF6E3"), "umbrella", m)
