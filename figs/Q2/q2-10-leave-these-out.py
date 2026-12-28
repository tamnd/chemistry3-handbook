"""Q2, Chapter 10, fig:irn-leave-out. Bands and nuclei that belong in no comparison, and those that need a mean first."""

from _q2_10 import EXACT, FULL, HYBRID, card, page, words

from chb.figlib import figure

PARTS = ((EXACT, "leave out", ("bands of O-H and N-H bonds in a crowd", "protons on oxygen and nitrogen", "overtones, sums and Fermi pairs", "bands of the solvent and of the air")),
         (HYBRID, "take a mean first", ("the three protons of a CH$_3$ group", "shapes that change into each other", "groups that a mirror brings together", "two CH$_3$ groups that a turn exchanges")))


@figure("q2-10-leave-these-out", size=(FULL, 2.4), kind="drawing",
        alt="Two columns. Leave out: bands of OH and NH bonds in a crowd, protons on oxygen and nitrogen, overtones, sums and Fermi pairs, bands of the solvent "
            "and of the air. Take a mean first: the three protons of a CH3 group, shapes that change into each other, groups that a mirror or a turn "
            "exchanges. Below: make this list before you compute any misfit.")
def fig(c):
    page(c, FULL, 2.4)
    for i, (hue, head, items) in enumerate(PARTS):
        x = 0.1 + 6.85 * i
        card(c, x, 5.1, x + 6.4, 5.8, head, color=hue)
        for j, s in enumerate(items):
            words(c, x + 0.2, 4.55 - 0.78 * j, s, pos="right")
        c.segment((x, 1.75), (x, 5.1), color=hue, width=1.0)
    words(c, 6.8, 0.75, "Make this list before you compute any misfit.")
