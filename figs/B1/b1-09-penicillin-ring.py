"""B1, Chapter 9, fig:inh-ring. The end of a peptide with two alanines, and penicillin in the same direction."""

from _b1 import WRONG, page
from _b1_08 import say
from _b1_09 import above, molecule
from chb.figlib import FULL, figure

SX, SY = 0.68, 0.38


@figure("b1-09-penicillin-ring", size=(FULL, 2.5), kind="structure",
        alt="Left, a chain from R through C=O, NH, a carbon with CH3, C=O, a red bond to NH, a carbon with CH3, and an acid group COO minus. Right, penicillin: R, C=O, NH, and then a ring of four with a C=O group and a red bond to the nitrogen. "
            "A ring of five with a sulfur atom and two CH3 groups shares the nitrogen, and it carries the acid group COO minus.")
def draw(c):
    page(c, FULL, 2.5)
    c.segment((6.62, 0.5), (6.62, 6.1), color="light", width=0.8)
    for k in range(2):
        x0, y0 = (0.45, 6.95)[k], 3.3
        p = [(x0 + SX * i, y0 + (SY if i % 2 else 0)) for i in range(8)]
        at = {"r": (*p[0], "R"), "1": (*p[1], ""), "1o": (p[1][0], p[1][1] + 0.72, "O"), "2": (*p[2], "N"), "3": (*p[3], "")}
        bonds = [("r", "1"), ("1", "1o", 2), ("1", "2"), ("2", "3")]
        above(c, p[2], "H", -0.33)
        if k == 0:
            at |= {"3m": (p[3][0], p[3][1] + 0.72, "CH3"), "4": (*p[4], ""), "4o": (p[4][0], p[4][1] - 0.72, "O"), "5": (*p[5], "N"), "6": (*p[6], ""), "6m": (p[6][0], p[6][1] - 0.72, "CH3"), "7": (*p[7], "COO-")}
            bonds += [("3", "3m"), ("3", "4"), ("4", "4o", 2), ("4", "5", 1, WRONG), ("5", "6"), ("6", "6m"), ("6", "7")]
            above(c, p[5], "H")
            say(c, (p[3][0] + 0.15, 1.5), "alanine", "center", "mutedtext")
            say(c, (p[6][0] + 0.1, 1.5), "last alanine", "center", "mutedtext")
        else:
            a, side = p[3], 0.82
            n, five = (a[0] + side, a[1] - side), (a[0] + side, a[1])
            s, two, three = (a[0] + side + 0.8, a[1] + 0.32), (a[0] + side + 1.32, a[1] - side / 2), (a[0] + side + 0.8, a[1] - side - 0.32)
            c.polygon([a, five, n, (a[0], n[1])], fill="#FDE8E8", color=None, layer=1)
            at |= {"4": (a[0], n[1], ""), "4o": (a[0] - 0.55, n[1] - 0.5, "O"), "n": (*n, "N"), "5": (*five, ""), "s": (*s, "S"), "2c": (*two, ""), "3c": (*three, ""),
                   "m1": (two[0] + 0.62, two[1] + 0.36, "CH3"), "m2": (two[0] + 0.62, two[1] - 0.36, "CH3"), "acid": (three[0] + 0.2, three[1] - 0.72, "COO-")}
            bonds += [("3", "4"), ("4", "4o", 2), ("4", "n", 1, WRONG), ("3", "5"), ("5", "n"), ("5", "s"), ("s", "2c"), ("2c", "3c"), ("3c", "n"), ("2c", "m1"), ("2c", "m2"), ("3c", "acid")]
            say(c, (a[0] + side / 2, 5.2), "ring of four", "center", WRONG)
            c.segment((a[0] + side / 2, 4.95), (a[0] + side / 2, a[1] - 0.25), color=WRONG, width=0.8)
        molecule(c, at, bonds)
        say(c, ((0.45, 6.95)[k] - 0.15, 5.95), ("the end of a peptide", "penicillin")[k], "right", "ink", gap=0)
