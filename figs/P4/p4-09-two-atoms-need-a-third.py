"""P4, Chapter 9, fig:alo-two-atoms-need-a-third. Two rows of three moments: two atoms alone, and two atoms with a partner at the right moment."""

from _p4_09 import COOL, FORMED, FULL, HOT, INK, M, SMALL, card, page, partner, text, tint

from chb.figlib import figure

H = 2.75
X = (2.35, 6.7, 11.05)


def atom(c, x, y, go=0.0, col=COOL):
    """An atom, and an arrow of its flight to the left or to the right."""
    c.circle((x, y), 0.24, n=50, color=col, fill=tint(col, 0.55), width=1.0)
    if go:
        s = 1 if go > 0 else -1
        c.arrow((x + 0.32 * s, y), (x + 0.32 * s + go, y), color=col, width=1.3)


@figure("p4-09-two-atoms-need-a-third", size=(FULL, H), kind="particles",
        alt="Two rows with three moments each. Above, two atoms fly towards each other, touch and fly apart again. Below, two atoms fly towards each other, a partner M flies slowly to the pair while the atoms touch, "
            "and at the end M flies away with a long arrow and the two atoms are bound.")
def need(c):
    page(c, FULL, H)
    for row, (y0, words) in enumerate(((3.65, ("They meet.", "Nobody is near.", "They part.")), (0.3, ("They meet.", "A third one comes.", "The two stay together.")))):
        for i, x in enumerate(X):
            col = FORMED if row and i == 2 else "muted"
            card(c, x - 2.05, y0, x + 2.05, y0 + 3.05, color=col)
            text(c, x, y0 + 2.62, words[i], FORMED if row and i == 2 else INK, size=SMALL)
        y = y0 + (1.25 if row == 0 else 1.6)
        atom(c, X[0] - 1.2, y, 0.65)
        atom(c, X[0] + 1.2, y, -0.65)
        atom(c, X[1] - 0.2, y, col=HOT)
        atom(c, X[1] + 0.2, y, col=HOT)
        if row == 0:
            atom(c, X[2] - 0.6, y, -0.65)
            atom(c, X[2] + 0.6, y, 0.65)
        else:
            partner(c, X[1] - 1.35, y0 + 0.6, 0.24, go=(0.5, 0.35), width=0.9)
            atom(c, X[2] - 0.95, y, col=FORMED)
            atom(c, X[2] - 0.57, y, col=FORMED)
            partner(c, X[2] + 0.05, y0 + 0.65, 0.24, go=(1.25, 0.6), width=2.0)
            text(c, X[2] + 0.35, y0 + 0.42, "faster", M, "right", gap=0, size=SMALL)
