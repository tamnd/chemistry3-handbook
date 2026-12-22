"""P1, Chapter 9, fig:bon-broken-bond-pays-not. The wrong account of a broken bond beside the measured one."""

from _p1_09 import ENERGY, PUSH, two_atoms

from chb.figlib import FULL, figure
from chb.figlib import elements as el

K = 0.0062                                                   # units of the drawing for one kJ/mol
D = ENERGY["H2"]
IN, OUT = el.role("heat in"), el.role("heat out")


@figure("p1-09-broken-bond-pays-not", size=(FULL, 2.7), panels=2, kind="energy-profile",
        alt="Two ladders of energy for one mole of hydrogen molecules. Left, with a cross: the two moles of atoms lie "
            "436 kJ below the molecules, so the break gives energy. Right: the atoms lie 436 kJ above the molecules, "
            "so the break costs energy.")
def broken_bond(wrong, right):
    for c, atoms, colour, words in ((wrong, -D, OUT, "gives 436 kJ?"), (right, D, IN, "costs 436 kJ")):
        low = min(atoms, 0)
        for x, e, d in ((0, 0, 74), (3.6, atoms, 190)):
            y = K * (e - low)
            c.segment((x, y), (x + 2.4, y), width=1.6)
            two_atoms(c, x + 1.2, y + 0.62, d, scale=0.0085)
        c.arrow((3.0, K * (0 - low)), (3.0, K * (atoms - low)), color=colour, width=2.4)
        c.text((3.0, K * abs(D) / 2), words, pos="right" if c is right else "left", color=colour, gap=5)
        c.text((1.2, K * (0 - low)), "molecules", pos="below", gap=4)
        c.text((4.8, K * (atoms - low)), "loose atoms", pos="below", gap=4)
    for s in (-1, 1):                                        # the cross at the wrong account
        wrong.segment((4.8 - 0.35, 2.7 - 0.35 * s), (4.8 + 0.35, 2.7 + 0.35 * s), color=PUSH, width=2.6)
    wrong.caption, right.caption = "wrong", "measured"
