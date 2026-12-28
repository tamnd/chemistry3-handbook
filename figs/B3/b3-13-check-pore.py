"""B3, Chapter 13, fig:sqc-check-pore. Two computed pieces of a trace: seven steps (piece A), and a flat stretch five times as long as a normal step (piece B)."""

from _b3 import PROTEIN, note
from _b3_01 import words
from _b3_12 import page
from _b3_13 import silence, staircase
from chb.figlib import FULL, figure


@figure("b3-13-check-pore", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="Two pieces of a current. Piece A has eight flat parts, each at another height than the one before, with seven steps between them. Piece B has two short parts, then one flat part about five times as long, and then three short parts.")
def check_pore(c):
    page(c, FULL, 2.2)
    for x, name, text, times, seed in ((0.4, "piece A", "CATGACGTTCAG", (1, 0.9, 1.1, 1, 0.9, 1.1, 1, 1), 21),
                                      (7.2, "piece B", "TCG" + 9 * "T" + "CAG", (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), 22)):
        points, borders = silence([text[k:k + 5] for k in range(len(text) - 4)], times, seed)
        c.path([(x, 4.7), (x, 0.8), (x + 6.0, 0.8)], color="ink", width=0.9)
        c.path([(x + 0.1 + 5.8 * t / borders[-1], 1.1 + 3.3 * (i - 58) / 42) for t, i in staircase(points)], color=PROTEIN, width=1.6)
        words(c, x, 5.2, name, "right")
        words(c, x + 6.0, 0.4, "time", "left")
        words(c, x, 0.4, "current upward", "right", "mutedtext")
    note(c, 13.3, 5.2, "computed for this page")
