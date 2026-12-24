"""S15, Chapter 5, fig:pct-burn-the-ribbon. Mass of the oxide against mass of the magnesium, for MgO and for two other formulas. The still
twin of interactive/burn-the-ribbon."""

from _s15 import MARK, page
from _s15_05 import WALL, axes, molar

from chb.figlib import FULL, figure

SLOPE = {name: molar(a) / (WALL["Mg"] * a["Mg"]) for name, a in (("Mg_2O", {"Mg": 2, "O": 1}), ("MgO", {"Mg": 1, "O": 1}), ("MgO_2", {"Mg": 1, "O": 2}))}
assert [f"{v:.2f}" for v in SLOPE.values()] == ["1.33", "1.66", "2.32"] and round(0.243 * SLOPE["MgO"], 3) == 0.403


@figure("s15-05-burn-the-ribbon", size=(FULL, 3.1), kind="graph",
        alt="Mass of oxide against mass of magnesium, both from zero. A solid line for MgO goes up through the point 0.243 g and 0.403 g. A dashed line under it belongs to Mg2O, and a steeper dashed line over it to MgO2.")
def f(c):
    page(c, FULL, 3.1)
    X, Y = lambda v: 1.6 + 17.0 * v, lambda m: 1.25 + 4.7 * m
    axes(c, X, Y, [0, 0.1, 0.2, 0.3, 0.4, 0.5], [0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2], "mass of the magnesium, g", "mass of the oxide, g", xform=lambda v: f"{v:.1f}" if v else "0", yform=lambda v: f"{v:.1f}" if v else "0")
    for name, s in SLOPE.items():
        solid = name == "MgO"
        c.segment((X(0), Y(0)), (X(0.5), Y(0.5 * s)), color=MARK if solid else "muted", width=1.7 if solid else 1.1, dash="solid" if solid else "dashed")
        c.label((X(0.5) + 0.15, Y(0.5 * s)), rf"\mathrm{{{name}}}", pos="right", gap=0)
    c.circle((X(0.243), Y(0.403)), 0.1, fill=MARK, width=0.6)
    c.segment((X(0.243) + 0.04, Y(0.403) - 0.12), (X(0.29), Y(0.16)), color=MARK, width=0.7)
    c.text((X(0.265), Y(0.1)), "0.243 g gives 0.403 g", pos="right", gap=1, halo=True)
