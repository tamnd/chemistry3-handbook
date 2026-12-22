"""P2, Chapter 9, fig:buf-same-protons. The protons that 25 mL of a strong and of a weak acid can give: free ones, and ones that are still held."""

import math

from _p2_09 import ACID, HA, KA

from chb.figlib import FULL, figure, tint

C, V = 0.10, 25.0
h = (-KA + math.sqrt(KA * KA + 4 * KA * C)) / 2
FREE = V * h
assert V * C == 2.5 and round(FREE, 2) == 0.03 and round(C / h) == 76, (FREE, C / h)
W = 11.0 / 2.5


@figure("p2-09-same-protons", size=(FULL, 1.45), kind="graph",
        alt="Two bars of the same length, 2.5 mmol. For hydrochloric acid the whole bar is free oxonium ions. For ethanoic acid only a thin strip of "
            "0.03 mmol at the left is free, and 2.47 mmol are still held in whole molecules. Both need 2.5 mmol of hydroxide.")
def same_protons(c):
    for y, name, free in ((2.4, r"\mathrm{HCl}", 2.5), (0.0, r"\mathrm{CH_3COOH}", FREE)):
        c.label((-0.4, y + 0.65), name, pos="left", gap=0)
        c.path([(0, y), (W * 2.5, y), (W * 2.5, y + 1.3), (0, y + 1.3)], closed=True, fill=HA, color="ink", width=0.7)
        c.path([(0, y), (W * free, y), (W * free, y + 1.3), (0, y + 1.3)], closed=True, fill=tint(ACID, 0.35), color="ink", width=0.7)
        c.text((W * 2.5 + 0.4, y + 0.65), "needs 2.5 mmol of base", pos="right", gap=0)
    c.text((W * 1.25, 3.05), "2.5 mmol free", pos="center")
    c.text((W * 1.25, 0.65), "2.47 mmol held in molecules, 0.03 free", pos="center")
    c.view(-3.0, 17.5, -0.2, 3.9)
