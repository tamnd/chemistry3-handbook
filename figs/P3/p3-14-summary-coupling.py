"""P3, Chapter 14, fig:cou-summary-coupling. The chapter on one page: one question and two ways on."""

from _p3_14 import (
    CARBON,
    FULL,
    GIBBS,
    GREY,
    METAL,
    PAY,
    UP,
    figure,
    page,
    step,
    tint,
    words,
)

H = 3.6


def box(c, x0, y0, x1, y1, colour):
    c.rounded_rect(x0, y0, x1, y1, 0.15, color=colour, fill=tint(colour, 0.93), width=1.0)


@figure("p3-14-summary-coupling", size=(FULL, H), kind="drawing",
        alt="At the top the question: do the two reactions share a substance, and can it get across? No, to the left: two reactions, two balances, and nothing adds. Yes, to the right: add the Gibbs energies, multiply the constants, and the sign of the sum decides. "
            "Two examples follow from yes. On the map the line of carbon falls through the rising line of a metal, and oxygen is shared. In the cell an arrow up by 12 and an arrow down by 31 make minus 19, and a phosphate group is shared.")
def summary(c):
    page(c, FULL, H)
    box(c, 2.9, 7.75, 10.5, 8.85, GREY)
    words(c, (6.7, 8.3), ["Do the two reactions share a substance,", "and can it get from one to the other?"])
    c.arrow((3.9, 7.75), (2.0, 6.9), width=1.3)
    c.arrow((8.0, 7.75), (8.9, 6.9), width=1.3)
    words(c, (2.6, 7.45), "no", pos="left")
    words(c, (8.75, 7.4), "yes", pos="right", colour=GIBBS)
    box(c, 0.1, 5.1, 3.9, 6.85, GREY)
    words(c, (2.0, 5.98), ["two reactions,", "two balances,", "and nothing adds"], colour=GREY)
    box(c, 4.7, 5.1, 13.3, 6.85, GIBBS)
    words(c, (9.0, 6.4), "$\\Delta G_3 = \\Delta G_1 + \\Delta G_2$ and $K_3 = K_1K_2$", colour=GIBBS)
    words(c, (9.0, 5.6), "below zero, the pair can go by itself")
    c.arrow((6.6, 5.1), (6.6, 4.45), color=GIBBS, width=1.3)
    c.arrow((11.4, 5.1), (11.4, 4.45), color=GIBBS, width=1.3)
    # the map
    box(c, 4.7, 0.1, 8.8, 4.4, GREY)
    words(c, (6.75, 4.05), "ore and carbon: oxygen")
    c.arrow((5.1, 0.6), (5.1, 3.6), width=0.8)
    c.arrow((5.1, 0.6), (8.5, 0.6), width=0.8)
    words(c, (8.45, 0.35), "$T$", size="footnotesize")
    c.segment((5.3, 1.0), (8.2, 3.0), color=METAL, width=2.0)
    c.segment((5.3, 3.0), (8.2, 1.1), color=CARBON, width=2.0)
    words(c, (8.15, 3.3), "metal", colour=METAL, size="footnotesize")
    words(c, (5.95, 3.15), "carbon", colour=CARBON, size="footnotesize")
    c.arrow((6.85, 1.98), (8.4, 1.98), color=GIBBS, width=1.3)
    words(c, (7.25, 0.85), "metal forms", colour=GIBBS, size="footnotesize")
    c.points([(6.72, 1.98)], r=3, color=GIBBS)
    # the cell
    box(c, 9.2, 0.1, 13.3, 4.4, GREY)
    words(c, (11.25, 4.05), "sugar and ATP: phosphate")
    y0, unit = 2.55, 0.065
    c.segment((9.6, y0), (12.9, y0), width=0.9)
    step(c, 10.1, y0, y0 + 12 * unit, UP)
    step(c, 11.0, y0, y0 - 31 * unit, PAY)
    step(c, 11.95, y0, y0 - 19 * unit, GIBBS)
    words(c, (10.25, y0 + 0.45), "$+12$", pos="right", colour=UP, size="footnotesize")
    words(c, (10.85, y0 - 1.5), "$-31$", pos="left", colour=PAY, size="footnotesize")
    words(c, (12.1, y0 - 0.8), "$-19$", pos="right", colour=GIBBS, size="footnotesize")
    # what the laws leave open
    box(c, 0.1, 0.1, 3.9, 4.4, GREY)
    words(c, (2.0, 4.05), "what stays open")
    words(c, (2.0, 2.4), ["How fast?", "", "The sum says", "which way and", "how far, and", "not when."])
