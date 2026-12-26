"""Q1, Chapter 14, fig:mis-summary-missing. From one determinant to the exact energy: the rest, its two kinds, and the volumes that repair it."""

from _q1_14 import BETTER, FULL, INK, KINETIC, ONE, TOTAL, WALL, electron, nucleus, page, text, tint

from chb.figlib import figure

H = 3.6
K = 3.75 / H                                                     # the drawing is made for 3.75 inches and set a little smaller


def card(c, x0, y0, x1, y1, color, title, k=0.93):
    c.rounded_rect(x0, y0, x1, y1, 0.14, color=color, fill=tint(color, k), width=1.0)
    text(c, 0.5 * (x0 + x1), y1 - 0.4, title, INK, size="small")


@figure("q1-14-summary-missing", size=(FULL, H), kind="drawing",
        alt="Left two levels, one determinant above and the exact energy below, with the rest between them, 1 to 2 electronvolts for each pair. In the middle two cards: electrons dodge, and electrons must decide. Right the volumes: Q3 and Q4 for the first, Q3 for the second, and Q2 where the rest falls out.")
def summary(c):
    page(c, K * FULL, K * H)
    # the two levels
    x, top, low = 1.95, 7.75, 2.35
    c.segment((x - 1.3, top), (x + 1.3, top), color=ONE, width=2.0, dash="dashed")
    c.segment((x - 1.3, low), (x + 1.3, low), color=TOTAL, width=2.0)
    text(c, x, top, "one determinant", INK, "above", gap=4)
    text(c, x, low, "exact", INK, "below", gap=4)
    c.arrow((x, top - 0.1), (x, low + 0.1), color=KINETIC, width=1.6, )
    for i, t in enumerate(("the rest:", "1 to 2 eV", "for each", "pair")):
        text(c, x + 0.08, 6.1 - 0.5 * i, t, INK, "right", gap=4)
    # the two kinds
    card(c, 4.2, 5.2, 9.0, 9.1, BETTER, "electrons dodge")
    nucleus(c, 6.6, 7.2, 0.2, words="2+")
    for s in (-1, 1):
        electron(c, 6.6 + 1.0 * s, 7.2 + 0.35 * s, 0.17, INK)
    text(c, 6.6, 6.2, "many tiny weights", INK)
    text(c, 6.6, 5.7, r"near $\mathrm{H_2}$ at 1.4 bohr", INK)
    card(c, 4.2, 0.9, 9.0, 4.8, KINETIC, "electrons must decide")
    for s in (-1, 1):
        nucleus(c, 6.6 + 1.3 * s, 2.9, 0.2)
        electron(c, 6.6 + 1.3 * s, 3.33, 0.17, INK)
    text(c, 6.6, 2.9, "?", INK, size="small")
    text(c, 6.6, 1.95, "two large weights", INK)
    text(c, 6.6, 1.45, r"$\mathrm{H_2}$ at 10 bohr", INK)
    for y in (7.15, 2.85):
        c.arrow((9.1, y), (9.8, y), color=WALL, width=1.5)
        c.arrow((3.55, 5.0), (4.1, 5.0 + 0.6 * (y - 5.0)), color=WALL, width=1.2)
    for y, lines in ((7.15, ("Q3: more", "configurations", "Q4: the density")), (2.85, ("Q3: begin with", "two or more", "determinants"))):
        for i, t in enumerate(lines):
            text(c, 9.95, y + 0.5 - 0.5 * i, t, INK, "right", gap=0)
    text(c, 6.73, 0.35, "No pair is broken? Then most of the rest falls out of a difference: Q2.", INK)
