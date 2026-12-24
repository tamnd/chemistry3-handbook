"""T1, Chapter 12, Section 3. The ammonia of a day as squares with the right areas, 1913 to 2016, and two plants that M. Appl put side by
side (refs/appl1997.yaml, refs/pattabathula2016.yaml)."""

from _t1 import page
from _t1_12 import GREY, MASS, rect, tint, words

from chb.figlib import FULL, figure

H, K = 3.5, 0.058
DAYS = [("1913", 30), ("mid-1960s", 544), ("1991", 1800), ("2016", 3300)]
ROWS = [("1940, coke", "800", "1800", "88 GJ", "1000 million"), ("1991, natural gas", "1800", "100", "28 GJ", "300 million")]


@figure("t1-12-history-first-large-plants", size=(FULL, H), kind="graph",
        alt="Four squares on one line, whose areas are the tonnes of ammonia of one day: 30 in 1913, 544 in the mid-1960s, 1800 in 1991 and 3300 in 2016. Below is a table with two rows. 1940, from coke: 800 t in a day, 1800 people, 88 GJ for a tonne, 1000 million Deutsche Mark. 1991, from natural gas: 1800 t in a day, 100 people, 28 GJ for a tonne, 300 million Deutsche Mark.")
def way(c):
    page(c, FULL, H)
    base = 4.35
    for (year, t), x in zip(DAYS, (1.4, 4.0, 7.3, 11.3), strict=True):
        s = K * t**0.5
        rect(c, x - s / 2, base, x + s / 2, base + s, colour=MASS, fill=tint(MASS, 0.7))
        if t > 100:
            words(c, x, base + s / 2, f"{t} t")
        else:
            words(c, x, base + s + 0.32, f"{t} t")
        words(c, x, base - 0.38, year)
    c.segment((0.4, base), (13.1, base), color=GREY, width=1.0)
    xs = (0.3, 4.75, 6.75, 8.85, 11.6)
    for x, lines in zip(xs[1:], (["tonnes", "in a day"], ["people"], ["energy", "for a tonne"], ["Deutsche Mark", "of one year"]), strict=True):
        words(c, x, 2.75, lines, colour="mutedtext", line=0.38)
    c.segment((0.3, 2.2), (13.15, 2.2), color=GREY, width=0.8)
    for k, row in enumerate(ROWS):
        y = 1.65 - 0.75 * k
        words(c, xs[0], y, row[0], pos="right", gap=0)
        for x, v in zip(xs[1:], row[1:], strict=True):
            words(c, x, y, v)
