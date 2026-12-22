"""F4, Chapter 8, fig:chn-growth. The number of alkanes with 1 to 20 carbons, counted here, on a scale that multiplies."""

from functools import cache
from math import comb, log10

from _f4_chain import COUNT, MARK, page

from chb.figlib import FULL, figure


@cache
def branch(n):
    """Branches with n carbons: up to three smaller ones hang on the first carbon."""
    return 1 if n == 0 else three(n - 1, n - 1)


def three(total, most):
    """Ways to take three branches (none counts as one with 0 carbons) with this many carbons, the order does not count."""
    out = 0
    for a in range(min(total, most) + 1):
        for b in range(a + 1):
            d = total - a - b
            if 0 <= d <= b:
                x, y, z = branch(a), branch(b), branch(d)
                out += comb(x + 2, 3) if a == b == d else comb(x + 1, 2) * z if a == b else x * comb(y + 1, 2) if b == d else x * y * z
    return out


def alkanes(n):
    """Cayley's way: the trees with one middle carbon (all four branches smaller than half), and those with a middle bond."""
    half = (n - 1) // 2
    middle = 0
    for a in range(half + 1):
        for b in range(a + 1):
            for d in range(b + 1):
                e = n - 1 - a - b - d
                if 0 <= e <= d:
                    ways, sizes = 1, [a, b, d, e]
                    for s in set(sizes):
                        k = sizes.count(s)
                        ways *= comb(branch(s) + k - 1, k)
                    middle += ways
    pair = comb(branch(n // 2) + 1, 2) if n % 2 == 0 else 0
    return middle + pair


MANY = [alkanes(n) for n in range(1, 21)]
assert MANY == [1, 1, 1, 2, 3, 5, 9, 18, 35, 75, 159, 355, 802, 1858, 4347, 10359, 24894, 60523, 148284, 366319]


@figure("f4-08-growth", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Points for the number of alkanes against the number of carbons, from 1 to 20. Each line of the vertical scale is ten times the "
            "one below. The points rise nearly in a straight line. The points 75 for ten carbons and 366,319 for twenty carbons are marked.")
def growth(c):
    page(c, FULL, 2.7)
    x0, y0, dx, dy = 1.9, 0.95, 0.52, 0.93
    for k in range(7):
        c.segment((x0, y0 + k * dy), (x0 + 20.5 * dx, y0 + k * dy), color="muted" if k else "ink", width=0.5 if k else 0.9)
        c.text((x0 - 0.15, y0 + k * dy), rf"\strut {10 ** k:,}", pos="left", gap=0, color="mutedtext")
    for n, m in enumerate(MANY, 1):
        big = n in (10, 20)
        c.circle((x0 + n * dx, y0 + dy * log10(m)), 0.13 if big else 0.085, n=30, fill=COUNT if big else MARK, color="white", width=0.6)
        if n % 5 == 0 or n == 1:
            c.label((x0 + n * dx, 0.62), str(n), pos="center", tick=True)
    c.text((x0 + 10 * dx + 0.1, y0 + dy * log10(75) - 0.42), r"\strut \textbf{75}", pos="right", gap=0.1, color=COUNT)
    c.text((x0 + 20 * dx - 0.25, y0 + dy * log10(366319) + 0.08), r"\strut \textbf{366,319}", pos="left", gap=0, color=COUNT)
    c.text((x0 + 10 * dx, 0.2), r"\strut carbons", color="mutedtext")
