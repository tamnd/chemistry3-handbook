"""P7, Chapter 4, fig:lay-series-dial. The hard layer and the cloud in a row against the voltage."""

from _p7 import STRUT, page
from _p7_04 import HARD, both, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LINES = ((0.1, "solid", "0.1 mol/L"), (0.01, "dashed", "0.01"), (0.001, "dash dot", "0.001"), (0.0001, "dotted", "0.0001"))


@figure("p7-04-series-dial", size=(FULL, 2.8), kind="graph",
        alt="The capacitance of both layers in a row from -400 to 400 millivolts. A straight line at 20 microfarads for each square centimetre is the ceiling. Under "
            "it are four curves with a dip at zero: down to 15.7, 10.7, 5.3 and 2.0 for 0.1, 0.01, 0.001 and 0.0001 moles in a litre. At the ends all "
            "four come near 17.")
def dial(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (-0.4, 0.4), (0, 24), box=(1.5, 1.25, 11.4, 6.2))
    f.axes("", "", "", "", xticks=(-0.4, -0.2, 0, 0.2, 0.4), xticklabels=["-400", "-200", "0", "200", "400"], yticks=(0, 5, 10, 15, 20), over=0.15)
    names(c, f, "voltage across the border, mV", "both in a row, µF/cm²")
    c.segment(f(-0.4, HARD), f(0.4, HARD), width=1.6)
    c.text(f(0.41, HARD), STRUT + "hard layer", pos="right", gap=1)
    xs = [-0.4 + 0.004 * j for j in range(201)]
    for k, (conc, dash, words) in enumerate(LINES):
        f.curve((xs, [both(conc, x) for x in xs]), dash=dash, color="accent" if k == 0 else "ink", width=1.6 if k == 0 else 1.2)
        c.text(f(0, both(conc)) + (0, 0.03), STRUT + words, pos="above", gap=2, color="accent" if k == 0 else "ink")
