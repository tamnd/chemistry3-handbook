"""S15, Chapter 8, fig:yld-two-ways-to-iron. Iron ore and two gases: where each atom goes. The moving twin is interactive/two-ways-to-iron."""

from _s15 import MARK, STRUT, page
from _s15_06 import eq, group
from _s15_08 import MADE, OTHER, UNITS

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

for gas, out in (("CO", "CO2"), ("H2", "H2O")):
    pt.conserved({"Fe2O3": 1, gas: 3}, {"Fe": 2, out: 3})
    assert sum(pt.total({"Fe2O3": 1, gas: 3})[0].values()) == 11


@figure("s15-08-two-ways-to-iron", size=(FULL, 2.55), kind="particles",
        alt="Two rows. Upper row: Fe2O3 and three molecules of CO give two atoms of iron in the metal and three molecules of CO2 in the gas. Lower row: Fe2O3 and three molecules of H2 give the same two atoms of iron and three molecules of water. "
            "Eleven atoms stand on the left in each row.")
def f(c):
    page(c, FULL, 2.55)
    c.text((3.3, 6.1), STRUT + "eleven atoms at the start")
    c.text((8.4, 6.1), STRUT + "in the metal", color=MADE)
    c.text((11.5, 6.1), STRUT + "in the gas", color=OTHER)
    for y, gas, out, line in ((4.45, "CO", "CO2", "Fe2O3 + 3 CO -> 2 Fe + 3 CO2"), (1.45, "H2", "H2O", "Fe2O3 + 3 H2 -> 2 Fe + 3 H2O")):
        pt.molecule(c, (1.75, y), "Fe2O3", r=0.33, shapes=UNITS)
        c.label((3.75, y), "+", pos="center", size="Large")
        group(c, 5.0, y, gas, 3, r=0.27, dy=0.72)
        c.arrow((6.1, y), (7.2, y), color=MARK, width=1.5)
        c.rounded_rect(7.35, y - 1.05, 9.45, y + 1.35, 0.12, color=MADE, width=1.2)
        group(c, 8.4, y + 0.3, "Fe", 2, r=0.33, cols=2)
        c.rounded_rect(9.75, y - 1.05, 13.2, y + 1.35, 0.12, color=OTHER, width=1.2)
        group(c, 11.5, y + 0.3, out, 3, r=0.25, cols=2, dy=0.72)
        c.text((8.4, y - 0.7), "2 Fe")
        c.label((11.5, y - 0.7), "3\\," + pt.tex(out), pos="center")
        c.label((3.3, y - 1.3), eq(line), pos="center", box=(5.6, 0.4))
