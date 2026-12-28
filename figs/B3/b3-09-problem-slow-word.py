"""B3, Chapter 9, fig:rbs-problem-slow. Invented numbers of ribosomes that stand at each word of a message, for a problem."""

import random

from _b3 import RNA, note, page, tint
from _b3_01 import plot, words
from chb.figlib import FULL, figure

SLOW, BEHIND, N = 30, 18, 60


def counts():
    """100 on the mean for a usual word, 1000 for the slow one, and more just behind it. The scatter is fixed."""
    r = random.Random(3)
    rest = [k for k in range(N) if k + 1 not in (SLOW, BEHIND)]
    r.shuffle(rest)
    got = [0] * N
    got[SLOW - 1], got[BEHIND - 1] = 1000, 400
    for a, b in zip(rest[::2], rest[1::2], strict=True):
        d = r.randint(-20, 20)
        got[a], got[b] = 100 + d, 100 - d
    return got


@figure("b3-09-problem-slow-word", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Bars for the 60 words of a message. Nearly all of them stand near 100. Word 30 has 1000 and word 18 has 400.")
def slow(c):
    page(c, FULL, 2.7)
    at = plot(c, 1.8, 1.3, 11.3, 4.8, (0, N + 1), (0, 1100), range(0, N + 1, 6), range(0, 1001, 200), "number of the word", "ribosomes found")
    for k, n in enumerate(counts(), 1):
        p, q = at(k - 0.38, 0), at(k + 0.38, n)
        c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill=tint(RNA, 0.35), color=None)
    words(c, *at(SLOW + 0.8, 1000), "1000", "right")
    words(c, *at(BEHIND, 450), "400")
    note(c, 13.1, 6.4, "invented")
