"""M1, Chapter 4, fig:stg-carothers-1935. Ten years from the first question to nylon in public."""

from _m1_04 import ONE, dot, lines, page, words

from chb.figlib import FULL, figure

EVENTS = [(1928, 1, ["Carothers comes", "to DuPont"]), (1930, -1, ["polyester near 4000,", "then Hill: 12,000 g/mol"]), (1934, 1, ["amines in the place", "of alcohols"]),
          (1935, -1, ["nylon 6,6,", "about 14 g"]), (1937, 1, ["Carothers dies,", "41 years old"]), (1938, -1, ["the public", "hears of nylon"])]


@figure("m1-04-carothers-1935", size=(FULL, 1.95), kind="story",
        alt="A line of years from 1928 to 1938 with six marks. 1928: Carothers comes to DuPont. 1930: polyesters near 4000, then Hill with 12,000 grams per mole. 1934: amines in the place of alcohols. 1935: nylon 6,6, "
            "about 14 grams. 1937: Carothers dies, 41 years old. 1938: the public hears of nylon.")
def years(c):
    page(c, FULL, 1.95)

    def x(year):
        return 1.55 + 1.06 * (year - 1928)

    y = 2.45
    c.arrow((0.9, y), (13.2, y), width=1.0)
    for k in range(1928, 1939):
        c.segment((x(k), y - 0.08), (x(k), y + 0.08), width=0.7)
    for year, side, text in EVENTS:
        c.segment((x(year), y), (x(year), y + side * 0.5), color=ONE, width=0.8)
        dot(c, (x(year), y), colour=ONE, r=0.1)
        words(c, x(year), y + side * 0.75, str(year), ONE)
        lines(c, x(year), y + side * 1.5, text)
