"""P3, Chapter 14, fig:cou-ellingham-turn. The map of oxides, computed from the tables of the report."""

from _p3_14 import COLOUR, FULL, draw_line, figure, name, names_right, page, pl

H = 3.6
ORDER = ("Cu2O", "PbO", "Fe2O3", "Fe0.947O", "SnO2", "ZnO", "Al2O3", "MgO", "CO2", "CO")


@figure("p3-14-ellingham-turn", size=(FULL, H), kind="graph",
        alt="A map with the temperature from 200 to 1600 K along the bottom and the standard Gibbs energy for 1 mole of oxygen from 0 to minus 1200 kilojoules on the side. The lines of eight oxides rise nearly side by side, "
            "copper at the top, then lead, iron, tin and zinc, and far below aluminium and magnesium. Zinc bends up at 1180 K and magnesium at 1366 K. The line of carbon dioxide is flat, and the line of carbon monoxide falls.")
def ellingham(c):
    page(c, FULL, H)
    f = pl.Frame(c, (200, 1600), (-1200, 0), box=(1.6, 0.95, 10.4, 8.3))
    f.axes("T", r"\Delta G^\circ", "K", "kJ", xticks=range(200, 1601, 200), yticks=range(-1200, 1, 200), over=0.25)
    ends = []
    for oxide in ORDER:
        carbon = oxide in ("CO", "CO2")
        end = draw_line(c, f, oxide, width=2.4 if carbon else 1.4, dash="dashed" if oxide == "CO2" else "solid")
        ends.append((end, name(oxide), COLOUR[oxide]))
    names_right(c, [e for e in ends if e[1] != name("PbO")], 11.6)
    c.text(ends[1][0], name("PbO"), pos="right", color=COLOUR["PbO"], gap=3)
