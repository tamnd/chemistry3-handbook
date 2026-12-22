"""P1, Chapter 8, fig:pul-problem-three-saws. Three drawings of the first ionization energies of the third row; one fits."""

from _p1_08 import FIRST, LEFT

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROW3 = ("Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar")
TRUE = [FIRST[s] for s in ROW3]
SMOOTH = [5.1 + 10.7 * i / 7 for i in range(8)]                       # made up: a climb with no step
SHIFTED = [5.1, 6.6, 8.6, 7.4, 9.4, 11.8, 10.6, 15.8]                 # made up: the steps one place too late
assert TRUE[2] < TRUE[1] and TRUE[5] < TRUE[4]


@figure("p1-08-problem-three-saws", size=(FULL, 2.3), kind="graph",
        alt="Three graphs of the price of the first electron from sodium to argon, a, b and c. All begin at 5 and end at 16 "
            "electronvolts. In a the line climbs without a step. In b it steps down from magnesium to aluminium and a little "
            "from phosphorus to sulfur. In c it steps down from aluminium to silicon and from sulfur to chlorine.")
def three_saws(c):
    for k, (name, ys) in enumerate((("a", SMOOTH), ("b", TRUE), ("c", SHIFTED))):
        f = ph.Frame(c, (0.4, 8.6), (0, 18), box=(4.7 * k, 0, 4.7 * k + 3.8, 3.8))
        f.axes("", r"E_\mathrm{i}" if k == 0 else "", "", "eV" if k == 0 else "", xticks=range(1, 9), yticks=(0, 5, 10, 15), grid=False,
               xticklabels=[rf"\smash[b]{{\mathrm{{{s}}}}}" for s in ROW3])
        f.curve((list(range(1, 9)), ys), color=LEFT, width=1.1)
        for x, y in enumerate(ys, 1):
            c.point(f(x, y), color=LEFT, r=1.9)
        c.text(f(1.2, 15.2), name, pos="center", size="large")
