"""F1, Chapter 4, fig:slo-mauna-loa. The carbon dioxide of the air of Mauna Loa: thirty years, and the last two of them."""

from _f1_04 import AIR, CO2, SLOPE, YEAR, air

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-04-mauna-loa", size=(FULL, 2.45), kind="graph",
        alt="Two graphs of the carbon dioxide in the air of Mauna Loa. (a) From 1995 to 2026 a line with one tooth for each "
            "year climbs from about 361 to 430 ppm. (b) From January 2024 to April 2026 the months stand as points: they "
            "rise to May 2024, fall to September 2024, rise to 429.66 in May 2025, fall to 424.11 in September 2025 and "
            "rise again.")
def mauna_loa(c):
    f = ph.Frame(c, (1995, 2027), (355, 435), box=(0, 0, 5.3, 4.2))
    f.axes("", "", xticks=(1995, 2005, 2015, 2025), yticks=(360, 380, 400, 420), over=0.25)
    on = YEAR >= 1995
    c.path(f.pts(YEAR[on], CO2[on]), color=AIR, width=0.8)
    c.text(f(1995, 435) + (0.1, 0.35), r"(a) CO$_2$ (ppm)", pos="right", gap=0)
    g = ph.Frame(c, (2024, 2026.4), (420, 432), box=(6.9, 0, 13.1, 4.2))
    g.axes("", "", xticks=(2024, 2025, 2026), yticks=(420, 424, 428, 432), over=0.25)
    on = YEAR >= 2024
    pts = g.pts(YEAR[on], CO2[on])
    c.path(pts, color=AIR, width=0.5)
    c.points(pts, color=AIR, r=1.7)
    for month, words, pos, d in ((5, "May 2025: 429.66", "above", (0, 0.12)), (9, "Sept. 2025: 424.11", "below", (0.1, -0.08))):
        p = g(*air(2025, month))
        c.points([p], color=SLOPE, r=3)
        c.text(p + d, words, pos=pos, color=SLOPE)
    c.text(g(2024, 432) + (0.1, 0.35), r"(b) CO$_2$ (ppm)", pos="right", gap=0)
