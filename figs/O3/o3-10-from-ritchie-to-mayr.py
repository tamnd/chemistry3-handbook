"""O3, Chapter 10, fig:may-history. The years of the papers that the notes name, true to scale."""

from _o3_10 import GREY, IN, OUT, box, lines, page, words

from chb.figlib import FULL, figure

H = 2.8
# year, words, the middle of the card, over the line or under it
ROW = ((1933, ("Ingold: the words", "nucleophile and", "electrophile"), 1.95, 1), (1953, ("Swain and Scott:", "a first equation"), 4.4, -1),
       (1972, ("Ritchie: one number", "for each partner"), 6.6, 1), (1994, ("Mayr and Patz: the", "equation with a slope"), 8.5, -1),
       (2008, ("Mayr and Ofial:", "a title that asks"), 10.4, 1), (2012, ("the paper with", "our runs"), 11.95, -1))


@figure("o3-10-from-ritchie-to-mayr", size=(FULL, H), kind="map",
        alt="A line of time from 1930 to 2020 with six cards: 1933 Ingold, the two words; 1953 Swain and Scott, a first equation; 1972 Ritchie, one number for each partner; 1994 "
            "Mayr and Patz, the equation with a slope; 2008 Mayr and Ofial, a title that asks; 2012 the paper with the runs of this chapter.")
def history(c):
    page(c, FULL, H)
    at = lambda year: 0.6 + 12.2 * (year - 1930) / 90
    y = 3.55
    c.arrow((0.4, y), (13.1, y), color="ink", width=1.1)
    for v in range(1940, 2021, 20):
        c.segment((at(v), y - 0.1), (at(v), y + 0.1), color=GREY, width=0.8)
        words(c, at(v), y - 0.36, str(v), GREY)
    for year, t, x, s in ROW:
        ink = IN if s > 0 else OUT
        c.circle((at(year), y), 0.1, fill=ink, color=ink, width=0.5)
        h = 0.44 * len(t) + 0.75
        y0 = y + s * 0.85
        c.path([(at(year), y + 0.1 * s), (x, y0)], color=ink, width=0.8)
        low, high = min(y0, y0 + s * h), max(y0, y0 + s * h)
        w = 1.35 if year == 2012 else 1.85 if x < 3 or x > 6 and x < 10 else 1.6
        box(c, x - w, low, x + w, high, ink, 0.93)
        words(c, x, high - 0.32, str(year), ink)
        lines(c, x, high - 0.78, t)
