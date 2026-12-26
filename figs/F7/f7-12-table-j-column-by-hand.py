"""F7, Chapter 12, fig:brk-by-hand. The row T1u of the octahedron on its way to the square, with all steps."""

from _f7 import move
from _f7_12 import HEAD, MIRROR, ROWS, TURN, colour, group, page, row, square, way
from _f7_groups import CLASS, close

from chb.figlib import FULL, figure


@figure("f7-12-table-j-column-by-hand", size=(FULL, 3.3), kind="drawing",
        alt="A sheet with ten columns for the ten kinds of moves of the square. The first line copies the characters of T1u: 3, 1, minus 1, minus 1, minus 1, minus 3, minus 1, 1, 1, 1. Then the row A2u of the square, the products with the number of moves, which add up to 16, and 16 divided by 16 gives 1. The same follows for the row Eu, with the sum 16 and the result 1.")
def sheet(c):
    page(c, FULL, 3.3)
    heads = HEAD["D4h"]
    x0, w = 2.05, 0.88
    copy = [next(v for m, v in zip(CLASS["Oh"], ROWS["Oh"]["T1u"], strict=True) if any(close(g[0], n) for n in m)) for g in CLASS["D4h"]]
    lines = [(7.75, None, "ink"), (6.95, "T1u", TURN)]
    for y, _, _ in lines:
        c.segment((0.2, y - 0.4), (13.3, y - 0.4), color="muted", width=0.6)
    c.label((0.9, 7.75), group("D4h"), pos="center")
    for k, (n, m) in enumerate(heads):
        c.label((x0 + (k + 0.5) * w, 7.75), move(m, n), pos="center", size="small", color=colour(m))
        c.label((x0 + (k + 0.5) * w, 6.95), str(copy[k]), pos="center", color=TURN)
    c.label((0.9, 6.95), row("T1u"), pos="center", color=TURN)
    c.text((11.0, 6.95), "copy", pos="right", gap=0, size="small", color="mutedtext")
    for r, y in (("A2u", 5.8), ("Eu", 3.2)):
        square(c, (0.2, y - 1.95), (13.3, y + 0.45), color=None, fill="#F8FAFC")
        total = 0
        c.label((0.9, y), row(r), pos="center", color=MIRROR)
        c.text((0.9, y - 0.75), "multiply", size="small", color="mutedtext")
        for k, (n, _) in enumerate(heads):
            q = n * ROWS["D4h"][r][k] * copy[k]
            total += q
            c.label((x0 + (k + 0.5) * w, y), str(ROWS["D4h"][r][k]), pos="center", color=MIRROR)
            c.label((x0 + (k + 0.5) * w, y - 0.75), str(q), pos="center")
        c.segment((x0, y - 1.08), (x0 + 10 * w, y - 1.08), color="muted", width=0.7)
        assert total == 16
        c.label((x0 + 10 * w, y - 1.5), rf"\text{{add: }}\; {total}", pos="left", gap=0)
        c.label((11.0, y - 1.5), rf"\tfrac{{{total}}}{{16}} = {total // 16}", pos="right", gap=0)
    assert way("Oh", "T1u", "D4h") == {"A2u": 1, "Eu": 1}
    c.label((6.7, 0.5), row("T1u") + r" \;\to\; " + row("A2u") + " + " + row("Eu") + r", \qquad 3 = 1 + 2", pos="center", color=TURN)
