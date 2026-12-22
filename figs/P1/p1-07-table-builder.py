"""P1, Chapter 7, fig:per-table-builder. The table of 118 elements by two rules of filling: n + l, and n only."""

from _p1_07 import BLOCK, order, rows_of

from chb.figlib import FULL, figure, tint

COLOUR = {**BLOCK, "g": "#5B6470"}


@figure("p1-07-table-builder", size=(FULL, 2.7), kind="periodic-table",
        alt="Two tables of small squares. By n plus l the rows have 2, 8, 8, 18, 18, 32 and 32 places. By n only the rows have 2, 8, 18, "
            "32, 50 and 8 places.")
def table_builder(c):
    by_n = order(lambda n, l: (n, l), top=8, deep=5)
    for x0, names, head, right in ((0, None, "by n + ℓ", True), (14.2, by_n, "by n only", False)):
        rows = rows_of(names)
        c.text((x0 + (5.8 if right else 9.0), 0.5), head, pos="center")
        sums = [sum(n for _, n in r) for r in rows]
        assert sums == ([2, 8, 8, 18, 18, 32, 32] if right else [2, 8, 18, 32, 50, 8])
        for p, row in enumerate(rows, 1):
            x, u, y = 0, 0.36, -0.95 * p
            for name, n in row:
                if right and name[1] != "s":
                    x = 32 - sum(k for m, k in row if m[1] != "s" and row.index((m, k)) >= row.index((name, n)))
                for k in range(n):
                    q = x0 + u * (x + k)
                    c.polygon([(q, y), (q + u, y), (q + u, y + 0.66), (q, y + 0.66)], fill=tint(COLOUR[name[1]], 0.72), color=COLOUR[name[1]], width=0.4)
                x += n
            c.text((x0 + u * (32 if right else 50) + 0.25, y + 0.33), str(sums[p - 1]), pos="right")
    c.view(-0.3, 33.8, -6.8, 1.0)
