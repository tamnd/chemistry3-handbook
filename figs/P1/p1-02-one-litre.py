"""P1, Chapter 2, fig:mol-one-litre. One litre of six gases: masses that differ, and amounts that do not."""

from _p1_02 import GAS, GAS_MASS, MARK

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

ROW, WIDTH = 0.78, 4.1
MASS = {g: GAS_MASS[g] / v for g, v in GAS.items()}            # g in one litre
AMOUNT = {g: 1 / v for g, v in GAS.items()}                    # mol in one litre
assert round(MASS["H2"], 4) == 0.0813 and round(MASS["CO2"], 3) == 1.784 and round(MASS["CO2"] / MASS["H2"]) == 22
assert all(0.0403 <= round(n, 4) <= 0.0405 for n in AMOUNT.values())


@figure("p1-02-one-litre", size=(FULL, 2.5), kind="graph",
        alt="Two rows of bars for one litre of six gases. The masses are 0.081 g for hydrogen, 0.161 g for helium, 0.648 "
            "g for methane, 1.130 g for nitrogen, 1.292 g for oxygen and 1.784 g for carbon dioxide. The amounts are "
            "all between 0.0403 and 0.0405 mol, and their bars have one length.")
def one_litre(c):
    c.text((0.0, 0.95), "mass of one litre", pos="right", gap=0)
    c.text((7.0, 0.95), "amount in one litre", pos="right", gap=0)
    for k, g in enumerate(GAS):
        y = -k * ROW
        c.label((-0.75, y), ch.tex(g), pos="center")
        for x, value, most, words, colour in ((0, MASS[g], MASS["CO2"], f"{MASS[g]:.3f} g", tint("ink", 0.55)),
                                              (7.0, AMOUNT[g], AMOUNT["CO2"], f"{AMOUNT[g]:.4f} mol", tint(MARK, 0.45))):
            wide = WIDTH * value / most * (1 if x == 0 else 0.86)
            c.polygon([(x, y - 0.24), (x + wide, y - 0.24), (x + wide, y + 0.24), (x, y + 0.24)], fill=colour, width=0.7)
            c.text((x + wide + 0.12, y), words, pos="right", gap=0)
    for x in (0, 7.0):
        c.segment((x, 0.45), (x, -5 * ROW - 0.45), width=0.9)
