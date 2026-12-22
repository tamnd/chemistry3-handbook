"""P2, Chapter 1, fig:eqp-solution-unknown-gas. The same points with the slopes of three carbonates."""

from _p2_01 import CO2, MARK, SODA
from _p2_01_unknown import CUT, LOSS, MASS, PART, SLOPE

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch
from chb.figlib import physics as ph

ALT = ("The five points with three straight lines that start together below zero: calcium carbonate rises too fast, "
       "potassium carbonate too slowly, and sodium carbonate goes through the points.")
assert min(PART, key=lambda s: abs(PART[s] - SLOPE)) == "Na2CO3"


@figure("p2-01-solution-unknown-gas", size=(WIDE, 2.6), aspect="auto", alt=ALT, kind="graph")
def solution_unknown_gas(c):
    f = ph.Frame(c, (0, 5.5), (-0.2, 2.4))
    f.axes("\\text{powder}", "\\text{loss}", "g", "g", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 0.5, 1.0, 1.5, 2.0])
    for s, colour, dash in (("CaCO3", MARK, "dashed"), ("Na2CO3", SODA, None), ("K2CO3", CO2, "dashed")):
        f.curve(([0, 5.2], [CUT, CUT + PART[s] * 5.2]), color=colour, width=1.2, **({"dash": dash} if dash else {}))
        c.label(f(5.2, CUT + PART[s] * 5.2), ch.tex(s), pos="above right" if s == "CaCO3" else "right", gap=4)
    c.points(f.pts(MASS, LOSS), color="ink", r=2.8)
