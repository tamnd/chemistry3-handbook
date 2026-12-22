"""P2, Chapter 1, fig:eqp-problem-unknown-gas. The loss of mass of an unknown carbonate in too much acid, simulated."""

from _p2_01 import CO2
from _p2_01_unknown import LOSS, MASS

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

ALT = ("Graph of the loss of mass against the mass of the powder. Five points for 1 to 5 g lie on a straight line that "
       "does not go through the origin: " + ", ".join(f"{y:.2f}" for y in LOSS) + " g. Simulated.")


@figure("p2-01-problem-unknown-gas", size=(WIDE, 2.5), aspect="auto", alt=ALT, kind="graph")
def problem_unknown_gas(c):
    f = ph.Frame(c, (0, 5.5), (0, 2.2))
    f.axes("\\text{powder}", "\\text{loss}", "g", "g", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 0.5, 1.0, 1.5, 2.0])
    c.points(f.pts(MASS, LOSS), color=CO2, r=2.8)
