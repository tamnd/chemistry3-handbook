"""P2, Chapter 4, fig:why-standard-entropies. Standard entropies at 25 °C from the table."""

from _p2_04 import SURR, TABLE, WATER

from chb.figlib import FULL, figure, tint

ROWS = ((r"C(cr, \text{diamond})", "diamond", "muted"), (r"C(cr, \text{graphite})", "graphite", "muted"), ("Fe(cr)", "iron", "muted"),
        ("CaO(cr)", "CaO", "muted"), ("NaCl(cr)", "NaCl", "muted"), (r"CaCO3(cr, \text{calcite})", "CaCO$_3$", "muted"),
        ("H2O(l)", "H$_2$O", WATER), ("C2H5OH(l)", "C$_2$H$_5$OH", WATER),
        ("H2(g)", "H$_2$", SURR), ("H2O(g)", "H$_2$O", SURR), ("N2(g)", "N$_2$", SURR), ("CO2(g)", "CO$_2$", SURR),
        ("NO2(g)", "NO$_2$", SURR), ("N2O4(g)", "N$_2$O$_4$", SURR))


@figure("p2-04-standard-entropies", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="Bars of the standard entropy at 25 degrees in joules per mole and kelvin. Solids: diamond 2.4, graphite 5.7, iron 27, "
            "calcium oxide 40, sodium chloride 72, calcium carbonate 93. Liquids: water 70, ethanol 161. Gases: hydrogen 131, "
            "water vapour 189, nitrogen 192, carbon dioxide 214, nitrogen dioxide 240, dinitrogen tetroxide 304.")
def standard_entropies(c):
    c.view(-62, 345, -17.2, 1.2)
    y, group = 0.0, None
    names = {"muted": "solids", WATER: "liquids", SURR: "gases at 1 bar"}
    for key, name, colour in ROWS:
        if group not in (None, colour):
            y -= 1.0
        if group != colour:
            c.text((342, y - 0.4), names[colour], pos="left", color="ink" if colour == "muted" else colour)
        group = colour
        v = TABLE[key]["S"]
        c.polygon([(0, y - 0.8), (v, y - 0.8), (v, y), (0, y)], fill=tint(colour, 0.45), color=colour, width=0.7)
        c.text((-3, y - 0.4), name, pos="left")
        c.text((v + 2, y - 0.4), f"{v:.1f}", pos="right", color="muted")
        y -= 1.05
    c.segment((0, 0.4), (0, y + 0.1), width=0.8)
