"""M2, Chapter 8, fig:mse-book. One foreign atom in 170 x 170 x 170 atoms, as one red dot in a book."""

from _m2_08 import BACK, FILL, FULL, MAIN, MARK, figure, page, say

N = 170
CELL = 5.431e-8                                                        # cm
ATOMS = 8 / CELL**3
assert N**3 == 4913000
assert round(ATOMS / 1e22, 1) == 5.0
assert round(ATOMS / 1e16 / 1e6, 1) == 5.0


@figure("m2-08-one-in-five-million", size=(FULL, 3.0), kind="drawing",
        alt="A thick stack of pages seen a little from the side. The front page is a grey square of 170 rows of dots, and one small place in it is red. A round window beside it shows "
            "this place enlarged: seven rows of seven grey dots with one red dot in the middle.")
def book(c):
    page(c, FULL, 3.0)
    x0, y0, s = 0.8, 0.7, 5.6
    for i in range(12, 0, -1):
        d = 0.07 * i
        c.polygon([(x0 + d, y0 + d), (x0 + s + d, y0 + d), (x0 + s + d, y0 + s + d), (x0 + d, y0 + s + d)], color="muted", width=0.4, fill="white", layer=BACK)
    c.polygon([(x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s)], color="ink", width=0.7, fill="white", layer=FILL)
    p = s / N
    for j in range(N):
        y = y0 + p * (j + 0.5)
        c.path([(x0 + p * 0.5, y), (x0 + s - p * 0.25, y)], color="#9CA3AF", width=0.45, dash=(0.45, 0.4837), layer=MAIN)
    at = (x0 + p * 118.5, y0 + p * 101.5)
    c.circle(at, 0.05, color="#DC2626", width=0.5, fill="#DC2626", layer=MARK)
    u, v, r = 9.9, 4.2, 1.6
    c.circle((u, v), r, color="ink", width=0.9, fill="white", layer=FILL)
    c.circle(at, 0.14, color="ink", width=0.7, fill=None, layer=MARK)
    c.segment((at[0] + 0.14, at[1] + 0.03), (u - r, v), color="ink", width=0.6, layer=MARK)
    for i in range(-4, 5):
        for j in range(-4, 5):
            if (i * i + j * j) ** 0.5 * 0.4 < r - 0.12:
                me = i == j == 0
                c.circle((u + 0.4 * i, v + 0.4 * j), 0.12, color=None, fill="#DC2626" if me else "#9CA3AF", layer=MARK)
    say(c, u, 2.0, "170 pages, 170 rows on each,", "170 dots in a row:", "4,913,000 dots")
