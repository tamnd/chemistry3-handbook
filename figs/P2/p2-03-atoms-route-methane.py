"""P2, Chapter 3, fig:hea-atoms-route. Methane burns, with single atoms as the station in the middle, to scale.
The moving figure is interactive/atoms-route-methane."""

from _p2_03 import HEAT_IN, HEAT_OUT, step
from _p2_03_atoms import CH4, CO2, DOWN, H2O, O2, UP

from chb.figlib import FULL, figure

UNIT = 510.0             # kJ/mol for one centimetre of the drawing


@figure("p2-03-atoms-route-methane", size=(FULL, 3.5), kind="energy-profile",
        alt="A ladder of enthalpy, to scale. Methane and two oxygen molecules stand at the start. The way up to one carbon, "
            "four hydrogen and four oxygen atoms has two parts, 1663.37 for methane and 996.68 for oxygen. The way down has "
            "two parts, 1608.53 for carbon dioxide and 1853.86 for two water molecules. The end is lower than the start by "
            "802.34 kilojoules for each mole.")
def atoms_route_methane(c):
    top, end = UP / UNIT, (UP - DOWN) / UNIT
    step(c, 0, 4.4, 0, r"\mathrm{CH_4(g) + 2\,O_2(g)}", pos="below")
    step(c, 1.9, 11.3, top, r"\mathrm{C(g) + 4\,H(g) + 4\,O(g)}")
    step(c, 8.8, 13.2, end, r"\mathrm{CO_2(g) + 2\,H_2O(g)}", pos="below")
    for x, side, colour, sign, parts in (
            (3.1, "right", HEAT_IN, "+", ((0, CH4, "for the methane"), (CH4, 2 * O2, "for the oxygen"))),
            (10.1, "left", HEAT_OUT, "-", ((UP, -CO2, "from the carbon dioxide"), (UP - CO2, -2 * H2O, "from the water")))):
        s = 1 if side == "right" else -1
        for start, change, words in parts:
            a, b = start / UNIT, (start + change) / UNIT
            mid = a + (0.36 if b < 0 else 0.5) * (b - a)         # above the dashed line of the start
            c.arrow((x, a), (x, b), color=colour, width=2.0)
            c.label((x + 0.18 * s, mid + 0.2), f"{sign}{abs(change):.2f}", pos=side, color=colour, gap=1)
            c.text((x + 0.18 * s, mid - 0.27), words, pos=side, gap=1, size="footnotesize")
        c.segment((x - 0.25, parts[1][0] / UNIT), (x + 0.25, parts[1][0] / UNIT), width=0.6, color="muted")
    c.helper((4.4, 0), (13.2, 0))
    c.arrow((12.4, 0), (12.4, end), color=HEAT_OUT, width=1.6)
    c.label((12.55, end / 2), f"{UP - DOWN:.2f}", pos="right", color=HEAT_OUT, gap=1)
    c.arrow((-0.5, end), (-0.5, top), width=0.9)
    c.label((-0.5, top), r"H\ (\mathrm{kJ/mol})", pos="above")
