"""P1, Chapter 7, fig:per-world-of-three. The first five rows of a table in which an orbital takes three electrons."""

from _p1_07 import BLOCK, WARM, fill, rows_of

from chb.figlib import FULL, figure, tint


@figure("p1-07-world-of-three", size=(FULL, 2.2), kind="periodic-table",
        alt="Five rows of squares with 3, 12, 12, 27 and 27 places. The s block has 3 columns, the d block 15 and the p block 9. Element 11 is marked. It stands in the p block of row 2, four places before the end.")
def world_of_three(c):
    rows, z, u, h = rows_of(rooms=3)[:5], 0, 0.42, 0.62
    assert [sum(n for _, n in r) for r in rows] == [3, 12, 12, 27, 27] and fill(11, rooms=3) == {"1s": 3, "2s": 3, "2p": 5}
    for p, row in enumerate(rows, 1):
        y, first = -0.85 * p, z + 1
        for name, n in row:
            x0 = {"s": 0, "d": 3, "p": 18}[name[1]]
            for k in range(n):
                z += 1
                x = u * (x0 + k)
                hit = z == 11
                c.polygon([(x, y), (x + u, y), (x + u, y + h), (x, y + h)], fill=WARM if hit else tint(BLOCK[name[1]], 0.72), color=BLOCK[name[1]], width=0.5)
                if hit:
                    c.text((x + u / 2, y + h), "11", pos="above", gap=2, size="small", color=WARM)
            if p == 5:
                c.label((u * (x0 + n / 2), y), rf"\mathrm{{{name[1]}}}", pos="below", gap=3)
        c.text((-0.15, y + h / 2), str(first), pos="left", size="small")
        c.text((u * 27 + 0.15, y + h / 2), str(z), pos="right", size="small")
        assert z == (3, 15, 27, 54, 81)[p - 1]
    c.view(-0.8, 12.4, -4.95, 0.2)
