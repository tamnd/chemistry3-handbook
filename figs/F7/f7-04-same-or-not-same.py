"""F7, Chapter 4, fig:mtb-same. The table of ammonia: where the order of two moves does not count."""

from _f7 import RIGHT, page
from _f7_04 import SIX, grid, product, then, tint

from chb.figlib import WIDE, figure


@figure("f7-04-same-or-not-same", size=(WIDE, 2.35), kind="drawing",
        alt="The table of the six moves of ammonia. Eighteen boxes are green: the first row, the first column, the four boxes of the two turns with each other, and the three boxes of each mirror with itself. The other eighteen are white. The diagonal from the upper left to the lower right is a thin line.")
def same(c):
    page(c, WIDE, 2.35)
    entries = product(SIX)
    ok = {(i, j) for i, q in enumerate(SIX) for j, r in enumerate(SIX) if then(q, r) == then(r, q)}
    assert len(ok) == 18
    box = grid(c, 1.6, 5.75, SIX, entries, 0.78, shade=lambda i, j, n: tint(RIGHT, 0.75) if (i, j) in ok else None)
    a, b = box(0, 0), box(5, 5)
    c.segment((a[0] - 0.39, a[1] + 0.39), (b[0] + 0.39, b[1] - 0.39), color="muted", width=0.6, dash="dotted", layer=1)
    for y, fill, word in ((3.9, tint(RIGHT, 0.75), "both orders give the same: 18"), (3.1, "white", "the order counts: 18")):
        c.path([(7.5, y - 0.2), (7.9, y - 0.2), (7.9, y + 0.2), (7.5, y + 0.2)], closed=True, color="muted", fill=fill, width=0.6)
        head, tail = word.rsplit(" ", 1)
        c.text((8.05, y), tail + (" the same" if "both" in head else " not"), pos="right", size="small", tick=True, gap=0)
