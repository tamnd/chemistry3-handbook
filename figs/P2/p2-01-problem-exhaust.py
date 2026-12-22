"""P2, Chapter 1, fig:eqp-problem-exhaust. What comes from a bad ethanol flame, for the reader to go back to the start."""

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

ALT = ("Two boxes. The box before the reaction is empty, with a question mark. The box after it has two molecules of carbon "
       "dioxide, two of carbon monoxide and six of water.")
AFTER = {"CO2": 2, "CO": 2, "H2O": 6}
ch.conserved({"C2H6O": 2, "O2": 5}, AFTER)


@figure("p2-01-problem-exhaust", size=(FULL, 1.95), alt=ALT, kind="particles")
def problem_exhaust(c):
    ch.box(c, 0, 0, 6.4, 4.0)
    c.text((3.2, 2.0), "ethanol and oxygen: how many?")
    ch.fill(c, ch.box(c, 8.1, 0, 14.5, 4.0), AFTER, r=0.3, seed=2, gap=0.2)
    c.text((3.2, 4.4), "before")
    c.text((11.3, 4.4), "after")
    c.arrow((6.65, 2.0), (7.85, 2.0), width=1.2)
