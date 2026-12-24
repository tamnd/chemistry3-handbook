"""F7, Chapter 6, fig:chr-sums. The six sums of the table of ammonia, class by class."""

from _f7 import RIGHT, page
from _f7_06 import HEAD, KIND, ROWS, crossed, move, row, tint

from chb.figlib import FULL, figure


@figure("f7-06-right-angle-sums", size=(FULL, 3.1), kind="drawing",
        alt="A table with six lines. A1 with A2: 1 plus 2 minus 3 is 0. A1 with E: 2 minus 2 plus 0 is 0. A2 with E: 2 minus 2 plus 0 is 0. A1 with itself: 1 plus 2 plus 3 is 6. A2 with itself: 1 plus 2 plus 3 is 6. E with itself: 4 plus 2 plus 0 is 6.")
def sums(c):
    page(c, FULL, 3.1)
    lines = sorted(crossed("C3v"), key=lambda t: t[0] == t[1])
    xs = (4.6, 7.2, 9.8)
    for x, (k, n) in zip(xs, HEAD["C3v"], strict=True):
        c.label((x, 7.3), move(n, k), pos="center", color=KIND[n[0]])
    c.text((12.2, 7.3), "sum")
    c.segment((0.4, 6.9), (13.1, 6.9), width=0.9)
    for i, (a, b, parts, total) in enumerate(lines):
        y = 6.35 - 0.98 * i - (0.2 if i > 2 else 0)
        c.label((1.75, y), row(a) + r"\ \text{with}\ " + (r"\text{itself}" if a == b else row(b)), pos="center")
        for x, (k, _), p, q, v in zip(xs, HEAD["C3v"], ROWS["C3v"][a], ROWS["C3v"][b], parts, strict=True):
            c.label((x, y), rf"{k}\cdot({p})({q})", pos="center", size="small")
            c.label((x + 1.12, y), f"={v}", pos="center", size="small", color="mutedtext")
        c.label((12.2, y), str(total), pos="center", color=RIGHT)
    c.segment((0.4, 3.88), (13.1, 3.88), color="muted", width=0.6)
    assert [t[3] for t in lines] == [0, 0, 0, 6, 6, 6] and tint
