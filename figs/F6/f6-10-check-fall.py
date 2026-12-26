"""F6, Chapter 10, fig:dye-check-fall. Check question: read the fall, in acres and in percent."""

from _f6_10 import FULL, GREY, SOURCE, YEAR, Graph, figure, page, say, short

YEARS = range(1894, 1908)
assert max(YEARS[:-1], key=lambda y: YEAR[y][0] - YEAR[y + 1][0]) == 1897 and min(YEARS[:-1], key=lambda y: YEAR[y + 1][0] / YEAR[y][0]) == 1903


@figure("f6-10-check-fall", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="A line with 14 dots, land in thousand acres by season: 1688, 1414, 1609, 1339, 1010, 1027, 990, 791, 646, 707, 477, 384, 421 and 394 in 1907-08.")
def fall(c):
    page(c, FULL, 2.2)
    g = Graph(c, (1.3, 0.95, 13.3, 5.35), (1893.5, 1907.5), (0, 1900))
    g.frame(range(0, 1601, 400))
    pts = [(g.x(y), g.y(YEAR[y][0] / 1000)) for y in YEARS]
    c.path(pts, color="#9AA5B4", width=1.2)
    for y, p in zip(YEARS, pts, strict=True):
        c.circle(p, 0.09, n=24, color=SOURCE, fill=SOURCE, width=0.4)
        say(c, p[0] + 0.05, p[1] + (0.36 if y == 1895 else 0.28), f"{YEAR[y][0] / 1000:.0f}", color=SOURCE)
        say(c, p[0], 0.63, short(y), color=GREY)
    say(c, 7.3, 0.18, "season; land in thousand acres", color=GREY)
