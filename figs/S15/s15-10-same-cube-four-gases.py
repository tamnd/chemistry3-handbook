"""S15, Chapter 10, fig:lit-same-cube-four-gases. Four gases, one volume, four masses."""

from _s15 import page
from _s15_10 import F, MASS, gas_cube, words

from chb.figlib import FULL, figure

assert round(MASS["CO2"] / MASS["H2"]) == 22


@figure("s15-10-same-cube-four-gases", size=(FULL, 2.0), kind="particles",
        alt="Four equal cubes with six molecules in each. Hydrogen 2.016 g, methane 16.04 g, oxygen 32.00 g, carbon dioxide 44.01 g. Each cube is 24.8 L and has one mole.")
def draw(c):
    page(c, FULL, 2.0)
    for k, g in enumerate(("H2", "CH4", "O2", "CO2")):
        x = 0.25 + 3.3 * k
        gas_cube(c, x, 1.25, 2.5, {g: 6}, seed=4 + k, r=0.17, gap=0.12)
        words(c, x + 1.25, 0.85, [f"1 mol of {F[g]}", f"{MASS[g]:.4g} g" if g != "O2" else "32.00 g"])
