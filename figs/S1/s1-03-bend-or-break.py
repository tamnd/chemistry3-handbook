"""S1, Chapter 3, fig:fee-bend-or-break. Mai bends a paper card, a wooden spoon and a biscuit."""

from _s1 import Art, card, page, spoon
from _s1_03 import bent_card, biscuit, crumbs, grip

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-03-bend-or-break", size=(FULL, 2.0), kind="drawing",
        alt="Three cards. Two hands bend a paper card to an arch. Two hands hold a wooden spoon at its ends, and it stays straight. Two hands hold a biscuit that has broken into two pieces, and "
            "crumbs fall.")
def bend_or_break(c):
    page(c, FULL, 2.0)
    for k, w in enumerate(("bendy", "stiff", "It breaks!")):
        x = 0.05 + 4.5 * k
        card(c, x, 0.05, x + 4.36, 5.0, w, fill="#FFF6E3")
        a = Art(c, (x + 2.18, 2.6), 0.94)
        if k == 0:
            bent_card(a.sub((0, 0)), 1.35, 0.95)
        elif k == 1:
            spoon(a.sub((-1.75, 0.35), 0.86, turn=-90), "wood")
        else:
            biscuit(a.sub((-0.22, 0.75), 1.0, turn=14), -1)
            biscuit(a.sub((0.22, 0.75), 1.0, turn=-14), 1)
            crumbs(a, [(-0.1, -0.1), (0.15, -0.45), (-0.2, -0.7), (0.05, -0.95)])
        q, y = ((1.35, 0.3), (1.45, 0.35), (1.15, 0.45))[k]
        for s in (-1, 1):
            grip(a.sub((s * q, y), 0.8), side=s)
