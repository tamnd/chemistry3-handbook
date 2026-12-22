"""F1, Chapter 2, fig:lgs-times-or-plus. From pH 6 to pH 3: three steps, and at each step ten times more hydrogen ions."""

from _f1_02 import BLUE, GREEN, RED, arc

from chb.figlib import FULL, figure, tint

ROWS = ((6, 1), (5, 10), (4, 100), (3, 1000))
assert all(n == 10 ** (6 - p) for p, n in ROWS)


@figure("f1-02-times-or-plus", size=(FULL, 2.1), kind="graph",
        alt="Four boxes for pH 6, 5, 4 and 3 with 1, 10, 100 and 1,000 dots. An arrow with times ten leads from each box to the next.")
def times_or_plus(c):
    side = 3.2
    for i, (p, n) in enumerate(ROWS):
        x = 0.3 + 5.6 * i
        c.polygon([(x, 1.6), (x + side, 1.6), (x + side, 1.6 + side), (x, 1.6 + side)], fill=tint(BLUE, 0.9), color=BLUE, width=0.9)
        cols, rows = {1: (1, 1), 10: (5, 2), 100: (10, 10), 1000: (40, 25)}[n]
        for j in range(n):
            c.circle((x + side * (j % cols + 0.5) / cols, 1.6 + side * (j // cols + 0.5) / rows), 0.03 if n == 1000 else 0.07, n=12, color=RED,
                     fill=RED, width=0.2)
        c.label((x + side / 2, 0.6), rf"\mathrm{{pH}}\ {p}", pos="center", color=GREEN)
        if i < 3:
            arc(c, x + side / 2, x + side / 2 + 5.4, 5.2, 1.0)
            c.label((x + side / 2 + 2.8, 6.4), r"\times 10", pos="above", gap=2, color=RED)
