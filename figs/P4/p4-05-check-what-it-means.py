"""P4, Chapter 5, fig:war-check-means. Three sentences about a measured slope of 50 kJ/mol."""

from _p4_05 import FULL, card, lines, page, text

from chb.figlib import figure

H = 1.35
CARDS = (("Each molecule that", "reacts has exactly", "50 kJ/mol."), ("It is the mean of those", "that react, minus the", "mean of all."), ("On a warm day the", "same reaction has a", "smaller one."))


@figure("p4-05-check-what-it-means", size=(FULL, H), kind="drawing",
        alt="Three cards. Card 1: each molecule that reacts has exactly 50 kilojoules per mole. Card 2: it is the mean of those that react, minus the mean of all. "
            "Card 3: on a warm day the same reaction has a smaller one.")
def cards(c):
    page(c, FULL, H)
    for k, words in enumerate(CARDS):
        x = 0.13 + 4.48 * k
        card(c, x, 0.1, x + 4.24, 3.3, fill="white")
        text(c, x + 0.35, 2.9, str(k + 1), "muted")
        lines(c, x + 0.35, 2.2, *words, step=0.55)
