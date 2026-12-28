"""B3, Chapter 13, fig:sqc-same-letter. A computed trace of CTG, ten times A, and CGT. The word AAAAA comes six times in a row, and nothing changes."""

from _b3 import PROTEIN, note
from _b3_01 import plot, words
from _b3_12 import page
from _b3_13 import silence, staircase, tiles
from chb.figlib import FULL, figure

TEXT = "CTG" + 10 * "A" + "CGTC"


@figure("b3-13-same-letter-ten-times", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A current against time. It steps three times, then stays flat for a long stretch, then steps again. Above the flat stretch stand a double arrow and a question mark with the words: AAAAA, how many times?")
def same_letter(c):
    page(c, FULL, 2.6)
    row = [TEXT[k:k + 5] for k in range(len(TEXT) - 4)]
    times = [1.0, 0.9, 1.2, 1.1, 0.7, 1.4, 0.8, 1.2, 0.9, 1.0, 1.2, 0.9, 1.0]
    points, borders = silence(row, times, 11)
    flat = [k for k, w in enumerate(row) if w == "AAAAA"]
    a, b = borders[flat[0]], borders[flat[-1] + 1]
    at = plot(c, 1.5, 1.35, 11.7, 3.7, (0, borders[-1]), (55, 105), [], [60, 80, 100], "", "current, pA")
    c.path([at(*p) for p in staircase(points)], color=PROTEIN, width=1.5)
    for k, w in enumerate(row):
        if k not in flat:
            tiles(c, at((borders[k] + borders[k + 1]) / 2, 0)[0] - 0.19, 0.95, w[2], 0.38)
    y = at(0, 102)[1]
    c.arrow((at((a + b) / 2, 0)[0], y), (at(a, 0)[0], y), color="ink", width=1.2)
    c.arrow((at((a + b) / 2, 0)[0], y), (at(b, 0)[0], y), color="ink", width=1.2)
    words(c, at((a + b) / 2, 0)[0], y + 0.33, "AAAAA, how many times?")
    words(c, at((a + b) / 2, 0)[0], 0.95, "A A A … ?")
    words(c, 13.2, 0.35, "time", "left")
    words(c, 1.5, 0.35, "the middle letter of each word", "right", "mutedtext")
    note(c, 13.3, 6.35, "computed for this page")
