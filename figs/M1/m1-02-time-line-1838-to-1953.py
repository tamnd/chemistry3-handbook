"""M1, Chapter 2, fig:gnt-time-line. From the discovery of cellulose to the prize, with the years to scale."""

from _m1_02 import CHAIN, FULL, GREY, SMALL, bold, figure, page, say

EVENTS = [(1838, ["Payen finds", "cellulose"], 1, 0.0), (1920, ["Staudinger:", "one long molecule"], 1, -2.35), (1922, ["rubber without", "double bonds"], -1, -2.2), (1926, ["Düsseldorf,", "no agreement"], 1, 0.3), (1927, ["Svedberg weighs", "haemoglobin"], -1, 0.5),
          (1930, ["Carothers", "builds chains"], 1, 2.45), (1953, ["the Nobel", "Prize"], -1, 0.0)]


@figure("m1-02-time-line-1838-to-1953", size=(FULL, 2.1), aspect="auto", kind="story",
        alt="A line of years from 1835 to 1955 with seven marks: 1838 Payen finds cellulose, 1920 one long molecule, 1922 rubber without double bonds, 1926 the meeting in Düsseldorf, 1927 Svedberg weighs haemoglobin, around 1930 Carothers builds chains, "
            "1953 the prize. The first eighty years are empty.")
def line(c):
    page(c, FULL, 2.1)

    def at(year):
        return 0.95 + 11.5 * (year - 1838) / 115

    y = 2.7
    c.arrow((0.2, y), (13.3, y), color=GREY, width=1.4)
    for v in range(1840, 1951, 10):
        c.segment((at(v), y - 0.07), (at(v), y + 0.07), color=GREY, width=0.8)
    for year, words, side, move in EVENTS:
        x, ink = at(year), CHAIN if year > 1900 else SMALL
        foot = y + 0.75 * side
        c.path([(x, y), (x, y + 0.25 * side), (x + move, foot)], color=ink, width=0.9)
        c.circle((x, y), 0.1, n=20, color=ink, fill=ink, width=0.8)
        top = foot + 1.1 if side > 0 else foot - 0.27
        say(c, x + move, top, [bold(str(year)), *words], color=ink if year < 1900 else CHAIN)
    say(c, (at(1845) + at(1912)) / 2, y - 0.4, "eighty years in which nobody can say how large it is", color=GREY)
