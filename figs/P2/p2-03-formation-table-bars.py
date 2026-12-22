"""P2, Chapter 3, fig:hea-formation-table-bars. Twenty enthalpies of formation from the table, in the order of their size."""

from _p2_03 import HEAT_OUT, SYSTEM, hf

from chb.figlib import FULL, figure, tint

ROWS = [("KCl(cr)", "KCl(s)"), ("NaCl(cr)", "NaCl(s)"), ("CO2(g)", "CO$_2$(g)"), ("SO2(g)", "SO$_2$(g)"),
        ("H2O(l)", "H$_2$O(l)"), ("C2H5OH(l)", "C$_2$H$_5$OH(l)"), ("HF(g)", "HF(g)"), ("H2O(g)", "H$_2$O(g)"),
        ("H2O2(l)", "H$_2$O$_2$(l)"), ("CO(g)", "CO(g)"), ("HCl(g)", "HCl(g)"), ("CH4(g)", "CH$_4$(g)"),
        ("NH3(g)", "NH$_3$(g)"), (r"C(cr, \text{diamond})", "C(s, diamond)"), ("HI(g)", "HI(g)"), ("NO2(g)", "NO$_2$(g)"),
        ("C2H4(g)", "C$_2$H$_4$(g)"), ("NO(g)", "NO(g)"), ("O3(g)", "O$_3$(g)"), ("C2H2(g)", "C$_2$H$_2$(g)")]
VALUES = [hf(key) for key, _ in ROWS]
assert len(ROWS) == 20 and VALUES == sorted(VALUES)


@figure("p2-03-formation-table-bars", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="Horizontal bars of twenty enthalpies of formation in kilojoules per mole. Thirteen go to the left of zero, from potassium "
            "chloride at minus 437, sodium chloride at minus 411 and carbon dioxide at minus 394 to ammonia at minus 46. Seven go "
            "to the right: diamond 2, hydrogen iodide 26, nitrogen dioxide 33, ethene 52, nitrogen monoxide 90, ozone 143 and "
            "ethyne 227.")
def formation_table_bars(c):
    c.view(-520, 330, -23.9, 1.7)
    for i, ((_, name), v) in enumerate(zip(ROWS, VALUES)):
        y = -1.05 * i
        colour = SYSTEM if v < 0 else HEAT_OUT
        c.polygon([(0, y - 0.8), (v, y - 0.8), (v, y), (0, y)], fill=tint(colour, 0.6), color=colour, width=0.7)
        side = 1 if v < 0 else -1
        c.text((8 * side, y - 0.4), name, pos="right" if side > 0 else "left", gap=0)
        c.label((v - 8 * side, y - 0.4), f"{v:.0f}" if abs(v) >= 10 else f"{v:.1f}", pos="left" if side > 0 else "right", gap=0)
    base = -1.05 * 20 - 0.1
    c.segment((0, 0.4), (0, base), width=1.0)
    c.text((-8, 1.1), "below the elements", pos="left", gap=0, color=SYSTEM)
    c.text((8, 1.1), "above the elements", pos="right", gap=0, color=HEAT_OUT)
    c.segment((-450, base), (250, base), width=0.7)
    for x in range(-400, 201, 100):
        c.segment((x, base), (x, base - 0.25), width=0.6)
        c.label((x, base - 0.25), str(x), pos="below", size="footnotesize", tick=True)
    c.label((-100, base - 2.0), r"\Delta_\mathrm{f}H^\circ\ (\mathrm{kJ/mol})", pos="center")
