"""T3, Chapter 10, fig:lca-another-sum. Two shirts by climate, land and water."""

from _t3 import GREY, MASS, page, says, words
from _t3_10 import bar

from chb.figlib import figure


@figure("t3-10-another-sum-another-winner", size=(5.3, 3.0), kind="graph", aspect="auto",
        alt="Three pairs of bars, each with its own scale. Climate: shirt F from the field 3.0, shirt O from oil 5.0 kilograms. Land: F 6.0, O 0.5 square metres for one year. Water: F 2.0, O 0.2 cubic metres. O is worse in the first pair, F in the two others.")
def fig(c):
    page(c, 5.3, 3.0)
    rows = (("climate", "kg CO$_2$e", 3.0, 5.0), ("land", "m$^2$ for a year", 6.0, 0.5), ("water", "m$^3$", 2.0, 0.2))
    for k, (t, u, a, b) in enumerate(rows):
        x, h = 2.3 + 4.43 * k, 3.6 / max(a, b)
        c.segment((x - 1.7, 1.9), (x + 1.7, 1.9), width=0.8)
        for j, (v, ink) in enumerate(((a, MASS), (b, GREY))):
            bar(c, x - 1.15 + 1.25 * j, 1.9, 1.05, v * h, ink, hatch=j == 1)
            words(c, x - 0.62 + 1.25 * j, 1.9 + v * h + 0.3, f"{v:.1f}")
            words(c, x - 0.62 + 1.25 * j, 1.55, "FO"[j])
        words(c, x, 6.9, [t, u], line=0.42)
    words(c, 0.4, 0.95, "F from a field, O from oil. Each pair has its own scale.", pos="right")
    says(c, 13.2, 0.35, "invented numbers")
