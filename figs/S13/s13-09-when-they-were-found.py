"""S13, Chapter 9, fig:mos-when-they-were-found. The four empty places of 1914 and the years in which their elements were reported."""

from _s13 import page
from _s13_09 import AMBER, RED, TEAL

from chb.figlib import FULL, figure, tint

FOUND = ((72, "hafnium", 1923, "in an ore", TEAL), (75, "rhenium", 1925, "in ores", TEAL), (43, "technetium", 1937, "made by people", AMBER), (61, "promethium", 1947, "made by people", AMBER))


@figure("s13-09-when-they-were-found", size=(FULL, 2.35), kind="graph",
        alt="Four bars on a scale of years that begins in 1914. Place 72, hafnium, is filled in 1923. Place 75, rhenium, in 1925. Place 43, technetium, in 1937, and place 61, promethium, in 1947; these two were made by people.")
def years(c):
    page(c, FULL, 2.35)
    x0, x1, y0 = 3.4, 2.54 * FULL - 3.4, 0.95
    at = lambda y: x0 + (x1 - x0) * (y - 1914) / (1947 - 1914)
    for y in (1914, 1920, 1930, 1940):
        c.segment((at(y), y0), (at(y), y0 - 0.1), color="ink", width=0.7)
        c.label((at(y), y0 - 0.1), str(y), pos="below", size="footnotesize", gap=1.5, tick=True)
    c.segment((x0, y0), (x1 + 0.4, y0), color="ink", width=0.7)
    c.text(((x0 + x1) / 2, 0.42), "year", pos="below", gap=0)
    for k, (z, name, year, how, colour) in enumerate(FOUND):
        y = 5.2 - 1.1 * k
        c.text((x0 - 0.25, y), f"{z} {name}", pos="left")
        c.polygon([(x0, y - 0.25), (at(year), y - 0.25), (at(year), y + 0.25), (x0, y + 0.25)], color=RED, width=0.7, fill="white", dash="dashed")
        c.point((at(year), y), color=colour, r=3.2)
        c.text((at(year) + 0.2, y), f"{year}, {how}", pos="right", color=colour)
