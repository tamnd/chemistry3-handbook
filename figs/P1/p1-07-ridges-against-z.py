"""P1, Chapter 7, fig:per-ridges-against-z. The depth of each subshell against the number of the element, on a log axis."""

import math

from _p1_07 import LEVELS, RIDGE

from chb.figlib import FULL, figure
from chb.figlib import elements as el
from chb.figlib import physics as ph


@figure("p1-07-ridges-against-z", size=(FULL, 3.3), kind="graph",
        alt="The depth in eV against the atomic number from 1 to 18, on a log axis, with one line for each of 1s, 2s, 2p, 3s "
            "and 3p. All lines climb. Between 1s and 2s there is a wide empty space. The line of 2p has a small dip at "
            "oxygen, and the line of 3p a small dip at sulfur. Full dots are free atoms and gases, open dots are solids.")
def ridges(c):
    f = ph.Frame(c, (0, 18.5), (0.5, 3.7), box=(0, 0, 11, 6.3))
    f.axes("Z", r"E_\mathrm{level}", "", "eV", xticks=range(1, 19), yticks=[math.log10(t) for t in (5, 10, 20, 50, 100, 200, 500, 1000, 2000)],
           yticklabels=["5", "10", "20", "50", "100", "200", "500", "1000", "2000"], grid=False, xticklabels=[str(k) if k % 2 or k == 18 else "" for k in range(1, 19)])
    gas = {"N", "O", "F", "Ne", "Cl", "Ar"}
    for name, colour in RIDGE.items():
        rows = [(el.element(s).number, r[name][0], r[name][1] == "a" or s in gas) for s, r in LEVELS.items() if name in r]
        f.curve(([z for z, _, _ in rows], [math.log10(e) for _, e, _ in rows]), color=colour, width=1.0)
        for z, e, free in rows:
            c.point(f(z, math.log10(e)), color=colour, hollow=not free, r=2.0)
        z, e, _ = rows[-1]
        c.label(f(z + 0.15, math.log10(e) + {"2s": 0.04, "2p": -0.05}.get(name, 0)), rf"\mathrm{{{name}}}", pos="right", color=colour, gap=3)
    assert LEVELS["O"]["2p"][0] < LEVELS["N"]["2p"][0] and LEVELS["S"]["3p"][0] < LEVELS["P"]["3p"][0]
    c.view(-1.1, 12.0, -0.6, 7.0)
