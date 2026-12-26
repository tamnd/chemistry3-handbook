"""F6, Chapter 8, fig:smo-ring-count. All fifteen ways to put two marks on a ring of six places, in three heaps.
The interactive twin is interactive/ring-count."""

from _f6_08 import FULL, GREY, SOURCE, canvas, card, figure, itertools, pattern, ring, say

HEAPS = {}
for pair in itertools.combinations(range(6), 2):
    HEAPS.setdefault(pattern(pair), []).append(pair)
ROWS = [HEAPS[(0, k)] for k in (1, 2, 3)]
assert [len(r) for r in ROWS] == [6, 6, 3]


@figure("f6-08-ring-count", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Three rows of small rings with two marks. First row, six rings with the marks on neighbours. Second row, six rings with one place between the marks. Third row, three rings with the marks opposite each other. Fifteen rings together, and three kinds.")
def heaps(c):
    canvas(c, FULL, 2.6)
    for i, (row, words) in enumerate(zip(ROWS, (["neighbours", "6 ways"], ["one between", "6 ways"], ["opposite", "3 ways"]), strict=True)):
        y = 5.6 - 2.18 * i
        card(c, 0.05, y - 1.0, 13.4, y + 1.0, GREY, 0.97)
        say(c, 0.3, y + 0.21, words, pos="right", color=SOURCE)
        for k, pair in enumerate(row):
            ring(c, 3.5 + 1.75 * k, y, 0.62, dict.fromkeys(pair, "B"), disc=0.16)
    say(c, 8.6, 5.6 - 2.18 * 2, ["6 + 6 + 3 = 15 ways,", "and 3 kinds"], pos="right")
