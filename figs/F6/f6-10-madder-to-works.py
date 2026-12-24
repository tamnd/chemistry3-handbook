"""F6, Chapter 10, fig:dye-madder. Imports of madder and garancine into Britain, as printed in Perkin's lecture of 1879."""

from _f6_10 import FULL, MADDER, SLIP, SOURCE, bold, Graph, dot, figure, page, rect, say, tint

YEARS = ("1859 to 1868", "1875", "1876", "1877", "1878")
ROOT, GAR = (305840, 100280, 59137, 38711, 32990), (45560, 25860, 15396, 8875, 2790)
SECOND = 6436                                           # the second number for garancine in 1876


@figure("f6-10-madder-to-works", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Two groups of five bars in hundredweights. Madder: 305,840 as a mean of 1859 to 1868, 100,280 in 1875, 59,137 in 1876, 38,711 in 1877, 32,990 in 1878. Garancine: 45,560, 25,860, 15,396, 8875, 2790. In 1876 garancine has a second, "
            "lower mark in orange at 6436.")
def madder(c):
    page(c, FULL, 2.7)
    for (x0, x1, top, step, values, name) in ((1.55, 7.2, 320000, 100000, ROOT, "madder"), (8.75, 13.3, 48000, 10000, GAR, "garancine")):
        g = Graph(c, (x0, 1.35, x1, 6.0), (-0.25, 5), (0, top))
        g.frame(range(0, top, step))
        for k, v in enumerate(values):
            g.bar(k + 0.2, k + 0.8, v, MADDER)
            say(c, g.x(k + 0.5), g.y(v) + 0.22, f"{v:,}" if v >= 10000 else str(v), color=SOURCE)
            say(c, g.x(k + 0.5), 0.98, ["1859", "to 68"] if k == 0 else YEARS[k], color="mutedtext", lead=0.36)
        say(c, (x0 + x1) / 2, 6.45, bold(name) + ", in cwt a year", size="small")
        if name == "garancine":
            c.segment((g.x(2.1), g.y(SECOND)), (g.x(2.9), g.y(SECOND)), color=SLIP, width=2.4)
            dot(c, g.x(2.5), g.y(SECOND), "slip")
            say(c, g.x(2.95), g.y(27500), ["the second number", "for 1876: 6436"], color=SLIP, pos="right")
            c.segment((g.x(3.6), g.y(20800)), (g.x(2.6), g.y(SECOND + 700)), color=SLIP, width=0.9)
    rect(c, 1.55, 0.1, 1.8, 0.3, MADDER, tint(MADDER, 0.35), 0.8)
    say(c, 1.95, 0.2, "from the root, grown on fields; note the two scales", pos="right", color="mutedtext")
