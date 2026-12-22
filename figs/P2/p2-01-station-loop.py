"""P2, Chapter 1, fig:eqp-station-loop. Two breaths of oxygen on the Space Station: only one of them comes back."""

from _p2_01 import OXYGEN, WATER

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

# two O2 are breathed in, two CO2 breathed out; the oxygen came from water, and its hydrogen is all there is
SPLIT = ({"H2O": 4}, {"H2": 4, "O2": 2})
SABATIER = ({"CO2": 1, "H2": 4}, {"CH4": 1, "H2O": 2})
for left, right in (SPLIT, SABATIER):
    ch.conserved(left, right)
START = {"CO2": 2, "H2": 4}
END = ch.react(START, *SABATIER)
assert END == {"CO2": 1, "CH4": 1, "H2O": 2}
assert ch.atoms_of("H2O")["O"] * 2 / (ch.atoms_of("O2")["O"] * 2) == 0.5       # oxygen that comes back, of two O2
ALT = ("Two boxes. The first has 2 carbon dioxide and 4 hydrogen molecules. After the arrow the second has 2 water, 1 "
       "methane and 1 carbon dioxide. Water goes back to be split. Methane and carbon dioxide are lost.")


@figure("p2-01-station-loop", size=(FULL, 2.0), alt=ALT, kind="particles")
def station_loop(c):
    r, w, h, d = 0.3, 4.3, 2.6, 6.6
    ch.fill(c, ch.box(c, 0, 0, w, h), START, r=r, seed=3, gap=0.2)
    c.label((w / 2, -0.4), ch.terms(START), pos="center")
    c.arrow((w + 0.25, h / 2), (d - 0.25, h / 2), width=1.2)
    c.text((w + (d - w) / 2, h / 2 + 0.4), "reactor")
    ch.fill(c, ch.box(c, d, 0, d + 2.6, h), {"H2O": 2}, r=r, seed=5, gap=0.3)
    ch.fill(c, ch.box(c, d + 3.4, 0, d + 6.4, h), {"CH4": 1, "CO2": 1}, r=r, seed=2, gap=0.3)
    c.label((d + 1.3, -0.4), ch.terms({"H2O": 2}), pos="center")
    c.label((d + 4.9, -0.4), ch.terms({"CH4": 1, "CO2": 1}), pos="center")
    c.text((d + 1.3, h + 0.3), "back to oxygen", color=WATER)
    c.text((d + 4.9, h + 0.3), "lost", color=OXYGEN)
