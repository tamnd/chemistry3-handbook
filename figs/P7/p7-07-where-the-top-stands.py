"""P7, Chapter 7, fig:btv-where-the-top-stands. One tilt, three places of the top."""

from _p7 import STRUT, page
from _p7_07 import draw_hill, heights

from chb.figlib import FULL, figure

ALPHA = (0.2, 0.5, 0.8)
DOWN = [round(50 - heights(0.2, a)[1], 1) for a in ALPHA]
assert DOWN == [15.4, 9.6, 3.9]


@figure("p7-07-where-the-top-stands", size=(FULL, 2.8), kind="graph",
        alt="Three hills after the left side went down by 19.3 kilojoules for each mole, each with its dashed hill at rest. In the first the top "
            "stands near the left side and goes down by 15.4, the transfer coefficient is 0.2. In the second it stands in the middle and goes down "
            "by 9.6. In the third it stands near the right side and goes down by only 3.9, the coefficient is 0.8.")
def stands(c):
    page(c, FULL, 2.8)
    for k, (a, down) in enumerate(zip(ALPHA, DOWN, strict=True)):
        x0, at = 0.45 + 4.35 * k, 0.24 + 0.52 * a

        def put(x, e, x0=x0):
            return x0 + 3.9 * x, 2.45 + 0.053 * e
        draw_hill(c, put, 0.0, a, at=at, color="muted", width=0.9, dash="dashed", ends=False)
        draw_hill(c, put, 0.2, a, at=at)
        c.text(put(at, 50), STRUT + f"top down by {down}", pos="above", gap=4)
        c.arrow(put(0.07, 0), put(0.07, -19.3), width=0.9)
        c.text(put(0.0, 1), STRUT + "19.3", pos="above right", gap=1)
        c.text((x0 + 1.95, 0.6), STRUT + rf"$\alpha = {a}$", pos="center")
