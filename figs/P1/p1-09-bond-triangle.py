"""P1, Chapter 9, fig:bon-bond-triangle. Thirty substances in the triangle of bonding."""

from _p1_09 import METAL, in_triangle, region, triangle

from chb.figlib import FULL, figure

HIGH = 0.72
# The two elements, the name on the page (as mathematics), if the solid is a metal, and the side of the name.
POINTS = (("Cs", "Cs", "Cs", 1, "left"), ("Na", "Na", "Na", 1, "below"), ("Mg", "Mg", "Mg", 1, "below"), ("Al", "Al", "Al", 1, "below"),
          ("Fe", "Fe", "Fe", 1, "above"), ("Cu", "Cu", "Cu", 1, "above"), ("Si", "Si", "Si", 0, "above"), ("C", "C", "C", 0, "below"),
          ("P", "P", "P_4", 0, "above"), ("S", "S", "S_8", 0, "below"), ("I", "I", "I_2", 0, "above"), ("Cl", "Cl", "Cl_2", 0, "above"),
          ("F", "F", "F_2", 0, "above"), ("Cs", "F", "CsF", 0, "left"), ("Li", "F", "LiF", 0, "right"), ("Na", "Cl", "NaCl", 0, "right"),
          ("K", "Br", "KBr", 0, "below"), ("Mg", "O", "MgO", 0, "right"), ("Ca", "F", "CaF_2", 0, "right"), ("Al", "O", "Al_2O_3", 0, "right"),
          ("Zn", "S", "ZnS", 0, "right"), ("Ga", "As", "GaAs", 0, "above"), ("Si", "C", "SiC", 0, "right"), ("Si", "O", "SiO_2", 0, "right"),
          ("Mg", "Si", "Mg_2Si", 0, "left"), ("Cs", "Au", "CsAu", 0, "left"), ("C", "O", "CO_2", 0, "right"), ("C", "F", "CF_4", 0, "right"),
          ("C", "Cl", "CCl_4", 0, "right"), ("B", "N", "BN", 0, "right"))
assert len(POINTS) == 30
# Three of them stand in a corner that does not fit, and the text names them. No metal stands outside its corner.
assert [n for a, b, n, metal, _ in POINTS if (region(a, b) == "metal") != bool(metal)] == ["Si", "Mg_2Si", "CsAu"]


@figure("p1-09-bond-triangle", size=(FULL, 3.6), kind="map",
        alt="A triangle. To the right, the mean of the two electronegativities from 0.8 to 3.8. Up, their difference from 0 "
            "to 3. The corner at the lower left has the metals caesium, sodium, magnesium, iron, copper and aluminium. "
            "The corner at the lower right has iodine, chlorine and fluorine, and above them carbon dioxide and quartz. "
            "At the top is caesium fluoride, with lithium fluoride, sodium chloride and magnesium oxide below it. Two "
            "dashed lines part the corners. Silicon, Mg2Si and CsAu are open circles in the corner of the metals.")
def bond_triangle(c):
    c.aspect = "auto"
    c.view(0.25, 4.0, -0.6 * HIGH, 3.4 * HIGH)
    at = triangle(c, high=HIGH)
    for a, b, name, metal, side in POINTS:
        p = at(*in_triangle(a, b))
        c.point(p, r=2.4, color=METAL if metal else "ink", hollow=not metal)
        c.label(p, f"\\mathrm{{{name}}}", pos=side, gap=4, size="footnotesize")
    c.label((0.55, 3.13 * HIGH), "\\Delta\\chi", pos="above")
    c.text((2.27, -0.46 * HIGH), "mean electronegativity")
