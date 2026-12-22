"""P1, Chapter 8, fig:pul-one-electron-earlier. The price of the loosest electron against the number of electrons, for atoms
and for ions with one electron too many."""

from _p1_08 import FIRST, LEFT, PUSH, ROW
from _p1_08_take import TAKES

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ION = {i + 2: (s, TAKES[s]) for i, s in enumerate(ROW[:18])}      # Z electrons in the atom, Z + 1 in the ion
assert ION[10][0] == "F" and ION[18][0] == "Cl" and ION[8] == ("N", 0) and ION[5] == ("Be", 0)


@figure("p1-08-one-electron-earlier", size=(FULL, 3.4), kind="graph",
        alt="Two graphs above each other with one axis, the number of electrons from 1 to 19. Above, the first ionization "
            "energies of the atoms, with peaks at 2, 10 and 18 electrons. Below, the electron affinities, each drawn at the "
            "number of electrons that the negative ion has. The peaks stand at the same places: the hydride ion at 2, the "
            "fluoride ion at 10 and the chloride ion at 18. Where the upper graph has its steps down, at 5 and 8, the lower "
            "one falls to zero, for beryllium and nitrogen.")
def earlier(c):
    up = ph.Frame(c, (0, 20), (0, 25), box=(0, 3.4, 11.4, 6.6))
    up.axes("", r"\text{price}", "", "eV", xticks=(), yticks=(0, 10, 20), grid=False)
    low = ph.Frame(c, (0, 20), (0, 4), box=(0, 0, 11.4, 2.6))
    low.axes(r"\text{electrons}", r"\text{price}", "", "eV", xticks=range(1, 20), yticks=(0, 2, 4), grid=False)
    for n in (2, 10, 18):
        for f, y in ((low, 3.6), (up, FIRST[ROW[n - 1]])):
            c.path([f(n, 0), f(n, y)], color="muted", width=0.6, dash="dashed")
    up.curve((list(range(1, 20)), [FIRST[s] for s in ROW[:19]]), color=LEFT, width=1.1)
    low.curve((sorted(ION), [ION[n][1] for n in sorted(ION)]), color=PUSH, width=1.1)
    for n in range(1, 20):
        c.point(up(n, FIRST[ROW[n - 1]]), color=LEFT, r=1.9)
        if n in ION:
            c.point(low(n, ION[n][1]), color=PUSH, r=1.9)
    for n, s in ((2, "He"), (10, "Ne"), (18, "Ar")):
        c.label(up(n, FIRST[s]), rf"\mathrm{{{s}}}", pos="right", gap=4, color=LEFT)
        c.label(low(n, ION[n][1]), rf"\mathrm{{{ION[n][0]}}}^{{-}}", pos="right", gap=4, color=PUSH)
    c.text(up(5.4, 21), "atoms", pos="center", color=LEFT)
    c.text(low(5.9, 3.0), "negative ions", pos="center", color=PUSH)
