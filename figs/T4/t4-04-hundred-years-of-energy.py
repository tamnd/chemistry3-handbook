"""T4, Chapter 4, Section 6. Energy for a tonne of ammonia, from published plants, with the floor of the equation."""

from _t4_04 import FULL, GONE, KALI, RIGHT, dot, figure, page, plot, words

H = 3.1
COAL, GAS, POWER = "#3B3F46", GONE, KALI
POINTS = ((1925, 97.5, COAL), (1940, 88, COAL), (1950, 55, GAS), (1965, 40, GAS), (1991, 28, GAS), (2021, 26, GAS),
          (1925, 49, POWER), (1985, 36, POWER), (2021, 33, POWER))


@figure("t4-04-hundred-years-of-energy", size=(FULL, H), kind="graph",
        alt="A graph of the energy for one tonne of ammonia in gigajoules against the year from 1920 to 2021. Plants with coal or coke needed 95 to 100 in the 1920s and 88 in 1940. Plants with natural gas went from 55 about 1950 to 40 in the 1960s, 28 in 1991 and 26 now. Plants with electrolysis of water went from 48 to 50 in the 1920s to 36 in the 1980s and 33 now. A level line at 20.6 is the methane of the equation.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.2, 1.2, 9.8, 6.8), (1915, 2025), (0, 100), (1920, 1940, 1960, 1980, 2000, 2020), (0, 20, 40, 60, 80, 100), "year", "energy for one tonne, GJ", grid=True)
    for ink in (COAL, GAS, POWER):
        way_ = [at(t, e) for t, e, i in POINTS if i == ink]
        c.path(way_, color=ink, width=1.0, dash="dashed")
        for p in way_:
            dot(c, *p, colour=ink)
    c.segment(at(1915, 20.6), at(2025, 20.6), color=RIGHT, width=1.8)
    words(c, 10.0, at(0, 20.6)[1] - 0.25, ["20.6: the methane", "of the equation"], pos="right", colour=RIGHT)
    words(c, *at(1944, 90), "coal and coke", pos="right", colour=COAL)
    words(c, *at(1953, 58), "natural gas", pos="right", colour=GAS)
    words(c, 10.0, at(0, 38)[1], ["electrolysis", "of water"], pos="right", colour=POWER)
    words(c, 13.3, 7.4, "published numbers of single plants", pos="left", colour="mutedtext")
