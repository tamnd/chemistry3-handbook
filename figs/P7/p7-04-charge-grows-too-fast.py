"""P7, Chapter 4, fig:lay-charge-grows-too-fast. The charge of the cloud of points against the voltage of the wall."""

from _p7 import STRUT, page
from _p7_04 import charge, names
from _p7_numbers import E_CHARGE

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ONE = E_CHARGE / 1e-18 * 100                                                # uC/cm^2, one charge on each square nanometre
assert round(ONE) == 16
TOP = 22.0
LINES = ((0.1, "solid", "0.1 mol/L"), (0.01, "dashed", "0.01"), (0.001, "dash dot", "0.001"))


@figure("p7-04-charge-grows-too-fast", size=(FULL, 2.8), kind="graph",
        alt="The charge in microcoulombs for each square centimetre against the voltage of the wall from -100 to 250 millivolts. Three curves go through zero, "
            "first as a straight line and then steeply upwards. They cross the grey line at 16 near 110, 170 and 220 millivolts, for 0.1, 0.01 "
            "and 0.001 moles in a litre.")
def grows(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (-0.1, 0.25), (-13, TOP), box=(1.5, 1.25, 11.6, 6.2))
    f.axes("", "", "", "", xticks=(-0.1, 0, 0.1, 0.2), xticklabels=["-100", "0", "100", "200"], yticks=(-10, 0, 10, 20), over=0.15)
    names(c, f, "voltage of the wall, mV", "charge of the wall, µC/cm²")
    c.segment(f(-0.1, 0), f(0.25, 0), width=0.7)
    c.segment(f(0, -13), f(0, TOP), width=0.7)
    c.segment(f(-0.1, ONE), f(0.25, ONE), color="muted", width=1.4)
    c.text(f(-0.1, ONE), STRUT + "one on each nm²", pos="above right", color="mutedtext", gap=1)
    for k, (conc, dash, words) in enumerate(LINES):
        xs = [-0.1 + 0.001 * j for j in range(351)]
        xs = [x for x in xs if charge(conc, x) <= TOP]
        f.curve((xs, [charge(conc, x) for x in xs]), dash=dash, color="accent" if k == 0 else "ink", width=1.6 if k == 0 else 1.2)
        c.text(f(xs[-1], TOP) + (0.1 if k else 0.0, -0.12), STRUT + words, pos="right", gap=1, color="accent" if k == 0 else "ink")
