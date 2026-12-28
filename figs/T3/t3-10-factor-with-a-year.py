"""T3, Chapter 10, fig:lca-factor-year. Two factors in four editions of one table."""

from _t3 import ENERGY, WATER, page, says, words
from _t3_10 import EDITIONS, bar

from chb.figlib import figure


@figure("t3-10-factor-with-a-year", size=(5.3, 3.0), kind="graph", aspect="auto",
        alt="Two groups of four bars for the editions 2020, 2024, 2025 and 2026. Electricity, kilograms for a kilowatt hour: 0.233, 0.207, 0.177, 0.131. New glass, kilograms for a kilogram: 0.84, 1.40, 1.40, 1.40.")
def fig(c):
    page(c, 5.3, 3.0)
    for x0, name, head, ink, h, d in ((0.6, "electricity, 1 kWh", "electricity, kg CO$_2$e for 1 kWh", ENERGY, 16.0, 3), (7.3, "glass, new, 1 kg", "new glass, kg CO$_2$e for 1 kg", WATER, 2.6, 2)):
        c.segment((x0, 1.8), (x0 + 5.8, 1.8), width=0.8)
        words(c, x0 + 2.9, 6.9, head)
        for k, (y, v) in enumerate(zip((2020, 2024, 2025, 2026), EDITIONS[name])):
            bar(c, x0 + 0.25 + 1.4 * k, 1.8, 1.1, v * h, ink, hatch=ink == WATER)
            words(c, x0 + 0.8 + 1.4 * k, 1.8 + v * h + 0.3, f"{v:.{d}f}")
            words(c, x0 + 0.8 + 1.4 * k, 1.45, str(y))
    words(c, 6.73, 0.95, "edition of the table")
    says(c, 13.2, 0.35, "claimed by the source, one government, four editions")
