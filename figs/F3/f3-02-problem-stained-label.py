"""F3, Chapter 2, fig:usi-problem-stained-label. The label of a mineral water with a stain over one number. The numbers are made up."""

from _f3_02 import CE, CHARGE, GOOD, LATER, MOLAR, POINT, cos, pi, sin, tint

from chb.figlib import WIDE, figure

PLUS = (("calcium", CE["Ca"], 80, 2 / MOLAR["Ca"]), ("magnesium", CE["Mg"], 24, 2 / MOLAR["Mg"]), ("sodium", CE["Na"], 14, 1 / MOLAR["Na"]),
        ("potassium", r"\mathrm{K^{+}}", 2, 1 / 39.098))
MINUS = (("chloride", CE["Cl"], 18, 1 / MOLAR["Cl"]), ("sulfate", CE["SO4"], 43, 2 / MOLAR["SO4"]), ("nitrate", CE["NO3"], 5, 1 / MOLAR["NO3"]),
         ("hydrogencarbonate", CE["HCO3"], None, CHARGE["HCO3"] / MOLAR["HCO3"]))
UP, DOWN = sum(v * f for *_, v, f in PLUS), sum(v * f for *_, v, f in MINUS if v)
assert f"{UP:.2f} {DOWN:.2f} {UP - DOWN:.2f} {(UP - DOWN) * MOLAR['HCO3']:.0f}" == "6.63 1.48 5.14 314"


@figure("f3-02-problem-stained-label", size=(WIDE, 2.0), kind="drawing",
        alt="A label with two columns, all in mg/L. Calcium 80, magnesium 24, sodium 14, potassium 2. Chloride 18, sulfate 43, nitrate 5. A brown stain covers "
            "the number of the hydrogencarbonate.")
def stained_label(c):
    c.rounded_rect(0, 0, 22.5, 6.6, 0.3, color=GOOD, width=1.1, fill=tint(GOOD, 0.93))
    c.text((11.25, 5.85), "One litre has, in mg", pos="center", color=GOOD)
    c.segment((0.6, 5.2), (21.9, 5.2), color=GOOD, width=0.7)
    for x, right, rows in ((0.8, 9.0, PLUS), (11.2, 21.5, MINUS)):
        for k, (name, ion, value, _) in enumerate(rows):
            y = 4.45 - 1.15 * k
            c.text((x, y), name, pos="right", gap=0)
            c.label((right - 2.3, y), ion, pos="center")
            if value:
                c.text((right, y), str(value), pos="left", gap=0)
    size = [1.0, 1.15, 0.9, 1.1, 1.2, 0.95, 1.1, 0.9, 1.15, 1.0, 1.2, 0.95]
    c.curve([(21.25 + 0.8 * s * cos(k * pi / 6), 0.95 + 0.72 * s * sin(k * pi / 6)) for k, s in enumerate(size + size[:1])], color=LATER, width=0.8,
            fill=tint(LATER, 0.35))
    c.text((21.25, 0.95), "?", pos="center", color=POINT, size="large")
