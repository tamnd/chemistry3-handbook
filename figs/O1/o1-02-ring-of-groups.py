"""O1, Chapter 2, fig:drw-ring. The twelve groups in a ring, each with the chapter where it reacts."""

import numpy as np
from _o1_02 import KINDS, STRUT, TWELVE, card, page, tint
from chb.figlib import FULL, figure

H = 3.55
WHERE = {"acid": "3 and O2", "ester": "O2", "amide": "O2", "nitrile": "8", "aldehyde": "O2", "ketone": "O2", "alcohol": "13",
         "amine": "4 and O3", "double": "10", "triple": "11", "ether": "13", "halogen": "8 and 9"}
RING = ("double", "triple", "halogen", "alcohol", "ether", "amine", "nitrile", "amide", "ester", "acid", "ketone", "aldehyde")
MAIN = ("double", "triple", "halogen", "alcohol", "ether")          # the groups that this volume lets react


@figure("o1-02-ring-of-groups", size=(FULL, H), aspect="auto", kind="structure",
        alt="Twelve small cards in a ring. Each has a group with R for the rest of the molecule, its name, and a chapter. Five have a strong "
            "frame and react in this volume: double bond in Chapter 10, triple bond in 11, halogen in 8 and 9, alcohol and ether in 13.")
def ring_of_groups(c):
    page(c, FULL, H)
    assert sorted(RING) == sorted(TWELVE)
    w, h = 2.55, 2.1
    xs = np.linspace(0.12, 13.34 - w, 4)
    ys = (6.78, 4.52, 2.26, 0.05)
    spots = [(xs[i], ys[0]) for i in range(4)] + [(xs[3], ys[1]), (xs[3], ys[2])] + [(xs[i], ys[3]) for i in (3, 2, 1, 0)] + \
            [(xs[0], ys[2]), (xs[0], ys[1])]
    for kind, (x, y) in zip(RING, spots, strict=True):
        colour = KINDS[kind].colour
        strong = kind in MAIN
        c.rounded_rect(x, y, x + w, y + h, 0.12, fill=tint(colour, 0.8 if strong else 0.95), color=colour, width=1.8 if strong else 0.7)
        card(c, kind, (x + w / 2, y + 1.44))
        c.text((x + w / 2, y + 0.56), STRUT + KINDS[kind].name, color=colour)
        c.text((x + w / 2, y + 0.2), STRUT + WHERE[kind], color="mutedtext", size="small")
    c.text((6.73, 5.15), STRUT + r"\textbf{twelve places}")
    c.text((6.73, 4.65), STRUT + "where something can happen")
    c.text((6.73, 3.9), STRUT + "strong frame: it reacts in this volume", color="mutedtext")
    c.text((6.73, 3.45), STRUT + "grey words: the chapter, or the volume", color="mutedtext")
