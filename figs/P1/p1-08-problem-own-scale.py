"""P1, Chapter 8, fig:pul-problem-own-scale. The electronegativity of Pauling against the sum of the two prices of an atom."""

from _p1_08 import FIRST, LEFT, ROW
from _p1_08_chi import PAULING
from _p1_08_take import TAKES

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SHOWN = [s for s in ROW if s in PAULING]
SUM = {s: FIRST[s] + TAKES[s] for s in SHOWN}                        # eV; an atom that takes nothing counts 0
assert len(SHOWN) == 17 and round(SUM["H"], 2) == 14.35 and round(SUM["F"], 2) == 20.82


@figure("p1-08-problem-own-scale", size=(FULL, 3.3), kind="graph",
        alt="Each point is one of 17 elements from hydrogen to calcium. To the right the ionization energy plus the electron "
            "affinity in electronvolts, upwards the electronegativity on the scale of Pauling. The points climb from sodium at "
            "5.7 and 0.93 to fluorine at 20.8 and 3.98, in a band. Hydrogen lies far below the band.")
def own_scale(c):
    f = ph.Frame(c, (0, 23), (0, 4.4), box=(0, 0, 10.6, 5.6))
    f.axes(r"E_\mathrm{i} + E_\mathrm{ea}", r"\chi\text{, Pauling}", "eV", "", xticks=range(0, 21, 5), yticks=range(5), grid=True)
    where = {"K": "left", "Na": "above left", "Li": "above", "Ca": "below right", "Al": "above right", "Mg": "below right", "B": "above left",
             "Be": "right", "Si": "right", "P": "below right", "S": "above left", "C": "below right", "O": "right", "N": "above left"}
    for s in SHOWN:
        c.point(f(SUM[s], PAULING[s]), color=LEFT, r=2.2)
        c.label(f(SUM[s], PAULING[s]), rf"\mathrm{{{s}}}", pos=where.get(s, "right"), gap=3)
