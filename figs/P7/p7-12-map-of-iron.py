"""P7, Chapter 12, fig:pou-map-of-iron. Iron, its two ions and its two oxides, with the lines of water."""

from _p7 import page
from _p7_12 import WATER, S, countries, draw, form, paper, say, water

from chb.figlib import FULL, figure


@figure("p7-12-map-of-iron", size=(FULL, 3.6), kind="graph",
        alt="The map of iron. Lowest field, below -0.586 volts and falling from pH 8.45 on: iron, safe. Middle left: Fe2+, dissolves. Top left corner: Fe3+, dissolves. A narrow wedge from "
            "pH 6.75 on: Fe3O4, skin. The large field above it: Fe2O3, skin. Two dashed lines for water, from 1.23 and 0 volts.")
def iron(c):
    page(c, FULL, 3.6)
    f = paper(c, (1.5, 1.2, 12.9, 8.2))
    countries(c, f)
    draw(c, f)
    water(c, f)
    form(c, f(3.2, 0.1), r"$\mathbf{Fe^{2+}}$: dissolves")
    form(c, f(0.68, 0.95), r"$\mathbf{Fe^{3+}}$")
    form(c, f(9.3, 0.25), r"$\mathbf{Fe_2O_3}$: skin")
    form(c, f(11.6, -0.58), r"$\mathbf{Fe_3O_4}$")
    form(c, f(5, -0.82), r"$\mathbf{Fe}$: safe")
    say(c, f(3.0, 1.229 - 3 * S + 0.02), "water and oxygen", pos="above right", gap=1, color=WATER)
    say(c, f(0.2, -0.36), "water and hydrogen", pos="right", gap=1, color=WATER)
