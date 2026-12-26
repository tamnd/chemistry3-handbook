"""O2, Chapter 8, fig:mic-check-doors. Four molecules, A to D, for the first check of the chapter."""

from _o2_08 import FULL, chain, fields, figure, general, page, scene

H = 1.45
RING = {1: (0, 0.5), 2: (0.95, 0.19), 3: (0.588, -0.93), 4: (-0.588, -0.93), 5: (-0.95, 0.19), 6: (0, 1.5)}


@figure("o2-08-check-mark-the-doors", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four fields. A: CH3-CH=CH-CHO. B: a ring of five carbon atoms with C=O and a C=C directly beside it. C: CH2=CH-CH2-CHO. D: a chain with two CH3 groups at one end of a C=C, and beside it a C=O with a CH3 group.")
def four(c):
    page(c, FULL, H)
    for b, name in zip(fields(c, 2.54 * H, 1, 4), "ABCD", strict=True):
        scene(c, b, name, "")
        x, y = (b[0] + b[2]) / 2 + 0.05, (b[1] + b[3]) / 2 - 0.2
        if name == "B":
            general(c, "[C:1]1(=[O:6])[CH:2]=[CH:3][CH2:4][CH2:5]1", x, y, xy=RING, bond=0.78, middle=True)
        else:
            chain(c, {"A": "C C = C C(=O)", "C": "C = C C C(=O)", "D": "C C(C) = C C(=O) C"}[name], x, y, 0.72 if name != "D" else 0.66, shade=False)
