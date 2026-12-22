"""P1, Chapter 2, fig:mol-is-it-a-four. Two analyses of one substance, and the factor that makes the hydrogen whole."""

from _p1_02 import ATOM, EURO1, JUICE, MARK, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

GLAND = {"C": 40.7, "H": 4.8, "O": 54.5}               # percent of the mass, szentgyorgyi1928
OFF = 0.4                                              # percent of the sample


def ratio(parts, more=0.0):
    """Atoms of hydrogen for each atom of carbon."""
    return ((parts["H"] + more) / ATOM["H"]) / (parts["C"] / ATOM["C"])


assert [round(k * ratio(JUICE), 2) for k in (1, 2, 3)] == [1.31, 2.62, 3.93]
assert [round(k * ratio(GLAND), 1) for k in (1, 3, 5)] == [1.4, 4.2, 7.0]


@figure("p1-02-is-it-a-four", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="A graph of the number of hydrogen atoms against the number of carbon atoms, from 1 to 6. Horizontal lines are the "
            "whole numbers. For each number of carbon atoms stand two points with bars. At three carbon atoms the bars of "
            "both analyses cover the line of 4. At five the one from the glands lies on 7, and the bar of the one from "
            "orange juice reaches it too.")
def is_it_a_four(c):
    f = ph.Frame(c, (0.5, 6.6), (0, 9.6))
    for y in range(1, 10):
        c.path([f(0.5, y), f(6.5, y)], color="muted" if y in (4, 7) else "light", width=0.8 if y in (4, 7) else 0.6)
    f.axes("n(\\mathrm{C})", "n(\\mathrm{H})", "", "", xticks=range(1, 7), yticks=range(0, 10), grid=False, over=(0.1, 0.5))
    for parts, colour, side in ((JUICE, EURO1, -0.09), (GLAND, MARK, 0.09)):
        for k in range(1, 7):
            lo, y, hi = (k * ratio(parts, m) for m in (-OFF, 0, OFF))
            c.segment(f(k + side, lo), f(k + side, hi), color=tint(colour, 0.35), width=3.0)
            c.point(f(k + side, y), r=2.3, color=colour)
    c.text(f(0.75, 8.5), "from orange juice", pos="right", color=EURO1)
    c.text(f(0.75, 7.6), "from glands", pos="right", color=MARK)
