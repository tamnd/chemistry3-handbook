"""P4, Chapter 7, fig:hit-right-side. Six meetings of NO with ozone; one can give the new molecule at once."""

from _p4_07 import FULL, INK, SHAPE, card, label, page, tint

from chb.figlib import figure
from chb.figlib import particles as pt

H = 2.75
CARDS = (("N to an end atom", True), ("O to an end atom", False), ("N to the middle", False), ("O to the middle", False), ("the side to an end", False), ("the side to the middle", False))


@figure("p4-07-right-side-first", size=(FULL, H), kind="particles",
        alt="Six cards with a molecule of nitrogen monoxide that comes to a molecule of ozone. In the first the nitrogen side comes to an end atom, and the "
            "card is marked as good. In the others the oxygen side comes first, or the nitrogen comes to the middle atom, or the molecule comes with its "
            "side.")
def right_side_first(c):
    page(c, FULL, H)
    for i, (words, good) in enumerate(CARDS):
        x0, y0 = 0.35 + 4.4 * (i % 3), 3.65 - 3.35 * (i // 3)
        card(c, x0, y0, x0 + 4.05, y0 + 3.05, color=SHAPE if good else "muted", fill=tint(SHAPE, 0.9) if good else "white", width=1.3 if good else 0.7)
        label(c, x0 + 2.02, y0 + 2.7, words, SHAPE if good else INK, "center")
        end = i in (0, 1, 4)
        # ozone: end atoms to the left when it is met at an end, the open side of the bend to the right when it is met in the middle
        pt.molecule(c, (x0 + (2.75 if end else 3.05), y0 + (1.0 if end else 1.25)), "O3", r=0.3, turn=0 if end else 90)
        px, py = x0 + 0.85, y0 + (0.85 if end else 1.25)
        pt.molecule(c, (px, py), "NO", r=0.3, turn=(180, 0, 180, 0, 90, 90)[i])
        c.arrow((px + 0.62 if i < 4 else px + 0.42, py), (px + 1.0, py), color=INK, width=1.0)
