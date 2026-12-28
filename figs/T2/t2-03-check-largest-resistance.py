"""T2, Chapter 3, fig:cdc-check-largest-resistance. Three walls as rows of resistances with invented numbers."""

from _t2_03 import BRICK, FULL, STEEL, STILL, figure, graph, page, rect, says, words


@figure("t2-03-check-largest-resistance", size=(FULL, 2.3), kind="graph",
        alt="Three rows of three boxes. Wall 1 has 0.1, 0.2 and 0.7. Wall 2 has 0.4, 0.4 and 0.2. Wall 3 has 0.05, 0.9 and 0.05.")
def views(c):
    page(c, FULL, 2.3)
    x0, s = 1.9, 10.6
    for k, row in enumerate(((0.1, 0.2, 0.7), (0.4, 0.4, 0.2), (0.05, 0.9, 0.05))):
        y = 4.4 - 1.45 * k
        words(c, 1.7, y + 0.4, f"wall {k + 1}", pos="left")
        x = x0
        for r, ink, name in zip(row, (BRICK, STILL, STEEL), "abc", strict=True):
            rect(c, x, y, x + r * s, y + 0.8, colour=ink, fill=ink, k=0.72, width=1.0)
            words(c, x + r * s / 2, y + 0.4, name)
            words(c, x + r * s / 2, y - 0.25, f"{r:g}", colour="mutedtext")
            x += r * s
    words(c, x0, 0.35, "lengths in m² K/W", pos="right", colour="mutedtext")
    says(c, 13.2, 0.35, "invented")
