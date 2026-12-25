"""B1, Chapter 9, fig:inh-copy. The substrate of HMG-CoA reductase, the half finished stage, and the end of a statin."""

import math

from _b1 import page
from _b1_08 import say
from _b1_09 import BRAKE, FREE, molecule
from chb.figlib import FULL, figure

B = 0.74


@figure("b1-09-copy-of-the-top", size=(FULL, 3.0), kind="structure",
        alt="Three chains side by side, each with an acid group COO minus at the top and an OH group on the third carbon. Left, the fifth carbon has a flat C=O group and a sulfur atom that carries CoA. Middle, the fifth carbon has an OH group, an H and the sulfur atom. "
            "Right, in orange, the fifth carbon has an OH group and an H, and a CH2 group stands where the sulfur was; a grey rest follows.")
def draw(c):
    page(c, FULL, 3.0)
    for k in range(3):
        x0, ink = 1.5 + 4.6 * k, BRAKE if k == 2 else None
        p = [(x0 + (0 if i % 2 else 0.5 * B), 6.05 - i * B * math.cos(math.radians(30))) for i in range(7)]
        at = {"1": (*p[0], "COO-"), "2": (*p[1], ""), "3": (*p[2], ""), "3o": (p[2][0] + 0.7, p[2][1] + 0.3, "OH"), "4": (*p[3], ""), "5": (*p[4], ""), "6": (*p[5], "CH2" if k == 2 else "S", True)}
        bonds = [("1", "2", 1, ink), ("2", "3", 1, ink), ("3", "3o", 1, ink), ("3", "4", 1, ink), ("4", "5", 1, ink), ("5", "6", 1, ink)]
        at["3m"] = (p[2][0] + 0.7, p[2][1] - 0.3, "CH3" if k < 2 else "H")
        bonds.append(("3", "3m", 1, ink))
        if k == 0:
            at["5o"] = (p[4][0] + 0.75, p[4][1], "O")
            bonds.append(("5", "5o", 2))
        else:
            at |= {"5o": (p[4][0] + 0.7, p[4][1] + 0.3, "OH"), "5h": (p[4][0] + 0.7, p[4][1] - 0.3, "H")}
            bonds += [("5", "5o", 1, ink), ("5", "5h", 1, ink)]
        if k == 2:
            c.segment((p[5][0] + 0.07, p[5][1] - 0.17), (p[6][0], p[6][1] - 0.02), color=FREE, width=2.2)
            c.rounded_rect(p[6][0] - 0.75, p[6][1] - 0.62, p[6][0] + 0.95, p[6][1] - 0.02, 0.2, fill="#E5E7EB", color=FREE, width=1.0)
            say(c, (p[6][0] + 0.1, p[6][1] - 0.32), "large rest", "center", "#4B5563")
            at["2h"] = at["1"]
            del at["2h"]
        else:
            at["7"] = (*p[6], "")
            c.segment((p[5][0] + 0.09, p[5][1] - 0.14), (p[6][0], p[6][1] + 0.0), color="ink", width=1.3)
            del at["7"]
            say(c, (p[6][0] - 0.12, p[6][1] - 0.2), "CoA", "right", "ink", gap=0)
        molecule(c, at, bonds, {n: BRAKE for n in at} if ink else None)
        say(c, (x0 - 1.15, 7.0), ("the substrate", "half finished", "the end of a statin")[k], "right", "ink", gap=0)
        if k:
            c.segment((4.6 * k - 0.1, 0.5), (4.6 * k - 0.1, 7.2), color="light", width=0.8)
