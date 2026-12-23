"""P4, Chapter 9, fig:alo-opening-dialogue. Two friends, a nucleus and a molecule, each with a clock in the cold and in the warm."""

from _p4_09 import COOL, FULL, HOT, INK, SMALL, blob, card, clock, page, pl, text, tint

from chb.figlib import figure

H = 2.3
X = (6.35, 9.0)


@figure("p4-09-opening-dialogue", size=(FULL, H), kind="story",
        alt="Two friends with four clocks between them. For a nucleus the clock shows the same wait in the cold and in the warm. For a molecule the wait is long in the cold and short in the warm.")
def dialogue(c):
    page(c, FULL, H)
    pl.person(c, (0.95, 0.35), 2.5, arm=-20.0, color=INK)
    pl.person(c, (12.5, 0.35), 2.5, arm=-60.0, color=INK)
    for x, words, k in ((X[0], "in the cold", COOL), (X[1], "in the warm", HOT)):
        card(c, x - 1.15, 0.3, x + 1.15, 5.5, color=k, fill=tint(k, 0.93))
        text(c, x, 5.12, words, k)
    text(c, 4.95, 3.95, "a nucleus", INK, "left", gap=0)
    text(c, 4.95, 1.55, "a molecule", INK, "left", gap=0)
    for x, part, last, k in ((X[0], 0.75, 0.75, COOL), (X[1], 0.75, 0.12, HOT)):
        clock(c, x, 3.95, 0.62, part, INK)
        clock(c, x, 1.55, 0.62, last, k)
        text(c, x, 2.95, "its wait", INK, size=SMALL)
        text(c, x, 0.62, "its wait", k, size=SMALL)
    c.circle((2.55, 3.95), 0.2, n=50, color=INK, fill=tint(INK, 0.4))
    blob(c, 2.55, 1.55, 0.2)
