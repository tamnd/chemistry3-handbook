"""S13, Chapter 10, fig:tre-problem-four-circles. Four atoms to one scale without names, and the four cards."""

from _s13 import page, tile
from _s13_10 import CLOUD, RADIUS, Z

from chb.figlib import FULL, figure, tint

ORDER = ("Na", "F", "K", "Cl")                      # A, B, C, D
assert [RADIUS[s] for s in ORDER] == [166, 57, 203, 102]


@figure("s13-10-problem-four-circles", size=(FULL, 1.95), kind="drawing",
        alt="Four grey circles to one scale. A is large, B is the smallest, C is the largest, and D is between B and A. Beside them stand four cards: fluorine 9, sodium 11, "
            "chlorine 17 and potassium 19.")
def circles(c):
    page(c, FULL, 1.95)
    x = 0.35
    for name, s in zip("ABCD", ORDER, strict=True):
        r = RADIUS[s] * 0.0084
        x += r
        c.circle((x, 2.75), r, fill=tint(CLOUD, 0.55), color="ink", width=0.7)
        c.text((x, 0.55), name, pos="center")
        x += r + 0.35
    for i, s in enumerate(sorted(ORDER, key=Z.get)):
        tile(c, 10.6 + 1.35 * (i % 2), 2.6 - 1.55 * (i // 2), s, None, top=str(Z[s]), w=1.15, h=1.35)
