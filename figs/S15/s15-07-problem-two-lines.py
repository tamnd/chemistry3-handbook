"""S15, Chapter 7, fig:run-problem-two-lines. Two powders in 0.040 mol of HCl: grams of CO2 against grams of powder."""

from _s15 import BUILDS, COUNTS, page
from _s15_07 import MASS, Axes

from chb.figlib import FULL, figure

ACID = 0.040
LINES = (("A", ACID * MASS["NaHCO3"], ACID * MASS["CO2"], COUNTS), ("B", ACID / 2 * MASS["CaCO3"], ACID / 2 * MASS["CO2"], BUILDS))
assert [f"{a:.1f} {b:.2f}" for _, a, b, _ in LINES] == ["3.4 1.76", "2.0 0.88"]


@figure("s15-07-problem-two-lines", size=(FULL, 2.75), kind="graph",
        alt="A graph of the grams of CO2 against the grams of powder from 0 to 5. Line A goes up to a corner at about 3.4 g and 1.8 g, and then it is flat. Line B goes up to a corner at 2.0 g and about 0.9 g, and then it is flat.")
def f(c):
    page(c, FULL, 2.75)
    ax = Axes(c, 1.6, 1.15, 10.5, 5.0, 5, 2, 0.2, 0.1, 1, 0.5, across="powder, g")
    for name, m, g, colour in LINES:
        c.path([ax.at(0, 0), ax.at(m, g), ax.at(5, g)], color=colour, width=1.8)
        c.text((ax.x(4.7), ax.y(g) - 0.32), name, color=colour, size="large", halo=True)
