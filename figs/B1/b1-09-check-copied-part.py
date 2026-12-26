"""B1, Chapter 9, fig:inh-check-copy. The substrate of triose phosphate isomerase, its short-lived stage, and phosphoglycolate."""

from _b1 import page
from _b1_08 import say
from _b1_09 import BRAKE, SUBSTRATE, molecule
from chb.figlib import FULL, figure

SX, SY = 0.57, 0.36


@figure("b1-09-check-copied-part", size=(FULL, 2.2), kind="structure",
        alt="Three drawings with the same phosphate group at the left. Left, a carbon with an OH group and at the end a C=O group with an H. Middle, the end is flat: a double bond between two carbons, one with OH and one with O minus. "
            "Right, phosphoglycolate: number 1 at the phosphate group, number 2 at the CH2 group, and number 3 at the end, a carbon with a double bond to one oxygen and a single bond to an O minus.")
def draw(c):
    page(c, FULL, 2.2)
    for k in range(3):
        x0, y0 = 1.05 + 4.55 * k, 2.55
        p = [(x0 + SX * i, y0 + (SY if i % 2 else 0)) for i in range(5)]
        c.text((p[0][0] + 0.12, p[0][1]), r"$^{2-}\mathrm{O_3P}$", pos="left", gap=0)
        at = {"o": (*p[1], "O"), "3": (*p[2], ""), "2": (*p[3], "")}
        c.segment((p[0][0] + 0.17, p[0][1] + 0.1), (p[1][0] - 0.15, p[1][1] - 0.09), color="ink", width=1.3)
        bonds = [("o", "3"), ("3", "2")]
        if k < 2:
            at |= {"2o": (p[3][0], p[3][1] + 0.72, "OH"), "1": (*p[4], ""), "1o": (p[4][0] + SX, p[4][1] + SY, "O" if k == 0 else "O-"), "1h": (p[4][0], p[4][1] - 0.7, "H")}
            bonds += [("2", "2o"), ("2", "1", 1 if k == 0 else 2), ("1", "1o", 2 if k == 0 else 1), ("1", "1h")]
            if k == 0:
                at["2h"] = (p[3][0] + 0.64, p[3][1] + 0.3, "H")
                bonds.append(("2", "2h", 1))
        else:
            at |= {"2o": (p[3][0], p[3][1] + 0.72, "O"), "1o": (p[4][0], p[4][1], "O-")}
            bonds += [("2", "2o", 2), ("2", "1o")]
            for (x, y), n in (((p[0][0] - 0.3, p[0][1] - 0.62), 1), ((p[2][0], p[2][1] - 0.62), 2), ((p[3][0] + 0.85, p[3][1] + 0.42), 3)):
                c.circle((x, y), 0.23, n=36, fill="white", color=BRAKE, width=1.2)
                c.text((x, y), str(n), color=BRAKE)
        molecule(c, at, bonds)
        say(c, (x0 - 0.85, 4.9), ("the substrate", "for a moment", "phosphoglycolate")[k], "right", (SUBSTRATE, "ink", BRAKE)[k], gap=0)
        if k:
            c.segment((x0 - 1.1, 0.7), (x0 - 1.1, 5.1), color="light", width=0.8)
