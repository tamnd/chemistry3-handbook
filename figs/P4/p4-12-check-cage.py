"""P4, Chapter 12, fig:cro-check-cage. Two rows of 24 touches each: single ones above, groups below. Drawn by chance."""

from _p4_12 import B_COL, FULL, np, page

from chb.figlib import figure

X0, X1, N = 1.2, 13.0, 24


@figure("p4-12-check-cage", size=(FULL, 1.45), kind="drawing",
        alt="Two rows of 24 short strokes along the time, marked 1 and 2. In the upper row the strokes stand one by one over the whole "
            "length. In the lower row they stand in four groups with wide gaps between them.")
def rows(c):
    page(c, FULL, 1.45)
    rng = np.random.default_rng(31)
    one = np.sort(rng.uniform(0, 1 - N * 0.018, N)) + 0.018 * np.arange(N)
    many = np.concatenate([a + np.cumsum(0.006 + rng.exponential(0.004, n)) for a, n in ((0.09, 7), (0.33, 4), (0.46, 9), (0.86, 4))])
    assert len(one) == len(many) == N and max(many) < 1
    for y, row, words in ((2.3, one, "1"), (0.75, many, "2")):
        c.path([(X0 - 0.1, y), (X1 + 0.2, y)], color="muted", width=0.8, arrow="->")
        c.text((0.55, y + 0.35), words)
        for t in row:
            c.segment((X0 + (X1 - X0) * t, y), (X0 + (X1 - X0) * t, y + 0.75), color=B_COL, width=1.2)
    c.text((X1 + 0.2, 0.3), "time", pos="left", gap=0, color="muted")
