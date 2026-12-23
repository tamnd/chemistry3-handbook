"""P4, Chapter 3, fig:hon-grid-by-hand. Nine sums of squares for run 26."""

from _p4_03 import C26, FORWARD, FULL, HIDDEN, T26, left, page, tint

from chb.figlib import figure

KS, CS = (0.0900, 0.0914, 0.0930), (338, 340, 342)
Q = [[float(((C26 - left(T26, a, k)) ** 2).sum()) for a in CS] for k in KS]
assert [f"{q:.1f}" for row in Q for q in row] == ["17.3", "45.0", "96.9", "12.8", "2.9", "16.7", "101.2", "49.8", "21.7"]


@figure("p4-03-grid-by-hand", size=(FULL, 2.1), kind="graph",
        alt="A table with three rows for k and three columns for c0, 338, 340 and 342. Row 0.0900: 17.3, 45.0, 96.9. Row 0.0914: 12.8, 2.9, 16.7. "
            "Row 0.0930: 101.2, 49.8, 21.7. The cell with 2.9 in the middle is marked, and a finer grid is drawn around it.")
def grid(c):
    page(c, FULL, 2.1)
    x0, y0, w, h = 2.6, 0.35, 2.1, 1.1
    c.label((0.2, 4.05), "k\\ \\mathrm{(1/min)}", pos="right", gap=0)
    for j, a in enumerate(CS):
        c.label((x0 + (j + 0.5) * w, 4.05), f"c_0 = {a}" if j == 0 else str(a), pos="center")
    for i, k in enumerate(KS):
        y = y0 + (2 - i) * h
        c.label((1.9, y + h / 2), f"{k:.4f}", pos="center")
        for j in range(3):
            q, x = Q[i][j], x0 + j * w
            best = q == min(min(r) for r in Q)
            c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, width=0.6, color="muted",
                   fill=tint(FORWARD, 0.7) if best else tint(HIDDEN, 1 - 0.5 * min(1, q / 110)))
            c.label((x + w / 2, y + h / 2), f"{q:.1f}", pos="center")
    # the next grid
    c.arrow((9.05, 2.0), (9.7, 2.0), width=1.2, color=FORWARD)
    for i in range(4):
        c.segment((9.95 + i * 0.9, 0.7), (9.95 + i * 0.9, 3.4), color=FORWARD, width=0.8)
        c.segment((9.95, 0.7 + i * 0.9), (12.65, 0.7 + i * 0.9), color=FORWARD, width=0.8)
    c.text((11.3, 4.05), "the next grid", pos="center", color=FORWARD)
