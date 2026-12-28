"""B3, Chapter 13, fig:sqc-two-traces. The first 18 letters after the right primer, as a trace in four colours and as the current of a pore. Both are computed."""

from _b3 import EDGE, PROTEIN, note
from _b3_01 import words
from _b3_12 import page
from _b3_13 import INK, NEW, peaks, silence, staircase
from chb.figlib import FULL, figure

STEP, LEFT = 0.68, 1.0
TIMES = (1.0, 0.8, 1.2, 1.1, 0.9, 1.0, 0.7, 1.3, 1.0, 0.9, 1.1, 0.8, 1.2, 1.0)


@figure("b3-13-two-traces-side-by-side", size=(FULL, 3.0), aspect="auto", kind="spectrum",
        alt="Two traces, one above the other. Above, 18 separate peaks in four colours, with the letter over each one. Below, a current that jumps between flat pieces of different height, with thin lines at the borders; it has 14 pieces for the same 18 letters, and under each one stands a word of five letters.")
def two_traces(c):
    page(c, FULL, 3.0)
    text = NEW[:18]
    y = 4.55
    c.segment((LEFT - 0.5, y), (LEFT + 17.5 * STEP, y), color=EDGE, width=0.9)
    for name, pts in peaks(text, 1.0, 0.24).items():
        c.path([(LEFT + STEP * u, y + 1.9 * v) for u, v in pts], color=INK[name], width=1.7)
    for k, a in enumerate(text):
        words(c, LEFT + STEP * k, y + 2.3, a, colour=INK[a])
    words(c, 0.5, 7.4, "a ladder in four colours", "right")
    note(c, 13.4, 7.4, "computed for this page")
    row = [text[k:k + 5] for k in range(14)]
    points, borders = silence(row, TIMES, 3)
    wide = 17.9 * STEP / borders[-1]
    low = 1.0

    def at(t, i):
        return LEFT - 0.5 + wide * t, low + 2.1 * (i - 60) / 40
    for b in borders:
        c.segment(at(b, 58), at(b, 100), color="#CBD5E1", width=0.7)
    c.path([at(*p) for p in staircase(points)], color=PROTEIN, width=1.5)
    for k, w in enumerate(row):
        words(c, at((borders[k] + borders[k + 1]) / 2, 0)[0], 0.65 if k % 2 else 0.25, w)
    words(c, 0.5, 3.5, "a pore", "right")
