"""P7, Chapter 4, fig:lay-problem-charge-curve. The charge of the cloud in 0.001 mol/L for a problem."""

from _p7 import page
from _p7_04 import charge, names

from chb.figlib import figure
from chb.figlib import physics as ph

W = 4.24
CONC = 0.001


@figure("p7-04-problem-charge-curve", size=(W, 2.5), kind="graph",
        alt="The charge in microcoulombs for each square centimetre against the potential of a wall from -150 to 150 millivolts. The curve is nearly straight between -50 and 50 "
            "and then bends upwards at the right and downwards at the left, to 3.5 and -3.5 at the ends.")
def problem(c):
    page(c, W, 2.5)
    f = ph.Frame(c, (-0.15, 0.15), (-4, 4), box=(1.4, 1.2, 9.9, 5.5))
    f.axes("", "", "", "", xticks=(-0.15, -0.1, -0.05, 0, 0.05, 0.1, 0.15), xticklabels=["-150", "-100", "-50", "0", "50", "100", "150"],
           yticks=(-4, -3, -2, -1, 0, 1, 2, 3, 4), over=0.15)
    names(c, f, "potential of the wall, mV", "charge, µC/cm²")
    c.segment(f(-0.15, 0), f(0.15, 0), width=0.7)
    c.segment(f(0, -4), f(0, 4), width=0.7)
    xs = [-0.15 + 0.003 * k for k in range(101)]
    f.curve((xs, [charge(CONC, x) for x in xs]), width=1.8)
