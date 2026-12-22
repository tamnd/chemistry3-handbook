"""P2, Chapter 1, fig:eqp-xi-max. The two reactants against the extent: the first line that meets zero ends the reaction."""

from _p2_01 import ACID, SODA, molar

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import physics as ph

SODA0, ACID0 = 5000 / molar("NaHCO3"), 5000 / molar("C6H8O7")                # mmol in 5.00 g
END = SODA0 / 3
assert round(END, 2) == 19.84 and round(ACID0 - END, 1) == 6.2 and END < ACID0
ALT = ("A graph of two amounts in mmol against the extent. Baking soda falls from 59.5 and meets zero at 19.8 mmol. "
       "Citric acid falls from 26.0 and is still at 6.2 there. Both lines go on dotted, below zero in a grey "
       "region marked as impossible.")


@figure("p2-01-xi-max", size=(FULL, 2.9), aspect="auto", alt=ALT, kind="graph")
def xi_max(c):
    f = ph.Frame(c, (0, 32), (-20, 65))
    c.path([(0, -20), (32, -20), (32, 0), (0, 0)], closed=True, color=None, fill=tint("ink", 0.92), layer=BACK)
    f.axes("\\xi", "n", "mmol", "mmol", xticks=range(0, 31, 5), yticks=range(-20, 61, 20), over=(1.2, 4))
    f.curve(lambda x: SODA0 - 3 * x, 0, END, color=SODA, n=2)
    f.curve(lambda x: ACID0 - x, 0, END, color=ACID, n=2)
    c.segment((END, 0), ((SODA0 + 18) / 3, -18), color=SODA, width=1.0, dash="dotted")
    c.segment((END, ACID0 - END), (31, ACID0 - 31), color=ACID, width=1.0, dash="dotted")
    c.segment((END, 0), (END, 44), color="muted", width=0.8, dash="dashed")
    f.point(END, 0, color=SODA)
    f.point(END, ACID0 - END, color=ACID)
    c.label((END, 48), "\\xi_{\\mathrm{max}} = 19.8\\ \\mathrm{mmol}", pos="center", halo=True)
    c.text((6.5, 44), "baking soda", pos="right", color=SODA)
    c.text((1.2, 15), "citric acid", pos="right", color=ACID)
    c.text((END + 0.5, 11), "6.2 mmol of acid are left", pos="right", color=ACID, halo=True)
    c.text((1, -11), "less than nothing: impossible", pos="right", color="muted")
