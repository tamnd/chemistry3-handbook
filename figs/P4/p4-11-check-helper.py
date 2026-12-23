"""P4, Chapter 11, fig:hel-check-helper. Six cards for a check question: what does a helper change."""

from _p4_11 import FULL, HIDDEN, UNDER, page, tint

from chb.figlib import figure

CARDS = (("the rate forward", "\\mathrm{A} \\rightarrow \\mathrm{B}"), ("the rate back", "\\mathrm{B} \\rightarrow \\mathrm{A}"),
         ("the half-life", "t_{1/2}"), ("the heat of the reaction", "\\Delta H"), ("the equilibrium constant", "K"),
         ("the constant of the old way", "k_0"))


@figure("p4-11-check-helper", size=(FULL, 1.75), kind="drawing",
        alt="Six cards: the rate forward, the rate back, the half-life, the heat of the reaction, the equilibrium constant, and the constant of the "
            "old way. Each card has an empty box to tick.")
def cards(c):
    page(c, FULL, 1.75)
    for i, (words, sign) in enumerate(CARDS):
        x, y = 0.1 + 4.48 * (i % 3), 2.45 - 2.1 * (i // 3)
        c.rounded_rect(x, y, x + 4.3, y + 1.8, 0.14, color="muted", width=0.8, fill=tint(HIDDEN, 0.94), layer=UNDER)
        c.label((x + 0.15, y + 1.25), sign, pos="right", gap=0)
        c.text((x + 0.15, y + 0.42), words, pos="right", gap=0)
        c.polygon([(x + 3.72, y + 1.05), (x + 4.1, y + 1.05), (x + 4.1, y + 1.43), (x + 3.72, y + 1.43)], width=0.9, fill="white")
