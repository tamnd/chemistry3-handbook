"""P4, Chapter 9, fig:alo-wait-or-lose. A hot molecule with two clocks, in a dense gas and in a thin gas."""

from _p4_09 import COOL, FORMED, FULL, INK, SMALL, blob, card, clock, page, partner, text

from chb.figlib import figure

H = 2.75
NEAR = ((-1.75, 0.55), (-1.2, -0.85), (-0.45, 0.95), (0.55, -0.95), (0.75, 0.9), (1.45, -0.5), (1.75, 0.5), (-0.35, -1.0), (-1.05, 0.25))


@figure("p4-09-wait-or-lose", size=(FULL, H), kind="particles",
        alt="Two cards, each with a hot molecule and two clocks, one for the next hit and one for the opening. In a dense gas many partners are near, and the clock of the next hit has run out while the other has "
            "hardly begun. In a thin gas one partner is far away, and the clock of the opening has run out first.")
def wait(c):
    page(c, FULL, H)
    for x, name, hit, opening, end, col in ((3.45, "a dense gas", 1.0, 0.06, "The hit comes first. It is cool again.", COOL), (9.95, "a thin gas", 0.12, 1.0, "The opening comes first.", FORMED)):
        card(c, x - 3.1, 0.3, x + 3.1, 6.75)
        text(c, x, 6.35, name, INK)
        blob(c, x, 4.55, 0.22, hot=True)
        for u, v in NEAR if hit == 1.0 else ((1.95, 1.0),):
            partner(c, x + 1.25 * u, 4.55 + 1.15 * v, 0.19, "" if hit == 1.0 else "M")
        for dx, words, part, k in ((-1.5, "next hit", hit, COOL), (1.5, "opening", opening, FORMED)):
            clock(c, x + dx, 2.1, 0.55, part, k)
            text(c, x + dx, 1.22, words, k, size=SMALL)
        text(c, x, 0.68, end, col, size=SMALL)
