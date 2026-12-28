"""M3, Chapter 14, fig:las-check-cross. Three invented parts with the same job: 200, 400 and 800 MJ at the start."""

from _m3_14 import FULL, METAL, PULL, SCRAP, curve, figure, page, plot, says, words

PARTS = (("A", 800, 2.0, PULL), ("B", 400, 6.0, SCRAP), ("C", 200, 12.0, METAL))


@figure("m3-14-check-where-they-cross", size=(FULL, 2.8), kind="graph",
        alt="Three lines of energy against distance up to 200 thousand kilometres. A starts at 800 and climbs least, to 1200. B starts at 400 and climbs to 1600. C starts at 200 and climbs to 2600.")
def crossing(c):
    page(c, FULL, 2.8)
    at = plot(c, (2.2, 1.3, 11.6, 6.0), (0, 200), (0, 2700), (0, 50, 100, 150, 200), (0, 1000, 2000), "distance in 1000 km", "energy in MJ", grid=True)
    for name, start, climb, ink in PARTS:
        curve(c, at, lambda d, a=start, b=climb: a + b * d, 0, 200, colour=ink, width=2.2)
        words(c, 11.85, at(200, start + 200 * climb)[1], rf"\textbf{{{name}}}", pos="right", gap=0, colour=ink)
    says(c, 13.0, 0.15, "invented")
