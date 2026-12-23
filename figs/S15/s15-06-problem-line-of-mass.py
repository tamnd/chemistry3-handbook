"""S15, Chapter 6, fig:lou-problem-line-of-mass. Grams of carbon dioxide against grams of a reagent, two lines without names."""

from _s15 import BUILDS, COUNTS, page
from _s15_06 import M

from chb.figlib import FULL, figure

SODA, PROPANE = M["CO2"] / M["NaHCO3"], 3 * M["CO2"] / M["C3H8"]
assert f"{6 * SODA:.1f}" == "3.1" and f"{6 * PROPANE:.0f}" == "18"
X, Y = lambda g: 1.6 + 1.45 * g, lambda g: 1.15 + 0.3 * g      # cm on the page


@figure("s15-06-problem-line-of-mass", size=(FULL, 3.1), kind="graph",
        alt="A graph. To the right the mass of the reagent from 0 to 7 g, up the mass of CO2 from 0 to 20 g. Line A goes from zero through 18 g at 6.0 g. Line B goes from zero through 3.1 g at 6.0 g. "
            "A dashed line between them goes through 6 g at 6 g.")
def f(c):
    page(c, FULL, 3.1)
    for g in range(8):
        c.segment((X(g), Y(0)), (X(g), Y(20)), color="light", width=0.5)
        c.text((X(g), Y(0) - 0.1), str(g), pos="below", gap=1)
    for g in range(21):
        c.segment((X(0), Y(g)), (X(7), Y(g)), color="light", width=0.6 if g % 5 == 0 else 0.3)
        if g % 5 == 0:
            c.text((X(0) - 0.08, Y(g)), str(g), pos="left", gap=1)
    c.arrow((X(0), Y(0)), (X(7.45), Y(0)), width=1.0)
    c.arrow((X(0), Y(0)), (X(0), Y(21.3)), width=1.0)
    c.segment((X(0), Y(0)), (X(6.65), Y(6.65 * PROPANE)), color=COUNTS, width=1.6)
    c.segment((X(0), Y(0)), (X(7), Y(7 * SODA)), color=BUILDS, width=1.6)
    c.segment((X(0), Y(0)), (X(7), Y(7)), color="muted", width=1.1, dash="dashed")
    c.text((X(6.75), Y(18.6)), "A", color=COUNTS, size="large", pos="right")
    c.text((X(7.1), Y(7 * SODA)), "B", color=BUILDS, size="large", pos="right")
    c.text((X(5.5), Y(6.6)), "equal masses", color="mutedtext", pos="above")
    c.text((X(3.5), 0.3), "mass of the reagent, g")
    c.text((X(0) + 0.15, Y(21)), r"mass of CO$_2$, g", pos="right")
