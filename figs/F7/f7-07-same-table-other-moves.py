"""F7, Chapter 7, fig:apt-same-table. A windmill with three half turns and ammonia with three mirrors have the same numbers."""

from _f7_01 import windmill
from _f7_04 import hydrogen
from _f7_07 import DARK, MIRROR, PLACE, ROWS, SAME, TURN, group, mark, numbers, page, polar, row

from chb.figlib import FULL, figure


@figure("f7-07-same-table-other-moves", size=(FULL, 2.4), kind="drawing",
        alt="At the left a windmill with three wings and three blue axes in its plane, each with the sign of a half turn. At the right ammonia from above with three broken orange lines for its mirrors. Between them one table with three rows. Above it stand the classes of the windmill, E, two C3, three C2, and under it those of ammonia, E, two C3, three sigma v.")
def same(c):
    page(c, FULL, 2.4)
    assert ROWS["D3"] == ROWS["C3v"]
    at = (2.2, 3.35)
    for a in (90, 210, 330):
        c.segment(polar(2.0, a, at), polar(1.55, a + 180, at), color=TURN, width=1.1)
        mark(c, polar(2.12, a, at), 2, 0.17)
    windmill(c, at, 1.45)
    mark(c, at, 3, 0.2)
    at = (11.2, 3.35)
    for a in PLACE:
        c.segment(polar(2.1, a, at), polar(1.6, a + 180, at), color=MIRROR, width=1.3, dash="dashed")
    hydrogen(c, at, 1.35, size=0.3)
    x, y, w = 5.35, 4.35, 1.0
    rows = list(ROWS["D3"].values())
    numbers(c, x, y, rows, cell=(w, 0.68), heads=("E", "2C_3", "3C_2"), side=[row(r) for r in ROWS["D3"]], head_colours=(SAME, TURN, TURN))
    c.segment((x - w, y - 2.04), (x + 3 * w, y - 2.04), width=0.8, color=DARK)
    for k, (word, color) in enumerate((("E", SAME), ("2C_3", TURN), (r"3\sigma_\mathrm{v}", MIRROR))):
        c.label((x + (k + 0.5) * w, y - 2.42), word, pos="center", color=color)
    c.label((2.2, 0.5), group("D3"), pos="center", size="large")
    c.label((11.2, 0.5), group("C3v"), pos="center", size="large")
