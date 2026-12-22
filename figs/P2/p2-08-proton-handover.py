"""P2, Chapter 8, fig:pro-proton-handover. One proton goes from ethanoic acid to water, in three moments."""

import math

from _p2_08 import _along, acid_atoms, sticks

from chb.figlib import FULL, figure

ATOMS, BONDS = acid_atoms()
GIVER = ATOMS[6][1:]                                   # the O atom that holds the proton first
FAR = 2.7                                              # angstroms between the two O atoms of a hydrogen bond, drawn
TAKER = _along(GIVER, 0, FAR)
WATER = [("O", *TAKER), ("H", *_along(TAKER, 65, 0.96)), ("H", *_along(TAKER, -65, 0.96))]


@figure("p2-08-proton-handover", size=(FULL, 1.6), panels=3, kind="particles",
        alt="Three moments. Before: the marked proton sits on an O atom of ethanoic acid and points at the O atom of a "
            "water molecule. Between: the proton is halfway between the two O atoms. After: it sits on the water, "
            "which is now H3O with a plus sign, and the O atom that lost it has a minus sign.")
def proton_handover(*panels):
    for c, d, words in zip(panels, (0.98, FAR / 2, FAR - 0.98), ("before", "between", "after"), strict=True):
        proton = _along(GIVER, 0, d)
        n = len(ATOMS)
        atoms = [*ATOMS, *WATER, ("H", *proton)]
        bonds = [*BONDS, (n, n + 1, 1), (n, n + 2, 1)]
        if d < 1:
            bonds.append((6, n + 3, 1))
        elif d > FAR / 2 + 0.1:
            bonds.append((n, n + 3, 1))
        gaps = {"before": ((d + 0.36, FAR - 0.5),), "between": ((0.5, d - 0.36), (d + 0.36, FAR - 0.5)),
                "after": ((0.5, d - 0.36),)}[words]
        for a, b in gaps:
            c.segment(_along(GIVER, 0, a), _along(GIVER, 0, b), color="muted", width=0.9, dash="dotted")
        sticks(c, atoms, bonds, moving=(n + 3,))
        if words == "after":
            c.label(_along(GIVER, -75, 0.78), "-", pos="center")
            c.label(_along(TAKER, 0, 0.72), "+", pos="center")
        c.view(-2.55, 5.0, -2.3, 1.95)
        c.caption = words
        assert math.isclose(math.dist(GIVER, TAKER), FAR)
