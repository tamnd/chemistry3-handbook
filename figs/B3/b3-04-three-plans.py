"""B3, Chapter 4, fig:rpl-three-plans. The plans whole, half and mixed after one and after two doublings. In each row the number of old pieces is counted: it never changes."""

from _b3 import GREY, page
from _b3_01 import panel, words
from _b3_04 import NEW, OLD, rungs
from chb.figlib import FULL, figure

N = 8


def patch(k, every):
    """A strand of eight pieces of which one in `every` is old."""
    return [OLD if (j + k) % every == 0 else NEW for j in range(N)]


PLANS = {"whole": ([(OLD, OLD)], [(OLD, OLD), (NEW, NEW)], [(OLD, OLD), (NEW, NEW), (NEW, NEW), (NEW, NEW)]),
         "half": ([(OLD, OLD)], [(OLD, NEW), (NEW, OLD)], [(OLD, NEW), (NEW, NEW), (NEW, NEW), (NEW, OLD)]),
         "mixed": ([(OLD, OLD)], [(patch(0, 2), patch(1, 2)), (patch(1, 2), patch(0, 2))], [(patch(k, 4), patch(k + 2, 4)) for k in range(4)])}


@figure("b3-04-three-plans", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="Three columns and three rows of helices as pairs of bars. Whole: after one doubling one dark and one pale helix, after two one dark and three pale. Half: two helices with one dark and one pale bar, then two such and two pale. Mixed: every bar is a patchwork, half dark and then a quarter dark.")
def three_plans(c):
    page(c, FULL, 3.1)
    for rows in PLANS.values():
        for row in rows:
            old = sum((s == OLD) * N if isinstance(s, str) else s.count(OLD) for pair in row for s in pair)
            if old != 2 * N:
                raise ValueError(f"{old} old pieces instead of {2 * N}")
    for j, t in enumerate(("at the start", "after one", "after two")):
        words(c, 0.15, 5.65 - 2.25 * j, t, "right")
    for k, (name, rows) in enumerate(PLANS.items()):
        x = 2.55 + 3.68 * k
        panel(c, x, 0.1, x + 3.45, 7.65, GREY, 0.97)
        words(c, x + 1.72, 7.25, name)
        for j, row in enumerate(rows):
            for i, (a, b) in enumerate(row):
                m = x + 1.72 + 0.82 * (i - (len(row) - 1) / 2)
                rungs(c, m - 0.16, 4.85 - 2.25 * j, 1.65, a, b, 0.32)
