"""P3, Chapter 12, fig:ext-check-write-k. Five reactions and five expressions, two of them wrong."""

from _p3_12 import grid, page

from chb.figlib import FULL, figure

COLOURS = "real"
ROWS = (("1", "$\\mathrm{CaCO_3(s) \\rightleftharpoons CaO(s) + CO_2(g)}$", "$K = p(\\mathrm{CO_2})$"),
        ("2", "$\\mathrm{3Fe(s) + 4H_2O(g) \\rightleftharpoons Fe_3O_4(s) + 4H_2(g)}$", "$K = p(\\mathrm{H_2})^4 / p(\\mathrm{H_2O})^4$"),
        ("3", "$\\mathrm{H_2O(l) \\rightleftharpoons H_2O(g)}$", "$K = p(\\mathrm{H_2O}) / [\\mathrm{H_2O(l)}]$"),
        ("4", "$\\mathrm{C(s) + CO_2(g) \\rightleftharpoons 2CO(g)}$", "$K = 2\\,p(\\mathrm{CO}) / p(\\mathrm{CO_2})$"),
        ("5", "$\\mathrm{AgCl(s) \\rightleftharpoons Ag^+(aq) + Cl^-(aq)}$", "$K = [\\mathrm{Ag^+}]\\,[\\mathrm{Cl^-}]$"))


@figure("p3-12-check-write-k", size=(FULL, 2.0), kind="drawing",
        alt="Five rows. One: calcium carbonate gives calcium oxide and carbon dioxide, K is the pressure of carbon dioxide. Two: iron and steam "
            "give iron oxide and hydrogen, K is the fourth power of the hydrogen pressure over that of steam. Three: water evaporates, K is the vapour "
            "pressure over the concentration of liquid water. Four: carbon and carbon dioxide give two carbon monoxide, K is two times the pressure of "
            "carbon monoxide over that of carbon dioxide. Five: silver chloride dissolves, K is the product of the two concentrations.")
def write_k(c):
    page(c, FULL, 2.0)
    grid(c, 0.4, 4.85, (0.8, 7.0, 4.8), ROWS, row=0.9, colours={0: "mutedtext"}, align=["center", "left", "left"])
