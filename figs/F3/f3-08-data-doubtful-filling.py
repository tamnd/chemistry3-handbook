"""F3, Chapter 8, fig:two-data-doubtful-filling. All fourteen fillings with nitrogen from air, with the doubtful one of 1 January."""

from _f3_08 import AIR, FROM_AIR, GAP, MADE, OTHER, WEIGHINGS, deviation, mean

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SUMMER = [m for d, g, e, m in sorted(WEIGHINGS) if d < "1893"]
ELECTRIC = {d: m for d, g, e, m in WEIGHINGS if g == "air" and e}
ODD = ELECTRIC.pop("1894-01-01")
assert ODD == 2.31163 and list(ELECTRIC.values()) == [2.30956] and len(SUMMER) == 5 and len(FROM_AIR) == 7
REST = SUMMER + FROM_AIR + list(ELECTRIC.values())
assert f"{mean(REST):.5f} {mean([*REST, ODD]):.5f}" == "2.31012 2.31023"
assert f"{1000 * deviation(REST):.2f} {1000 * deviation([*REST, ODD]):.2f}" == "0.21 0.45" and f"{1000 * (ODD - mean(FROM_AIR)):.1f}" == "1.5"
GROUPS = [("summer of 1892, copper", SUMMER, MADE), ("winter of 1893, iron", FROM_AIR, AIR), ("treated with electricity", list(ELECTRIC.values()), OTHER)]


@figure("f3-08-data-doubtful-filling", size=(FULL, 1.95), aspect="auto", kind="graph",
        alt="Fourteen masses between 2.3095 and 2.3117 grams in three rows. Twelve lie close together near 2.3101. Of the two treated "
            "with electricity one is a little below them, and the other, an open circle for 1 January, is far to the right. The two "
            "means below, with and without it, are close together.")
def data_doubtful_filling(c):
    f = ph.Frame(c, (2.3079, 2.3120), (-0.9, 5.1))
    c.path([f(2.3093, 0), f(2.3118, 0)], width=0.8)
    for k in range(6):
        v = 2.3095 + 0.0005 * k
        if v < 2.3119:
            c.tick(f(v, 0))
            c.text(f(v, 0), f"{v:.4f}", pos="below", gap=3)
    c.text(f(2.3105, -1.35), "mass of the gas, g", pos="center")
    for (words, group, colour), y in zip(GROUPS, (4.5, 3.5, 2.5), strict=True):
        c.text(f(2.3079, y), words, pos="right", gap=0, color=colour)
        for m in group:
            c.point(f(m, y), color=colour, r=2.2)
    c.point(f(ODD, 2.5), color=OTHER, r=2.4, hollow=True)
    c.text(f(ODD, 2.5), "1 January", pos="above", gap=5, color=OTHER)
    c.text(f(2.3079, 1.05), "means", pos="right", gap=0, color=GAP)
    for m, dash in ((mean(REST), "solid"), (mean([*REST, ODD]), "dashed")):
        c.path([f(m, 0.35), f(m, 1.75)], color=GAP, width=1.4, dash=dash)
    c.text(f(mean([*REST, ODD]), 1.05), "dashed: with 1 January", pos="right", gap=5, color=GAP)
