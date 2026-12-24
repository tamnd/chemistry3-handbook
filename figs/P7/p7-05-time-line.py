"""P7, Chapter 5, fig:nst-time-line. Four papers of the chapter."""

from _p7 import STRUT, page

from chb.figlib import FULL, figure

LINES = ((1889, 1, 0.4, "Nernst: ions and", "their voltage"), (1923, -1, 0.0, "Debye and Hückel:", "the ion cloud"), (1954, 1, -0.3, "Bates and Bower:", "88 voltages"),
         (1972, -1, 0.0, "Hamer and Wu: tables", "of activity coefficients"))
assert LINES[1][0] - LINES[0][0] == 34 and LINES[-1][0] - LINES[0][0] == 83


@figure("p7-05-time-line", size=(FULL, 1.8), kind="map",
        alt="A line of years from 1880 to 1980 with four dots. 1889, Nernst: ions and their voltage. 1923, Debye and Hückel: the ion cloud. 1954, Bates and Bower: 88 voltages. 1972, Hamer "
            "and Wu: tables of activity coefficients.")
def years(c):
    page(c, FULL, 1.8)
    y = 2.25

    def at(year):
        return 0.8 + 11.6 * (year - 1880) / 105
    c.segment((0.3, y), (13.1, y), width=1.0, arrow="->")
    for year in range(1880, 1981, 10):
        c.segment((at(year), y - 0.09), (at(year), y + 0.09), width=0.7)
    for year in (1880, 1900, 1940):
        c.text((at(year), y - 0.34), STRUT + str(year), color="muted")
    for year, up, off, one, two in LINES:
        x = at(year)
        c.circle((x, y), 0.09, color="accent", fill="accent")
        c.segment((x, y + 0.15 * up), (x + off, y + 0.62 * up), width=0.6, color="muted")
        for k, words in enumerate((str(year), one, two) if up < 0 else (two, one, str(year))):
            c.text((x + off, y - 0.85 - 0.42 * k if up < 0 else y + 0.85 + 0.42 * k), STRUT + words, color="accent" if words == str(year) else "ink")
