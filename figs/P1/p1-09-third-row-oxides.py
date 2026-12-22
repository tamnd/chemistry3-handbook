"""P1, Chapter 9, fig:bon-third-row-oxides. The oxides of the third row walk down one edge of the triangle."""

from _p1_09 import CHI, IONS_BELOW, MARK, in_triangle, triangle

from chb.figlib import FULL, figure

HIGH = 0.62
ROW = (("Na", "Na_2O"), ("Mg", "MgO"), ("Al", "Al_2O_3"), ("Si", "SiO_2"), ("P", "P_4O_{10}"), ("S", "SO_3"), ("Cl", "Cl_2O_7"))
assert [CHI[a] < IONS_BELOW for a, _ in ROW] == [True, True, False, False, False, False, False]
assert CHI["Al"] == IONS_BELOW                 # the oxide of aluminium stands on the line


@figure("p1-09-third-row-oxides", size=(FULL, 2.9), kind="map",
        alt="The triangle of bonding with seven points on a straight line that ends at oxygen on the base. From the top "
            "down: sodium oxide and magnesium oxide in the ionic region, aluminium oxide on the dashed border, and "
            "the oxides of silicon, phosphorus, sulfur and chlorine in the covalent region.")
def third_row_oxides(c):
    c.aspect = "auto"
    c.view(0.25, 4.0, -0.6 * HIGH, 3.4 * HIGH)
    at = triangle(c, high=HIGH)
    c.path([at(*in_triangle("Na", "O")), at(CHI["O"], 0)], color=MARK, width=1.0)
    for a, name in ROW:
        p = at(*in_triangle(a, "O"))
        c.point(p, r=2.4, color=MARK)
        c.label(p, f"\\mathrm{{{name}}}", pos="right", gap=4, size="footnotesize")
    c.point(at(CHI["O"], 0), r=2.4, hollow=True)
    c.label(at(CHI["O"], 0), "\\mathrm{O}_2", pos="below", gap=3, size="footnotesize")
    c.label((0.55, 3.13 * HIGH), "\\Delta\\chi", pos="above")
    c.text((2.27, -0.46 * HIGH), "mean electronegativity")
