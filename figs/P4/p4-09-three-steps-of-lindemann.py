"""P4, Chapter 9, fig:alo-three-steps. The three steps with their constants."""

from _p4_09 import COOL, FORMED, FULL, HOT, INK, SMALL, blob, card, halves, page, partner, text, tint

from chb.figlib import figure

H = 2.6
ROWS = ((5.35, "k_1", "a hit gives", HOT), (3.3, "k_{-1}", "a hit takes back", COOL), (1.25, "k_2", "it opens", FORMED))


@figure("p4-09-three-steps-of-lindemann", size=(FULL, H), kind="mechanism",
        alt="Three rows. Row 1, a cool molecule and M give a hot molecule and M, with the constant k1. Row 2 is row 1 read backwards, with the constant k minus 1. Row 3, a hot molecule gives two "
            "pieces, with the constant k2.")
def steps(c):
    page(c, FULL, H)
    for i, (y, k, words, col) in enumerate(ROWS):
        card(c, 0.3, y - 0.9, 13.1, y + 0.9, color=col, fill=tint(col, 0.95))
        c.arrow((5.6, y), (7.5, y), color=INK, width=1.4)
        c.label((6.55, y + 0.38), k, pos="center", color=col)
        text(c, 6.55, y - 0.42, words, col, size=SMALL)
        blob(c, 1.75, y, 0.24, hot=i > 0)
        if i < 2:
            text(c, 3.0, y, "+", INK)
            partner(c, 4.1, y, 0.26)
            blob(c, 9.0, y, 0.24, hot=i == 0)
            text(c, 10.35, y, "+", INK)
            partner(c, 11.5, y, 0.26, go=(0.85, 0) if i else (0.4, 0), width=2.0 if i else 0.9)
        else:
            halves(c, 10.1, y, 0.27, 0.8, 0)
