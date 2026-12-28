"""T4, Chapter 13: the links of Kalundborg in the order of time"""

from _t4_13 import ENERGY, figure, FULL, page, rect, says, tint, WATER, words

H = 2.95


@figure("t4-13-links-year-by-year", size=(FULL, H), kind="graph",
        alt="Fourteen bars, one for each link of Kalundborg, that begin in the year of the link and run to 1995. The first begins in 1961, then come 1972, 1973, 1976, 1979, 1981, 1982, 1987, two in 1989, and one each in 1990, 1991, 1992 and 1993.")
def f(c):
    page(c, FULL, H)
    SOLID, LAST = "#8A5A2B", 1995
    links = ((1961, "lake water to the refinery", WATER), (1972, "gas to the maker of wallboard", ENERGY), (1973, "lake water to the power station", WATER), (1976, "sludge to the farms", SOLID),
             (1979, "ash to the cement makers", SOLID), (1981, "heat to the homes", ENERGY), (1982, "steam to refinery and medicines", ENERGY), (1987, "cooling water to the power station", WATER),
             (1989, "warm sea water to the fish", ENERGY), (1989, "lake water to the medicines", WATER), (1990, "sulfur to the acid maker", SOLID), (1991, "cleaned water to the power station", WATER),
             (1992, "gas to the power station", ENERGY), (1993, "gypsum to the maker of wallboard", SOLID))

    def x(year):
        return 0.5 + 12.6 * (year - 1960) / (LAST - 1960)

    for year in range(1960, LAST + 1, 5):
        c.segment((x(year), 0.88), (x(year), 1.0), width=0.9)
        words(c, x(year), 0.65, str(year))
    c.segment((x(1960), 0.94), (x(LAST), 0.94), width=0.9)
    for k, (year, text, ink) in enumerate(links):
        y = 7.15 - 0.45 * k
        rect(c, x(year), y - 0.16, x(LAST), y + 0.16, colour=ink, width=0.8, fill=tint(ink, 0.55))
        if year < 1974:
            words(c, x(year) + 0.1, y, text, pos="right")
        else:
            words(c, x(year) - 0.08, y, text, pos="left")
    says(c, 13.3, 0.15, "drawn from a list of the links")
