"""M1, Chapter 14: what is left of a chain after each of the three ways."""

from _m1_14 import ONE, RIGHT, TWO, WRONG, arrow, beads, lines, page, panel, words

from chb.figlib import FULL, figure

H = 3.0


@figure("m1-14-three-ways", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A row of twelve beads on the left. Three arrows lead from it. The upper one ends at two shorter rows: the chain stays. The "
             "middle one ends at twelve single beads: the chain is opened. The lower one ends at carbon dioxide, water and heat: the carbon "
             "is burnt. On the right stands what a new bottle needs: a press, new chains, and in the last case new plastic from the start.")
def three_ways(c):
    page(c, FULL, H)
    beads(c, 0.35, 3.9, 12, step=0.21)
    words(c, 1.5, 4.45, "used plastic")
    rows = ((6.05, "1  the chain stays", RIGHT, ("melt it, and press", "a new bottle")), (3.9, "2  the chain is opened", TWO, ("clean it, join it", "again, and press")), (1.75, "3  the carbon is burnt", WRONG, ("no way back, only", "a new plastic")))
    for k, (y, t, ink, need) in enumerate(rows):
        panel(c, 4.75, y - 0.85, 8.75, y + 0.85, ink, k=0.93)
        words(c, 6.75, y + 0.5, t, ink)
        arrow(c, (3.0, 3.9 + 0.12 * (1 - k)), (4.65, y), ink, 1.2)
        lines(c, 9.75, y, need, "ink", "right")
        arrow(c, (8.85, y), (9.6, y), "muted", 0.9, "dashed" if k == 2 else "solid")
    beads(c, 5.2, 5.75, 7, step=0.21)
    beads(c, 7.2, 5.75, 5, step=0.21)
    for j in range(12):
        c.circle((5.1 + 0.3 * j, 3.6 + (0.12 if j % 2 else -0.12)), 0.085, fill=ONE, color=ONE, width=0.5)
    words(c, 6.75, 1.45, "$\\mathrm{CO_2 + H_2O}$ and heat")
    words(c, 6.75, 7.2, "what is left", "mutedtext")
    words(c, 9.75, 7.2, "what a new bottle needs", "mutedtext", "right")
