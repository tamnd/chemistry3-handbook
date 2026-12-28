"""T3, Chapter 11, fig:fpr-tally. A sheet with the strokes of a month and the times that follow. 9 trips, invented."""

from _t3 import GREY, MASS, page, says, words
from _t3_11 import PAPER, bag, table

from chb.figlib import figure

P = 9


def strokes(c, x, y, n):
    """Upright strokes in fives, the fifth one across."""
    for i in range(n):
        k, r = divmod(i, 5)
        a = x + 1.75 * k
        if r < 4:
            c.segment((a + 0.28 * r, y - 0.35), (a + 0.28 * r, y + 0.35), width=1.6)
        else:
            c.segment((a - 0.2, y - 0.25), (a + 1.05, y + 0.25), width=1.6)


@figure("t3-11-tally-of-a-month", size=(5.3, 3.0), kind="drawing",
        alt="A sheet of paper on a hook beside a cotton bag. On the sheet: cotton bag, from 1 to 30 November, my guess 12 trips. Under it nine strokes, one group of five and one of four, and two dots for empty ways. Beside it a small table: 131 trips take 1.2 years, 173 take 1.6 years, 393 take 3.6 years.")
def fig(c):
    page(c, 5.3, 3.0)
    bag(c, 1.4, 4.2, 1.45, PAPER)
    c.polygon([(3.1, 1.5), (8.1, 1.5), (8.1, 7.1), (3.1, 7.1)], color=GREY, width=1.2)
    for y, t in ((6.55, "cotton bag"), (5.95, "1 to 30 November"), (5.35, "my guess: 12 trips")):
        words(c, 3.4, y, t, pos="right")
    strokes(c, 3.7, 4.2, P)
    words(c, 3.4, 3.2, "came along empty:", pos="right")
    for i in range(2):
        c.circle((7.1 + 0.4 * i, 3.2), 0.07, color=MASS, fill=MASS)
    words(c, 3.4, 2.2, f"p = {P} trips", pos="right")
    table(c, 8.7, 5.7, (1.9, 2.4), [("trips", "at this pace")] + [(str(n), f"{n / P / 12:.1f} years") for n in (131, 173, 393)], step=0.8)
    says(c, 13.2, 0.4, "invented month")
