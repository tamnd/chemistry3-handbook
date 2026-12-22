"""P1, Chapter 7, fig:per-opening. The periodic table with no names in it: only the places, and the number in each row."""

from _p1_07 import ACC, NOBLE, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el
from chb.figlib.ptable import cell


@figure("p1-07-opening", size=(FULL, 3.0), kind="periodic-table",
        alt="The periodic table as empty cells. At the right of the seven rows stand the numbers of places: 2, 8, 8, 18, "
            "18, 32 and 32. In the last two rows 15 of the 32 places stand below the table.")
def opening(c):
    count, below = {p: 0 for p in range(1, 8)}, {p: 0 for p in range(1, 8)}
    for s in el.SYMBOLS:
        (x, y), p = cell(s), ch.period(s)
        count[p] += 1
        out = ch.group(s) is None
        below[p] += out
        c.polygon([(x - 0.46, y - 0.46), (x + 0.46, y - 0.46), (x + 0.46, y + 0.46), (x - 0.46, y + 0.46)],
                  fill=tint(ACC, 0.72) if out else tint(ACC, 0.9), color="muted", width=0.5)
    assert list(count.values()) == [2, 8, 8, 18, 18, 32, 32] == [b - a for a, b in zip(NOBLE, NOBLE[1:], strict=False)]
    assert below[6] == below[7] == 15
    for p, n in count.items():
        c.label((18.7, -p), str(n), pos="right", color=ACC)
        if p > 5:
            c.segment((2.62, -p), (3.38, -p), width=0.8, color=ACC)
            c.label((18.7, -p - 2 - 0.45), rf"{below[p]}\ \mathrm{{of\ the}}\ {n}", pos="right", size="footnotesize")
    c.text((19.4, -0.05), "places", pos="center")
    c.text((7.5, -1.55), "Who chose these numbers?", pos="center")
    c.view(0.2, 22.3, -10.1, 0.5)
