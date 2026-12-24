"""T1, Chapter 9, Section 4. Our account, the account of the laboratory in which molecules may come apart, and its measured flames. The numbers of the laboratory are those of refs/dlrflames2026, in kelvin on its page."""

from _t1_09 import ENERGY, FULL, WATER, curve, dot, figure, flame_at, page, plot, poly, words

H = 3.0


@figure("t1-09-real-flame-is-colder", size=(FULL, H), kind="graph",
        alt="A graph of temperature in degrees Celsius against the excess air. The upper curve is our account, from 2053 degrees with no excess to 1573 at 43 percent. A little below it a dashed curve is the better account, from 1953 to 1565. Points are measured flames: at no excess 1517, 1613, 1736 and 1827 degrees, at 11 percent 1526, 1703 and 1837, at 25 percent 1492, 1555 and 1694, and at 43 percent 1433. All of them are below both curves.")
def way(c):
    page(c, FULL, H)
    RATIO = {0.7: (1706,), 0.8: (1765, 1828, 1967), 0.9: (1799, 1976, 2110), 1.0: (1790, 1886, 2009, 2100)}          # share of the gas: kelvin
    BETTER = {0.7: 1565, 0.8: 1724, 0.9: 1861, 1.0: 1953}                                                              # degrees Celsius
    at = plot(c, (1.4, 1.1, 12.7, 6.4), (0, 50), (1400, 2100), (0, 10, 20, 30, 40, 50), (1400, 1600, 1800, 2000), "excess air, percent", "temperature, °C", grid=True)
    curve(c, at, lambda x: flame_at(x / 100), 0, 43, ENERGY, 2.0, n=30)
    poly(c, at, [(100 / f - 100, t) for f, t in sorted(BETTER.items())], WATER, 1.8, "dashed")
    for f, row in RATIO.items():
        for k in row:
            dot(c, at(100 / f - 100, k - 273.15), "ink", 0.09)
    words(c, at(13, 0)[0], at(0, 1945)[1], "our account", pos="right", colour=ENERGY)
    words(c, at(27.5, 0)[0], at(0, 1575)[1], ["if molecules", "may come apart"], pos="right", gap=0, colour=WATER)
    words(c, at(14, 0)[0], at(0, 1435)[1], "measured above a cooled plate", pos="right")
