"""P1, Chapter 7, fig:per-stairs-down. The steps from an element to the one below it, in the long table."""

from _p1_07 import BLOCK, WARM, rows_of

from chb.figlib import FULL, figure, tint

LEFT = {"s": 0, "f": 2, "d": 16, "p": 26}


@figure("p1-07-stairs-down", size=(FULL, 2.7), kind="periodic-table",
        alt="The long table of 32 columns with arrows from an element to the one below. In the s block 3 to 11 is 8, 11 to 19 is 8, 19 to 37 is 18 and 37 to 55 is 18. In the p "
            "block 5 to 13 is 8, 13 to 31 is 18, 31 to 49 is 18 and 49 to 81 is 32. In the d block 22 to 40 is 18 and 40 to 72 is 32. In the f block 63 to 95 is 32.")
def stairs_down(c):
    u, h, z, at = 0.42, 0.62, 0, {}
    for p, row in enumerate(rows_of(), 1):
        for name, n in row:
            for k in range(n):
                z += 1
                at[z] = (u * (LEFT[name[1]] + k + 0.5), -0.95 * p, name[1])
    marked = ((3, 11, 19, 37, 55, 87), (5, 13, 31, 49, 81, 113), (22, 40, 72, 104), (63, 95))
    show = {m for chain in marked for m in chain}
    for q, (x, y, b) in at.items():
        c.polygon([(x - u / 2, y), (x + u / 2, y), (x + u / 2, y + h), (x - u / 2, y + h)], fill=tint(BLOCK[b], 0.4 if q in show else 0.85), color=BLOCK[b], width=0.4)
        if q in show:
            c.text((x, y + h / 2), str(q), pos="center", size="footnotesize")
    steps = []
    for chain in marked:
        for a, b in zip(chain, chain[1:], strict=False):
            (xa, ya, _), (xb, yb, _) = at[a], at[b]
            assert xa == xb and abs(ya - yb - 0.95) < 1e-9
            c.text((xa + 0.3, ya - 0.17), f"+{b - a}", pos="right", gap=0, size="footnotesize", color=WARM)
            c.arrow((xa, ya), (xa, yb + h), width=1.2, color=WARM)
            steps.append(b - a)
    assert steps == [8, 8, 18, 18, 32, 8, 18, 18, 32, 32, 18, 32, 32, 32]
    c.view(-0.1, 13.6, -6.8, -0.2)
