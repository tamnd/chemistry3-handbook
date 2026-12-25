"""I2, Chapter 9, fig:hsb-ore-table. What holds the metal in its main ore."""

from _i2_09 import ORE, OXYGEN, STRUT, SULFUR, metals, page, tint

from chb.figlib import FULL, figure

HUE = {"O": OXYGEN, "S": SULFUR, "O S": "#57534E", "0": "#475569"}


@figure("i2-09-ores-on-the-table", size=(FULL, 1.8), aspect="auto", kind="periodic-table",
        alt="The periods 3 to 6 of the periodic table up to group 14. Oxygen, O: magnesium, aluminium, calcium, chromium, manganese, iron, tin. Sulfur, S: copper, zinc, "
            "silver, cadmium, mercury, lead. Both: cobalt and nickel. Gold has a zero.")
def ores(c):
    page(c, FULL, 1.8)
    assert metals(c, 0.28, 0.95, ORE, {s: HUE[w] for s, w in ORE.items()}) == len(ORE) == 16
    for x, k, say in ((0.6, "O", "oxygen"), (3.6, "S", "sulfur"), (6.4, "O S", "both kinds"), (10.0, "0", "found as the metal")):
        c.polygon([(x, 0.25), (x + 0.65, 0.25), (x + 0.65, 0.67), (x, 0.67)], fill=tint(HUE[k], 0.78), color="muted", width=0.6)
        c.text((x + 0.325, 0.46), r"\textbf{" + k + "}", gap=0, color=HUE[k])
        c.text((x + 0.82, 0.46), STRUT + say, pos="right", gap=0)
