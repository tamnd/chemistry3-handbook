"""P4, Chapter 15, fig:clo-error-proved. Three lists lead to one law."""

from _p4_15 import FULL, HIDDEN, HOI, IOD, NEW, OLD, PER, card, page, tint

from chb.figlib import figure


@figure("p4-15-error-proved",
        size=(FULL, 2.2),
        aspect="auto",
        kind="drawing",
        alt="Three cards on the left: the fork with HOI, the fork with an unknown X, the fork with one more stop Y. From each an "
        "arrow leads to one card on the right, the law with the sum below the line. A dashed arrow with a question mark goes "
        "back from the law to the three lists.")
def error_proved(c):
    page(c, FULL, 2.2)
    i, p = "[" + IOD + "]", "[" + PER + "]"
    for k, words in enumerate(("a fork with $" + HOI + "$", "a fork with some X", "one more stop, Y")):
        y = 3.75 - 1.6 * k
        card(c, 0.15, y, 4.6, y + 1.2, HIDDEN, tint(HIDDEN, 0.93))
        c.text((2.38, y + 0.6), words, pos="center", color=HIDDEN)
        c.path([(4.75, y + 0.75), (8.2, 3.05 + 0.35 * (1 - k))], color=NEW, width=1.3, arrow="->")
    card(c, 8.35, 1.85, 13.3, 3.85, NEW, tint(NEW, 0.93))
    c.label((10.83, 2.85), "r = \\frac{k_2 k_3" + i + "^2" + p + "}{k_3" + i + " + k_4" + p + "}", pos="center")
    c.text((10.83, 4.3), "one law", pos="center", color=NEW)
    c.path([(8.9, 1.75), (7.6, 0.7), (5.0, 0.62)], color=OLD, width=1.3, dash="dashed", arrow="->", smooth=True)
    c.text((8.6, 0.65), "Back: which of the three?", pos="right", gap=0, color=OLD)
