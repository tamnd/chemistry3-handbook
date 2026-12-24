"""F7, Chapter 5, fig:mtx-ammonia-six. The six moves of ammonia for the arrows x and y."""

from _f7 import MIRROR, TURN, around, page
from _f7_05 import PLACE, SIX, TEX, TWO, ammonia, colour, matrix, polar

from chb.figlib import FULL, figure

BY = {"C3": 120, "C3^2": 240}


@figure("f7-05-moves-of-ammonia-as-matrices", size=(FULL, 2.9), kind="drawing",
        alt="Two rows with three moves each. Above E, C 3 and C 3 squared, below the three mirrors. Each has a small picture of ammonia from above with a blue bent arrow or an orange broken line, and a square of four numbers beside it. In the turns the two numbers on the diagonal are equal. In the mirrors they are opposite.")
def six(c):
    page(c, FULL, 2.9)
    for k, name in enumerate(SIX):
        x, y = 1.1 + 4.4 * (k % 3), 5.2 - 3.55 * (k // 3)
        if name[0] == "s":
            a = PLACE[int(name[1]) - 1]
            c.segment(polar(0.9, a, (x, y)), polar(0.95, a + 180, (x, y)), color=MIRROR, width=1.3, dash="dashed")
        ammonia(c, (x, y), 0.68, 0, 0.17, letters=True)
        if name in BY:
            around(c, (x, y), 0.4, 8, BY[name] - 16, TURN)
        c.label((x + 2.4, y + 1.05), TEX[name], pos="center", color=colour(name))
        matrix(c, (x + 2.4, y - 0.05), TWO[name], cell=(0.76, 0.76))
        m = TWO[name]
        assert abs(m[0, 0] - (m[1, 1] if name[0] != "s" else -m[1, 1])) < 1e-9
