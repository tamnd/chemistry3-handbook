"""B2, Chapter 7, fig:cit-history. The pieces of the circle, by the year of their report."""

from _b2_07 import ACCENT, FULL, LABEL, SMALL, figure, lines, page, say

H = 2.6


@figure("b2-07-history-circle", size=(FULL, H), kind="story",
        alt="A line of time from 1900 to 1960, with six marks. 1906 to 1920: a few acids burn fast in tissue. 1935 to 1936: a little of a four-carbon acid helps much. 1937: citrate can be made and burned, the circle is drawn. 1940s: coenzyme A. 1948: Ogston, the enzyme is a hand. 1953: the lecture of Krebs.")
def draw(c):
    page(c, FULL, H)
    y = 3.2

    def x(year):
        return 0.8 + (year - 1900) * 11.9 / 60

    c.arrow((0.4, y), (13.1, y), width=1.2)
    for t in range(1900, 1961, 10):
        c.segment((x(t), y - 0.1), (x(t), y + 0.1), width=0.8)
        say(c, x(t), y - 0.35, f"{t}", size=SMALL, color="mutedtext")
    c.path([(x(1906), y), (x(1920), y)], color=ACCENT, width=4)
    c.path([(x(1940), y), (x(1950), y)], color=ACCENT, width=4)
    for year, px, up, head, words in ((1913, 3.2, 1, "1906 to 1920", ("Of 60 substances", "a few acids burn fast.")),
                                      (1936, 6.1, 0, "1936", ("A little acid with four", "carbon atoms helps much,", "and it is found again.")),
                                      (1937, 7.2, 1, "1937", ("Oxaloacetate gives citrate.", "Krebs draws the circle.")),
                                      (1945, 9.55, 0, "1940s", ("Lipmann finds", "coenzyme A.")),
                                      (1948, 10.95, 1, "1948", ("Ogston: an enzyme", "is a hand.")),
                                      (1953, 12.1, 0, "1953", ("Nobel Prize", "for two."))):
        end = y + 0.95 if up else y - 0.95
        c.path([(x(year), y + (0.1 if up else -0.5)), (x(year), y + 0.6 if up else y - 0.65), (px, end)], color="muted", width=0.8)
        c.circle((x(year), y), 0.1, fill=LABEL if year == 1937 else ACCENT, width=0.6)
        top = y + 2.55 if up else y - 1.25
        top = y + 2.1 if up else top
        say(c, px, top, head, color=LABEL if year == 1937 else ACCENT)
        lines(c, px, top - 0.42, words, size=SMALL, line=0.38)
