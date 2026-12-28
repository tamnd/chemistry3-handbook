"""B3, Chapter 13, fig:sqc-steps. A computed trace of a pore for an invented text of 14 letters, ten words of five. The currents are invented."""

from _b3 import GREY, PROTEIN, note
from _b3_01 import plot, words
from _b3_12 import page
from _b3_13 import silence, staircase, tiles
from chb.figlib import FULL, figure

TEXT = "ACGTACATTCAGGT"
TIMES = (1.0, 0.8, 1.3, 1.0, 0.7, 1.1, 1.0, 1.4, 0.8, 0.9)


@figure("b3-13-steps-in-a-current", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A current in picoamperes against time, as a row of ten flat pieces with a little noise. At each border the current jumps up or down to a new value. Under each flat piece stand the five letters that are in the narrow place, one under the other; from piece to piece they move on by one letter.")
def steps(c):
    page(c, FULL, 2.9)
    row = [TEXT[k:k + 5] for k in range(10)]
    points, borders = silence(row, TIMES, 5)
    at = plot(c, 1.5, 3.1, 11.7, 3.5, (0, 10), (55, 105), [], [60, 80, 100], "", "current, pA")
    for b in borders[1:-1]:
        c.segment(at(b, 55), at(b, 105), color="#CBD5E1", width=0.7)
    c.path([at(*p) for p in staircase(points)], color=PROTEIN, width=1.5)
    for k, word in enumerate(row):
        m = at((borders[k] + borders[k + 1]) / 2, 55)[0]
        for i, a in enumerate(word):
            tiles(c, m - 0.19, 2.75 - 0.4 * i, a, 0.38)
    words(c, 0.7, 1.95, "word", colour=GREY)
    words(c, 13.2, 0.55, "time", "left")
    note(c, 13.3, 7.1)
