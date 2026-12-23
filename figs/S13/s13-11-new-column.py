"""S13, Chapter 11, fig:fam-new-column. The table with the column that nobody had a place for."""

from _s13_11 import GAS, NOBLE

from chb.figlib import FULL, figure, ptable

YEAR = {"He": 1895, "Ne": 1898, "Ar": 1894, "Kr": 1898, "Xe": 1898, "Rn": 1900}
assert tuple(YEAR) == NOBLE


@figure("s13-11-new-column", size=(FULL, 3.0), kind="periodic-table",
        alt="The periodic table with its last column in blue: helium, neon, argon, krypton, xenon and radon. Beside each of them stands a year: 1895, 1898, 1894, 1898, "
            "1898 and 1900. A line over the table says that the table of 1869 had no such column.")
def column(c):
    places = ptable.ptable(c, colours={s: "#BBCAF3" for s in NOBLE})
    for s, year in YEAR.items():
        x, y = places[s]
        c.label((x + 0.6, y), str(year), pos="right", size="footnotesize", gap=2, tick=True, color=GAS)
    c.text((7.6, -1.1), "the table of 1869 had no such column", color=GAS)
