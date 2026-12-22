"""F3, Chapter 2, fig:usi-river-in-five-units. Six ions of the Mississippi by mass, by count and by charge. Moving: river-in-five-units."""

from _f3_02 import CE, GOOD, MEQ, MG, MMOL, POINT, tint

from chb.figlib import FULL, figure

ORDER = ("Ca", "Mg", "Na", "HCO3", "SO4", "Cl")
UNITS = (("mg/L", MG, 0, 113), ("mmol/L", MMOL, 2, 1.896), ("meq/L", MEQ, 2, 1.896))


def ranked(values):
    return sorted(ORDER, key=lambda k: -values[k])


assert [ranked(v)[0] for _, v, *_ in UNITS] == ["HCO3", "HCO3", "Ca"] and ranked(MG)[1] == "SO4" and ranked(MMOL)[4] == "SO4"
assert f"{100 * MG['HCO3'] / sum(MG[k] for k in ORDER):.0f}" == "44"


@figure("f3-02-river-in-five-units", size=(FULL, 2.2), panels=3, cols=3, kind="graph",
        alt="Three groups of six bars for calcium, magnesium, sodium, hydrogencarbonate, sulfate and chloride. In milligrams in a litre: 38, "
            "10, 20, 113, 51, 24. In millimoles: 0.95, 0.41, 0.87, 1.85, 0.53, 0.68. In milliequivalents: 1.90, 0.82, 0.87, 1.85, 1.06, "
            "0.68. The tallest bar is hydrogencarbonate in the first two and calcium in the third.")
def river_in_five_units(cs):
    for c, (unit, values, digits, top) in zip(cs, UNITS, strict=True):
        first = ranked(values)[0]
        for k, key in enumerate(ORDER):
            y, x, colour = -0.95 * k, 3.6 * values[key] / top, POINT if key == first else GOOD
            c.polygon([(0, y - 0.33), (x, y - 0.33), (x, y + 0.33), (0, y + 0.33)], color=colour, width=0.8, fill=tint(colour, 0.7))
            c.label((-0.15, y), CE[key], pos="left", gap=0, color=colour, size="footnotesize")
            c.text((x + 0.12, y), f"{values[key]:.{digits}f}", pos="right", gap=0, color=colour, size="footnotesize")
        c.text((4.9, 0), " ", pos="center")
        c.caption = unit
