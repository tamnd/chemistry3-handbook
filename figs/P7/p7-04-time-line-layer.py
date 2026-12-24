"""P7, Chapter 4, fig:lay-time-line-layer. From two rigid sheets to a curve on platinum."""

from _p7 import STRUT, page

from chb.figlib import FULL, figure

LINES = ((1853, 1, 0.4, "Helmholtz:", "two rigid sheets"), (1910, -1, -1.35, "Gouy: the sheet", "in the water is a haze"), (1913, 1, -0.75, "Chapman:", "the same idea"),
         (1924, -1, 1.75, "Stern: a hard", "layer and a haze"), (1954, 1, 0.2, "Grahame: slope 1", "on mercury"), (2022, -1, -0.5, "Leiden: six curves", "on platinum"))
assert LINES[-1][0] - LINES[0][0] == 169


@figure("p7-04-time-line-layer", size=(FULL, 1.8), kind="drawing",
        alt="A line of years from 1850 to 2030 with six dots. 1853, Helmholtz: two rigid sheets. 1910, Gouy: the sheet in the water is a haze. 1913, Chapman: the same, on his "
            "own. 1924, Stern: a hard layer and a haze. 1954, Grahame: slope 1 on mercury. 2022, a group in Leiden: six curves on platinum.")
def years(c):
    page(c, FULL, 1.8)
    y = 2.25

    def at(year):
        return 0.7 + 11.9 * (year - 1850) / 180
    c.segment((0.3, y), (13.1, y), width=1.0, arrow="->")
    for year in range(1850, 2031, 10):
        c.segment((at(year), y - 0.09), (at(year), y + 0.09), width=0.7)
    for year in (1850, 1880, 1980, 2000):
        c.text((at(year), y - 0.34), STRUT + str(year), color="muted")
    for year, up, off, one, two in LINES:
        x = at(year)
        c.circle((x, y), 0.09, color="accent", fill="accent")
        c.segment((x, y + 0.15 * up), (x + off, y + 0.62 * up), width=0.6, color="muted")
        for k, words in enumerate((str(year), one, two) if up < 0 else (two, one, str(year))):
            c.text((x + off, y - 0.85 - 0.42 * k if up < 0 else y + 0.85 + 0.42 * k), STRUT + words, color="accent" if words == str(year) else "ink")
