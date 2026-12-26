"""I2, Chapter 6, fig:spn-flat. Susceptibility times temperature for four salts with the same crystal."""

from itertools import pairwise

from _i2_06 import C1, HUE, TWIN, frame, mark, molar, page, say
from chb.figlib import FULL, figure


@figure("i2-06-times-temperature-is-flat", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="A graph of susceptibility times temperature against temperature for four salts. Dashed lines stand at 1, 1.875, 3 and 4.375 for 2, 3, 4 and 5 single electrons. Manganese and nickel stay flat near 4.4 and 1.2. Iron climbs from 3.1 to 3.8 "
            "and cobalt from 1.9 to 3.0.")
def times_temperature_is_flat(c):
    page(c, FULL, 2.75)
    g = frame(c, (0, 310), (0, 5), (1.3, 1.15, 9.3, 6.3))
    g.axes("", "", xticks=(0, 50, 100, 150, 200, 250, 300), yticks=(0, 1, 2, 3, 4, 5), over=0.2, grid=False)
    say(c, 5.3, 0.3, "temperature in K", hue="muted")
    c.label((1.3, 6.75), r"\chi_\mathrm{m}T\ \mathrm{in\ cm^3\,K/mol}", pos="right", gap=0, color="muted")
    for metal, n in (("Mn", 5), ("Fe", 4), ("Co", 3), ("Ni", 2)):
        level = C1 * n * (n + 2)
        c.segment(g(0, level), g(310, level), color=HUE[metal], width=0.8, dash="dashed")
        rows = [(k, k * x) for k, x in molar(TWIN[metal])]
        for a, b in pairwise(rows):
            c.segment(g(*a), g(*b), color=HUE[metal], width=1.1)
        for p in rows:
            mark(c, g(*p), metal, 0.11)
        say(c, 9.55, g(0, level)[1], f"{n} single: {level:.2f}", pos="right", hue=HUE[metal])
        say(c, 12.45, g(0, level)[1], f"{metal}(II)", pos="right", hue=HUE[metal], bold=True)
