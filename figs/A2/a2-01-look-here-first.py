"""A2, Chapter 1, fig:clu-look-here. The carbon lines of the two bottles, one over the other (HMDB spectra 3273 and 4086)."""

from _a2 import CARBON, page
from _a2_01 import LINES_A, LINES_B, words
from _a2_spectra import carbon

from chb.figlib import FULL, figure

H = 2.75


@figure("a2-01-look-here-first", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Two carbon spectra to one scale from 220 to 0 ppm. Bottle A has two lines, at 206.6 and 30.8 ppm. Bottle B has three lines, at 203.2, 37.3 and 6.0 ppm.")
def look_here(c):
    page(c, FULL, H)
    for lines, y, name, count in ((LINES_A, 4.3, "Bottle A", "2 lines"), (LINES_B, 1.15, "Bottle B", "3 lines")):
        last = y < 2
        carbon(c, (2.4, 13.1, y, y + 2.2), lines, ticks=(200, 150, 100, 50, 0) if last else (), axis="shift of the carbon in ppm" if last else "", width=2.0, mark=False)
        words(c, 1.05, y + 1.35, name)
        words(c, 1.05, y + 0.85, count, CARBON)
