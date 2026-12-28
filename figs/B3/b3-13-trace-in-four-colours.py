"""B3, Chapter 13, fig:sqc-trace. A computed trace of the first 42 letters after the right primer, in two rows. The peaks get broader and lower."""

from _b3 import EDGE, note
from _b3_01 import words
from _b3_12 import page
from _b3_13 import INK, NEW, peaks
from chb.figlib import FULL, figure

N, ROW = 42, 21
STEP = 0.6


@figure("b3-13-trace-in-four-colours", size=(FULL, 3.15), aspect="auto", kind="spectrum",
        alt="A trace in two rows with 42 peaks in four colours. Above each peak stands its letter; the first ones are T, G, T, G, C, G, G, C. In the upper row the peaks are narrow and high. Towards the end of the lower row they are low and broad and run into each other.")
def trace(c):
    page(c, FULL, 3.15)
    curves = peaks(NEW[:N], 1.0, 0.24, 0.0075, 0.006)
    for r in range(2):
        y, a, b = 4.3 - 3.5 * r, r * ROW, (r + 1) * ROW
        c.segment((0.35, y), (13.3, y), color=EDGE, width=0.9)
        for k in range(a, b):
            x = 0.75 + STEP * (k - a)
            words(c, x, y + 2.75 - 0.8 * r, NEW[k], colour=INK[NEW[k]])
            if (k + 1) % 5 == 0:
                words(c, x, y - 0.3, str(k + 1), colour="mutedtext")
        for name, pts in curves.items():
            c.path([(0.75 + STEP * (u - a), y + 2.3 * v) for u, v in pts if a - 0.5 <= u <= b - 0.5], color=INK[name], width=1.6)
    note(c, 13.4, 7.85, "computed for this page")
