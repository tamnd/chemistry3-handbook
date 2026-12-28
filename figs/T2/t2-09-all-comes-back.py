"""T2, Chapter 9, fig:dst-all-comes-back. All goes back: the steps between the curve and the diagonal."""

from _t2 import says
from _t2_09 import FULL, X_B, X_D, dot, minimum_stages, page, square, vapour, words
from _t2_numbers import liquid

from chb.figlib import figure


@figure("t2-09-all-comes-back", size=(FULL, 3.45), kind="graph",
        alt="The square with the curve and the diagonal. Seven large steps go from 0.95 down to below 0.05, across to the curve and down to "
            "the diagonal.")
def views(c):
    page(c, FULL, 3.45)
    g = square(c, 1.4, 1.4, 6.5)
    pts, x, corners = [(X_D, X_D)], X_D, []
    while x > X_B:
        y, x = x, liquid(x)
        corners.append((x, y))
        pts += [(x, y), (x, x)]
    assert len(corners) == 7 and round(vapour(corners[0][0]), 6) == X_D
    c.path([g(*p) for p in pts], color="ink", width=1.4)
    for i, p in enumerate(corners, 1):
        dot(c, g(*p), r=0.075)
        words(c, g(*p)[0] - (0.0 if i == 7 else 0.12), g(*p)[1] + (0.27 if i == 7 else 0.2), str(i), pos="center" if i == 7 else "left")
    for x in (X_D, X_B):
        dot(c, g(x, x), r=0.075)
    says(c, 13.2, 7.9, "computed")
    words(c, 8.6, 6.6, ["nothing in, nothing out,", "all of it goes round"], pos="right")
    words(c, 8.6, 5.2, f"{minimum_stages():.1f} steps", pos="right")
    words(c, 8.6, 4.4, ["No column with these", "stages needs fewer."], pos="right")
