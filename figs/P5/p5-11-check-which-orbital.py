"""P5, Chapter 11, fig:pes-check-co. Three bands of carbon monoxide, without the names of the orbitals."""

from _p5 import LOST, STRUT, page, says
from _p5_11 import Axis, bars, place

from chb.figlib import FULL, figure

SHARES = {"X": (0.964, 0.036), "A": (0.079, 0.176, 0.215, 0.192, 0.141), "B": (0.689, 0.248, 0.052)}      # Krupenie, 1966


@figure("p5-11-check-which-orbital", size=(FULL, 2.4), kind="spectrum",
        alt="Three groups of lines on an axis of the price from 13 to 21 electronvolts. At 14.01 stands one tall line with a tiny one after it. From 16.54 there is a row of "
            "five lines, the third is the tallest. At 19.67 stands a line with two smaller ones after it.")
def lines(c):
    page(c, FULL, 2.4)
    ax = Axis(c, 0.9, 12.7, 1.25, 13.0, 21.0, range(13, 22), 0, "price in eV")
    for s, words in (("X", "14.01"), ("A", "16.54"), ("B", "19.67")):
        row = [(place("CO+", s, v), h) for v, h in enumerate(SHARES[s])]
        bars(c, ax, row, 3.6, width=2.0)
        c.text((ax(row[0][0]) - (0.32 if s == "A" else 0), 1.3 + 3.6 * row[0][1]), words, pos="above", size="small", color=LOST)
    c.text((ax(16.92), 2.6), STRUT + "row of lines", color="mutedtext")
    says(c, 13.35, 5.75, "calculated places, computed heights")
