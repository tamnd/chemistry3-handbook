"""F3, Chapter 4, fig:tru-signs-of-five. All 32 rows of signs that five pairs can give, with the one-sided ones in two frames."""

from itertools import product
from math import comb

from _f3_04 import LATER, MEAN, READ, tint

from chb.figlib import BACK, FULL, figure

ROWS = {k: [r for r in product((1, 0), repeat=5) if sum(r) == k] for k in range(6)}
assert [len(ROWS[k]) for k in range(6)] == [comb(5, k) for k in range(6)] == [1, 5, 10, 10, 5, 1]
ENDS = sum(len(ROWS[k]) for k in (0, 1, 4, 5))
assert (ENDS, sum(len(v) for v in ROWS.values())) == (12, 32)


@figure("f3-04-signs-of-five", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Thirty-two rows of five small arrows in six columns. The columns have 0, 1, 2, 3, 4 and 5 arrows that point up, and 1, 5, 10, 10, 5 and "
            "1 rows. One frame holds the first two columns and another one the last two, six rows each.")
def signs_of_five(c):
    c.view(0, 381.6, 0, 187.2)
    y0, h, step = 38, 13.2, 9.0
    for x in (4, 258):
        c.rounded_rect(x, y0 - 9, x + 119.6, y0 + 5 * h - 1, 5, color=LATER, width=1.0, fill=tint(LATER, 0.86), layer=BACK)
    for k, rows in ROWS.items():
        x = 33 + 63.1 * k
        for i, row in enumerate(rows):
            y = y0 + h * i
            for j, up in enumerate(row):
                a, s = x + (j - 2) * step, 1 if up else -1
                c.polygon([(a - 3.1, y - 3.1 * s), (a + 3.1, y - 3.1 * s), (a, y + 3.1 * s)], fill=MEAN if up else "white", color=MEAN if up else READ, width=0.8)
        c.text((x, y0 - 18), "1 row" if len(rows) == 1 else f"{len(rows)} rows", gap=0)
        c.text((x, y0 - 30), "no up" if k == 0 else f"{k} up", gap=0, color="muted")
    for x, words in ((64, "one up or fewer"), (318, "one down or fewer")):
        c.text((x, y0 + 5 * h + 9), words, gap=0, color=LATER)
