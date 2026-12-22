"""P1, Chapter 13, fig:gas-same-box-other-gas. One litre of three gases: one number of molecules, three masses."""

from _p1_13_law import MOLAR_LITRES

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

MASS = {"He": 4.0026, "N2": 28.014, "CO2": 44.009}      # g/mol
NAMES = {"He": "helium", "N2": "nitrogen", "CO2": "carbon dioxide"}
COUNT = {s: 6.02214076e23 / MOLAR_LITRES[s] / 1e22 for s in MASS}
GRAMS = {s: MASS[s] / MOLAR_LITRES[s] for s in MASS}
assert [round(v, 2) for v in COUNT.values()] == [2.43, 2.43, 2.44]
assert [round(v, 2) for v in GRAMS.values()] == [0.16, 1.13, 1.78]


@figure("p1-13-same-box-other-gas", size=(FULL, 2.5), kind="particles",
        alt="Three boxes of one litre with 12 molecules each: helium, nitrogen and carbon dioxide. Under them stand the "
            "real numbers, 2.43, 2.43 and 2.44 times ten to the 22 molecules, and the masses, 0.16, 1.13 and 1.78 "
            "grams.")
def same_box_other_gas(c):
    for i, s in enumerate(MASS):
        x = 10.2 * i
        ch.fill(c, ch.box(c, x, 0, x + 8, 7), {s: 12}, r=0.42, seed=4 + i, show="none" if s == "He" else "mark")
        c.text((x + 4, 7.8), NAMES[s])
        c.label((x + 4, -1.0), rf"{COUNT[s]:.2f}\times10^{{22}}\ \mathrm{{molecules}}", pos="center")
        c.label((x + 4, -2.3), rf"{GRAMS[s]:.2f}\ \mathrm{{g}}", pos="center")
    ch.not_to_scale(c, (14.2, -3.6))
