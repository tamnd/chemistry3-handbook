"""P1, Chapter 7, fig:per-row-lengths. Each row as a chain of subshells, from one s subshell to the next."""

from _p1_07 import BLOCK, rows_of

from chb.figlib import FULL, figure, tint


@figure("p1-07-row-lengths", size=(FULL, 2.9), kind="drawing",
        alt="Seven rows of small squares in colours. Row 1: 1s, 2 places. Row 2: 2s, 2p, 8. Row 3: 3s, 3p, 8. Row 4: 4s, 3d, 4p, 18. "
            "Row 5: 5s, 4d, 5p, 18. Row 6: 6s, 4f, 5d, 6p, 32. Row 7: 7s, 5f, 6d, 7p, 32.")
def row_lengths(c):
    u, h, sums = 0.33, 0.5, []
    for p, row in enumerate(rows_of(), 1):
        x, y = 0.0, -1.15 * p
        for name, n in row:
            for k in range(n):
                c.polygon([(x + u * k, y), (x + u * (k + 1), y), (x + u * (k + 1), y + h), (x + u * k, y + h)],
                          fill=tint(BLOCK[name[1]], 0.72), color=BLOCK[name[1]], width=0.6)
            c.label((x + u * n / 2, y + h), rf"\mathrm{{{name}}}", pos="above", size="footnotesize", gap=2, tick=True)
            x += u * n + 0.12
        sums.append(sum(n for _, n in row))
        c.text((-0.3, y + h / 2), str(p), pos="left", size="small", color="muted")
        c.text((x + 0.1, y + h / 2), " + ".join(str(n) for _, n in row) + (f" = {sums[-1]}" if len(row) > 1 else ""), pos="right")
    assert sums == [2, 8, 8, 18, 18, 32, 32]
    c.text((-0.3, 0.2), "row", pos="left", size="small", color="muted")
    c.view(-1.0, 14.2, -8.2, 0.4)
