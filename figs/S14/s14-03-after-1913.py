"""S14, Chapter 3, fig:brg-after-1913. Crystals whose structures were found after rock salt, on a line of years."""

import math

from _s14_03 import MARK, STRUT, ion, page, tint

from chb.figlib import FULL, figure

ITEMS = (                                          # year, words over the year, place of the box (x, y), sign
    (1913, ("rock salt", "diamond"), "1913", (1.35, 5.1), "salt"),
    (1923, ("the first molecule", "with carbon"), "1923", (3.35, 1.0), None),
    (1929, ("the flat ring", "of benzene"), "about 1929", (4.85, 5.1), "ring"),
    (1937, ("cholesterol",), "1937", (6.3, 1.3), None),
    (1945, ("penicillin",), "in the 1940s", (7.95, 5.3), None),
    (1956, ("vitamin B12",), "1956", (9.35, 1.3), None),
    (1958, ("myoglobin,", "a protein"), "1958", (10.55, 5.1), "chain"),
    (1969, ("insulin",), "1969", (12.3, 1.3), None),
)


def at(year):
    return 0.9 + 11.5 * (year - 1910) / 60


@figure("s14-03-after-1913", size=(FULL, 2.6), kind="story",
        alt="A line of years from 1910 to 1970 with the structures that were found with X-rays: rock salt and diamond in 1913, the first molecule with carbon in 1923, the flat ring of benzene about 1929, cholesterol in 1937, penicillin in the 1940s, vitamin B12 in 1956, the protein myoglobin in 1958, and insulin in 1969.")
def after_1913(c):
    page(c, FULL, 2.6)
    line = 3.15
    c.path([(0.4, line), (13.1, line)], color="ink", width=1.4, arrow="->")
    for year in range(1910, 1971, 10):
        c.segment((at(year), line - 0.1), (at(year), line + 0.1), color="ink", width=1.0)
        c.label((at(year), line - 0.34), str(year), pos="center", size="footnotesize", color="mutedtext")
    for year, lines, when, (x, y), sign in ITEMS:
        up = y > line
        c.segment((at(year), line + (0.12 if up else -0.55)), (x if abs(x - at(year)) > 0.4 else at(year), y - 0.55 if up else y + 0.62), color=MARK, width=0.9)
        c.circle((at(year), line), 0.1, color=MARK, fill=MARK)
        for k, t in enumerate((*lines, when)):
            c.text((x, y + 0.21 * (len(lines) - 1) + 0.2 - 0.42 * k), STRUT + t, color="mutedtext" if t == when else "ink")
        if sign == "salt":
            for i in range(4):
                for j in range(2):
                    plus = (i + j) % 2 == 0
                    ion(c, x - 0.42 + 0.28 * i, 6.05 + 0.28 * j, plus, 0.1 if plus else 0.15, sign=False)
        if sign == "ring":
            pts = [(x + 0.3 * math.cos(math.radians(30 + 60 * i)), 6.2 + 0.3 * math.sin(math.radians(30 + 60 * i))) for i in range(6)]
            c.path(pts, closed=True, color="ink", width=1.2)
            c.circle((x, 6.2), 0.18, color="ink", width=0.8)
        if sign == "chain":
            pts = [(x + (0.5 + 0.12 * math.sin(7 * t)) * math.cos(t) * (1 - 0.35 * math.sin(3 * t)), 6.15 + 0.32 * math.sin(2.0 * t) * (1 + 0.2 * math.cos(5 * t))) for t in [2 * math.pi * i / 200 for i in range(200)]]
            c.path(pts, closed=True, color=tint(MARK, 0.1), width=2.2)
