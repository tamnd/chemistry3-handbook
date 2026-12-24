"""P7, Chapter 5, fig:nst-formal-shift. How far a cloud moves two formal potentials."""

from _p7 import page
from _p7_05 import G, graph, ln_gamma, say

from chb.figlib import FULL, figure


def shift(i, charges, a):
    """In mV: charges is the difference of the squares of the charges."""
    return G * charges * ln_gamma(i, 25, a) if i else 0.0


assert [round(shift(0.01, 5, a), 1) for a in (0, 0.5)] == [-15.1, -13.0] and round(shift(0.01, 1, 0.5), 1) == -2.6


@figure("p7-05-formal-shift", size=(FULL, 2.7), kind="graph",
        alt="The shift in millivolts against the ionic strength from 0 to 0.1. For the two irons it falls to -48 with the limiting law and to -32 with a size of 0.50 nanometres. For silver "
            "ions it falls to -10 and to -6.")
def formal(c):
    page(c, FULL, 2.7)
    f = graph(c, (0, 0.1), (-50, 0), (1.6, 1.3, 10.6, 6.0), (0, 0.02, 0.04, 0.06, 0.08, 0.1), (-50, -40, -30, -20, -10, 0), "ionic strength, mol/kg", "shift of the formal potential, mV")
    xs = [0.1 * (k / 100) ** 2 for k in range(101)]
    for n, ink in ((5, "accent"), (1, "ink")):
        for a, dash in ((0, "dashed"), (0.5, "solid")):
            f.curve((xs, [shift(x, n, a) for x in xs]), dash=dash, width=1.6, color=ink)
    c.text(f(0.1, -39.5), r"$\mathrm{Fe^{3+}/Fe^{2+}}$", pos="right", gap=6, color="accent")
    c.text(f(0.1, -8), r"$\mathrm{Ag^+/Ag}$", pos="right", gap=6)
