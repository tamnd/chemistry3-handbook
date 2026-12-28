"""M1, Chapter 14: the plastic that was made in each year."""

from _m1_14 import ONE, TWO, YEARS, dot, graph, page, words

from chb.figlib import FULL, figure

H = 2.5


@figure("m1-14-made-each-year", size=(FULL, H), aspect="auto", kind="graph",
        alt="The mass of plastic made in each year from 1950 to 2015, in million tonnes, as a curve that rises ever faster from 2 to 381. "
             "An open square stands at 460 in 2019.")
def years(c):
    page(c, FULL, H)
    f = graph(c, (1950, 2020), (0, 500), (1.3, 1.1, 13.0, 5.3), (1950, 1960, 1970, 1980, 1990, 2000, 2010, 2020), (0, 100, 200, 300, 400, 500), "year", "million tonnes in a year")
    c.path([f(a, b) for a, b in YEARS.items()], color=ONE, width=1.8)
    for a, b in YEARS.items():
        dot(c, f(a, b), r=0.07)
    dot(c, f(2019, 460), "open square", TWO)
    words(c, *f(2018, 462), "2019, from another report", TWO, "left")
    for a, t in ((1950, "2"), (1976, "54"), (1996, "168"), (2015, "381")):
        x, y = f(a, YEARS[a])
        words(c, x - 0.15 if a > 1950 else x + 0.15, y + 0.3, t, ONE, "left" if a > 1950 else "right")
