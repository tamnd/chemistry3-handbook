"""A3, Chapter 8, fig:ppr-story. The years of the papers and the prize, true to scale."""

from _a3_08 import FIRST, GREY, SECOND, box, lines, page, words

from chb.figlib import FULL, figure

H = 2.8
ROW = ((1906, ("Tsvet: the word", "chromatography", "in print"), 2.0, 1), (1941, ("Martin and Synge:", "two liquids, one", "is held fast"), 7.0, -1),
       (1944, ("Consden, Gordon,", "Martin: a strip", "of filter paper"), 9.6, 1), (1952, ("Nobel Prize for", "Martin and", "Synge"), 11.4, -1))


@figure("a3-08-martin-and-synge", size=(FULL, H), kind="story",
        alt="A line of time from 1900 to 1960 with four cards: 1906 Tsvet, the word chromatography in print; 1941 Martin and Synge, two liquids, one held fast; "
            "1944 Consden, Gordon and Martin, a strip of filter paper; 1952 the Nobel Prize for Martin and Synge.")
def story(c):
    page(c, FULL, H)
    at = lambda year: 0.6 + 12.2 * (year - 1900) / 60
    y = 3.55
    c.arrow((0.4, y), (13.1, y), color="ink", width=1.1)
    for v in range(1910, 1961, 10):
        c.segment((at(v), y - 0.1), (at(v), y + 0.1), color=GREY, width=0.8)
        if v != 1940:
            words(c, at(v), y - 0.36, str(v), GREY) if v != 1950 else words(c, at(v), y + 0.36, str(v), GREY)
    for year, t, x, s in ROW:
        ink = FIRST if s > 0 else SECOND
        c.circle((at(year), y), 0.1, fill=ink, color=ink, width=0.5)
        y0 = y + s * 0.85
        c.path([(at(year), y + 0.1 * s), (x, y0)], color=ink, width=0.8)
        low, high = min(y0, y0 + s * 2.1), max(y0, y0 + s * 2.1)
        box(c, x - 1.7, low, x + 1.7, high, ink, 0.93)
        words(c, x, high - 0.32, str(year), ink)
        lines(c, x, high - 0.78, t)
    c.arrow((at(1908), 1.7), (at(1928), 1.7), color=GREY, width=0.9, both=True)
    words(c, at(1918), 2.05, "hardly used", "mutedtext")
