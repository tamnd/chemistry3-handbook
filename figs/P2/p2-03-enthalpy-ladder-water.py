"""P2, Chapter 3, fig:hea-ladder-water. Hydrogen and oxygen, steam and water on one ladder of enthalpy, to scale."""

from _p2_03 import DH_LIQUID, DH_VAPOUR, HEAT_OUT, step

from chb.figlib import WIDE, figure

UNIT = 60.0              # kJ/mol for one centimetre of the drawing


@figure("p2-03-enthalpy-ladder-water", size=(WIDE, 2.9), kind="energy-profile",
        alt="A ladder of enthalpy with three levels, to scale. Hydrogen and half an oxygen are at the top. Steam lies 241.82 "
            "kilojoules for each mole lower, and liquid water 285.83 lower. The step from steam to liquid water is 44.01.")
def enthalpy_ladder_water(c):
    top, steam, water = 0.0, DH_VAPOUR / UNIT, DH_LIQUID / UNIT
    step(c, 0, 9.4, top, r"\mathrm{H_2(g) + \frac{1}{2}\,O_2(g)}")
    step(c, 0.4, 4.6, steam, r"\mathrm{H_2O(g)}", pos="above right")
    step(c, 4.9, 9.4, water, r"\mathrm{H_2O(l)}", pos="below")
    c.helper((4.6, steam), (9.4, steam))
    for x, y0, y1, pos in ((1.3, top, steam, "right"), (6.0, top, water, "right"), (8.6, steam, water, "right")):
        c.arrow((x, y0), (x, y1), color=HEAT_OUT, width=1.2)
        c.label((x + 0.1, y0 - (0.5 if x < 8 else 0.42) * (y0 - y1)), rf"{(y1 - y0) * UNIT:.2f}", pos=pos, color=HEAT_OUT)
    c.arrow((-0.5, water), (-0.5, top + 0.5), width=0.9)
    c.label((-0.5, top + 0.5), r"H\ (\mathrm{kJ/mol})", pos="above")
