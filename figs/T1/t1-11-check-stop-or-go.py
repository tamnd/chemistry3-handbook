"""T1, Chapter 11, Section 3, check question. Three tables after their last rounds."""

from _t1 import page, words
from _t1_02 import card
from _t1_11 import ARGON, REACT, ROUND, grid

from chb.figlib import FULL, figure

H = 2.9
TABLE = {"A": (("118.2", "118.9", "119.5"), "50.0", "49.4"), "B": (("71.2", "72.0", "72.08"), "50.0", "49.9"), "C": (("83.0", "83.0", "83.0"), "50.0", "47.0")}


@figure("t1-11-check-stop-or-go", size=(FULL, H), kind="drawing",
        alt="Three cards, each with the recycle in mol of the last three rounds and with the account of the large line. A: 118.2, 118.9, 119.5, and 50.0 in, 49.4 out. B: 71.2, 72.0, 72.08, and 50.0 in, 49.9 out. C: 83.0, 83.0, 83.0, and 50.0 in, 47.0 out.")
def way(c):
    page(c, FULL, H)
    for k, (name, (r, i, o)) in enumerate(TABLE.items()):
        x0 = 0.1 + 4.48 * k
        x = x0 + 2.15
        card(c, x0, 0.15, x0 + 4.3, 7.2, name)
        words(c, x, 6.3, "the last three rounds", colour="mutedtext")
        grid(c, x - 1.0, 5.95, (2.0,), 0.6, [[v] for v in r], colours={0: ROUND})
        words(c, x, 3.2, "the whole plant", colour="mutedtext")
        c.rounded_rect(x - 0.7, 1.5, x + 0.7, 2.6, 0.12, width=1.1, fill="white")
        c.arrow((x0 + 0.35, 2.05), (x - 0.72, 2.05), color=REACT, width=1.4)
        c.arrow((x + 0.72, 2.05), (x0 + 3.95, 2.05), color=ARGON, width=1.4)
        words(c, x - 1.35, 1.05, [i, "in"], colour=REACT)
        words(c, x + 1.35, 1.05, [o, "out"], colour=ARGON)
