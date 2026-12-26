"""P5, Chapter 11, fig:pes-lengths. Four bonds on one ruler."""

from _p5 import GREY, LOST, STRUT, molecule, page, says, tint
from _p5_11 import STATES

from chb.figlib import FULL, figure

BONDS = (("N2+", "B", "third band", LOST), ("N2", "X", "molecule", "ink"), ("N2+", "X", "first band", LOST), ("N2+", "A", "second band", LOST))


@figure("p5-11-bond-lengths-of-the-ion", size=(FULL, 1.9), kind="drawing",
        alt="A ruler from 106 to 119 picometres. Marks stand at 107.42 for the ion of the third band, at 109.77 for the molecule, at 111.64 for the ion of the first "
            "band, and at 117.49 for the ion of the second band.")
def ruler(c):
    page(c, FULL, 1.9)

    def x(r):
        return 0.8 + 11.8 * (r - 106) / 13

    c.rounded_rect(0.3, 0.75, 13.1, 1.75, 0.08, color=GREY, width=0.9, fill=tint("#D9A441", 0.8))
    for t in range(106, 120):
        c.segment((x(t), 1.75), (x(t), 1.5 if t % 2 else 1.4), width=0.8)
        if t % 2 == 0:
            c.text((x(t), 1.4), f"{t}", pos="below", size="small", gap=1)
    c.text((6.7, 0.35), STRUT + "length of the bond in pm")
    for species, state, words, colour in BONDS:
        r = STATES[species, state]["re_pm"]
        c.arrow((x(r), 2.75), (x(r), 1.8), color=colour, width=1.6)
        c.text((x(r), 3.0), f"{r:.2f}", color=colour)
        c.text((x(r), 3.5), STRUT + words, color=colour)
    says(c, 13.3, 4.45, "measured")
    molecule(c, x(109.77), 4.25, "N", "N", bond=0.72)
