"""T3, Chapter 10, fig:lca-one-kilogram. Two paints, three units, three answers."""

from _t3 import GREY, MASS, says, page, words
from _t3_10 import PAINT, Paper, bar

from chb.figlib import figure


@figure("t3-10-one-kilogram-is-not-fair", size=(5.3, 3.0), kind="graph", aspect="auto",
        alt="Three pairs of bars for the paints A and B, in kilograms of carbon dioxide equivalent. For one kilogram: 2.0 and 3.0. For one wall, painted once: 6.0 and 6.0. For one wall, painted for ten years: 12.0 and 6.0.")
def fig(c):
    page(c, 5.3, 3.0)
    f = Paper(c, (1.2, 13.1), (1.75, 6.6), (0, 3), (0, 13))
    f.left([0, 5, 10], "kg CO$_2$e")
    c.segment((1.2, 1.75), (13.1, 1.75), width=0.8)
    rows = []
    for name, (kg, per, years) in PAINT.items():
        rows.append((per, kg * per, kg * per * 10 / years))
    for k, t in enumerate(("for 1 kg of paint", "for one wall, once", "for one wall, 10 years")):
        x = 3.2 + 3.95 * k
        for j, (name, hatch) in enumerate((("A", False), ("B", True))):
            v = rows[j][k]
            h = f.at(0, v)[1] - 1.75
            bar(c, x - 1.1 + 1.15 * j, 1.75, 1.0, h, MASS if j == 0 else GREY, hatch=hatch)
            words(c, x - 0.6 + 1.15 * j, 1.75 + h + 0.3, f"{v:.1f}")
            words(c, x - 0.6 + 1.15 * j, 1.45, name)
        words(c, x, 0.95, t)
    says(c, 13.2, 0.35, "invented numbers")
