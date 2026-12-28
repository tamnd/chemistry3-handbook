"""T2, Chapter 5, fig:cnv-wet-bulb. The wet-bulb temperature against the humidity for four temperatures of the air."""

from _t2 import HEAT, STILL, SUGAR, WATER, says, words
from _t2_05 import MARK, graph, page, wet

from chb.figlib import FULL, figure

INKS = {45: SUGAR, 35: HEAT, 25: STILL, 15: WATER}
assert [round(wet(t, r), 1) for t, r in ((45, 0.1), (15, 0.5), (25, 0.2))] == [20.4, 9.4, 11.9]


@figure("t2-05-wet-bulb", size=(FULL, 3.1), kind="graph",
        alt="Four lines that climb with the humidity. At 100 percent each ends at the temperature of its air, 15, 25, 35 or 45 degrees. "
            "In dry air they start near 3, 8, 12 and 15 degrees.")
def views(c):
    page(c, FULL, 3.1)
    g = graph(c, (1.5, 1.5, 9.6, 6.9), (0, 100), (0, 48), [0, 20, 40, 60, 80, 100], [0, 10, 20, 30, 40], r"\strut relative humidity in \%",
              "°C that the wet cloth shows")
    for t, ink in INKS.items():
        c.path([g(r, wet(t, r / 100)) for r in range(0, 101, 2)], color=ink, width=2.0)
        words(c, 9.85, g(100, t)[1], f"air of {t} °C", pos="right", colour=ink)
    for t, r in ((25, 50), (35, 20), (35, 80)):
        c.circle(g(r, wet(t, r / 100)), 0.1, fill=INKS[t], color="ink", width=0.7, layer=MARK)
    words(c, 11.4, 2.2, ["the dots are the days", "of the table"], colour="mutedtext")
    says(c, 13.2, 0.35, "computed")
