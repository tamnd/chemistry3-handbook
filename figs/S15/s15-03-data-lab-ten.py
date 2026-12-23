"""S15, Chapter 3, fig:tbl-data-lab-ten. Empty axes for the ten substances of the data lab."""

from _s15 import page

from chb.figlib import FULL, figure

X, Y = lambda v: 1.5 + 0.235 * v, lambda m: 1.2 + 0.0285 * m      # cm on the page for mL and for g


def frame(c):
    """The axes with their grid: gram up, millilitre to the right."""
    for v in range(0, 46, 5):
        c.segment((X(v), Y(0)), (X(v), Y(210)), color="light", width=0.5)
        c.text((X(v), Y(0) - 0.12), str(v), pos="below", gap=1)
    for m in range(0, 211, 30):
        c.segment((X(0), Y(m)), (X(45), Y(m)), color="light", width=0.5)
        c.text((X(0) - 0.1, Y(m)), str(m), pos="left", gap=1)
    c.arrow((X(0), Y(0)), (X(46.5), Y(0)), width=1.0)
    c.arrow((X(0), Y(0)), (X(0), Y(218)), width=1.0)
    c.text((X(22.5), 0.25), "volume of one mole, mL")
    c.text((X(0) - 0.1, Y(226)), "mass of one mole, g", pos="right")


@figure("s15-03-data-lab-ten", size=(FULL, 3.3), kind="graph",
        alt="Empty axes with a grid. To the right the volume of one mole from 0 to 45 mL, up the mass of one mole from 0 to 210 g.")
def f(c):
    page(c, FULL, 3.3)
    frame(c)
