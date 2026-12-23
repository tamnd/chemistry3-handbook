"""S13, Chapter 7, fig:roo-twice-the-square. The rooms of a shell as tiles of a square: 1, 1 + 3, 1 + 3 + 5."""

from _s13 import electron, page
from _s13_07 import SUB

from chb.figlib import FULL, figure, tint


@figure("s13-07-twice-the-square", size=(FULL, 2.05), kind="drawing",
        alt="Three squares of tiles with two electrons on each tile. The first has 1 tile. The second has 2 times 2 tiles: one s tile and three p tiles around "
            "its corner. The third has 3 times 3 tiles, with five more d tiles around the corner. Below: 2 times 1, 2 times 4, 2 times 9.")
def squares(c):
    page(c, FULL, 2.05)
    u = 1.18
    for n, x in ((1, 1.2), (2, 4.4), (3, 8.9)):
        for i in range(n):
            for j in range(n):
                kind = "spd"[max(i, j)]
                p, q = x + u * i, 1.35 + u * j
                c.path([(p, q), (p + u, q), (p + u, q + u), (p, q + u)], closed=True, color=SUB[kind], width=1.1, fill=tint(SUB[kind], 0.84))
                c.label((p + 0.22, q + u - 0.24), rf"\mathrm{{{kind}}}", pos="center", size="footnotesize", tick=True)
                electron(c, p + 0.42, q + 0.42, 0.13)
                electron(c, p + 0.8, q + 0.42, 0.13)
        c.label((x + u * n / 2, 0.9), rf"{n} \times {n} = {n * n}", pos="center")
        c.label((x + u * n / 2, 0.35), rf"2 \times {n * n} = {2 * n * n}", pos="center")
