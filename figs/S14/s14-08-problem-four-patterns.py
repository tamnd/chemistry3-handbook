"""S14, Chapter 8, fig:met-problem-four-patterns. Four patterns of equal balls with 2, 3, 4 and 6 neighbours."""

import math

from _s14_08 import COPPER, IRON, STRUT, ball, packed, page, square

from chb.figlib import FULL, figure

D = 0.62


@figure("s14-08-problem-four-patterns", size=(FULL, 1.75), kind="crystal",
        alt="Four patterns of equal balls with one marked ball each. In A the balls touch in single rows with free space between the rows. In B they make rings with a hole in each. In C they "
            "stand in square rows. In D each ball lies in the hollows between others.")
def problem_four_patterns(c):
    page(c, FULL, 1.75)
    a = [(0.6 + D * j, 1.35 + 0.93 * i) for i in range(3) for j in range(5)]
    comb = []                                                      # the packed places without the middle of each ring
    for i in range(4):
        for j in range(5):
            if (j - i // 2 + 2 * (i % 2) + i // 2 * 0) % 3 != 2:
                comb.append((i, j))
    x0 = 3.95
    grid = {(i, j): (x0 + D * (j + 0.5 * i), 1.35 + D * math.sqrt(3) / 2 * i) for i in range(-1, 6) for j in range(-4, 8)}
    b = [p for (i, j), p in grid.items() if (i - j) % 3 != 2 and x0 - 0.05 < p[0] < x0 + 4.6 * D and 0 <= i <= 4 - 1]
    s = square(7.55, 1.35, 4, 4, D)
    d = packed(10.55, 1.35, 4, 4, D)
    for k, (at, name, n) in enumerate(((a, "A", 2), (b, "B", 3), (s, "C", 4), (d, "D", 6))):
        near = {p: sum(abs(math.dist(p, q) - D) < 1e-6 for q in at) for p in at}
        mx, my = sum(p[0] for p in at) / len(at), sum(p[1] for p in at) / len(at)
        full = [p for p in at if near[p] == n]
        mark = min(full, key=lambda p: math.dist(p, (mx, my)))
        for p in at:
            ball(c, p, D / 2, COPPER if p == mark else IRON)
        c.text((mx, 0.42), STRUT + name)
