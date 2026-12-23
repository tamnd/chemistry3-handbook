"""S2, Chapter 8, fig:six-problem-odd-one-out. Which star does not have six arms?"""

from _s2 import CM, INK, Art, box, number, page
from _s2_08 import LONG, flake, pointed

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-08-problem-odd-one-out", size=(FULL, 3.6), kind="drawing",
        alt="Three rows with three stars each, A, B and C. Row 1: six arms, five arms, six arms. Row 2: six points, six points, eight points. "
            "Row 3: four arms, six arms, six arms.")
def problem_odd_one_out(c):
    page(c, FULL, 3.6)
    h = (CM * 3.6 - 0.1 - 0.4) / 3
    a = Art(c)
    kinds = ((6, 5, 6), (6, 6, 8), (4, 6, 6))
    for row in range(3):
        y = 0.05 + (2 - row) * (h + 0.2)
        number(c, (0.5, y + h / 2), row + 1)
        for k in range(3):
            x = 1.15 + 4.12 * k
            a.shape(box(x, y, x + 3.94, y + h, 0.25), "#FFFFFF", "#C9B99C", 1.2)
            c.text((x + 0.42, y + h - 0.45), rf"\textbf{{{'ABC'[k]}}}", size="LARGE", color=INK)
            s, n = Art(c, (x + 2.1, y + h / 2), 1.12), kinds[row][k]
            if row == 1:
                pointed(s, n, 1.12, deep=0.55, fill="#5B8FCB", edge="#2C4A78")
            else:
                flake(s, LONG if row == 0 else [(0.0, 0.7, 0.2, 0.0), (0.7, 0.75, 0.2, 0.3), (0.75, 1.12, 0.2, 0.0)], n, fill="#D6EDF8", edge="#3F78B5")
