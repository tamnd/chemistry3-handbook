"""S13, Chapter 10, fig:tre-misconception-more-is-larger. Row 2 as the wrong idea draws it, and as it is measured."""

from _s13 import page
from _s13_10 import CLOUD, RADIUS, ROWS, Z

from chb.figlib import FULL, figure, tint

NAMES = ROWS[2][:7]
SIZES = [RADIUS[s] for s in NAMES]
assert SIZES == sorted(SIZES, reverse=True)


@figure("s13-10-misconception-more-is-larger", size=(FULL, 2.35), kind="drawing",
        alt="Two rows of circles for lithium to fluorine. In the upper row, crossed out, the circles grow from left to right. In the lower row, with a tick, they shrink, and the radii 128, 96, "
            "84, 76, 71, 66 and 57 pm stand under them.")
def two_rows(c):
    page(c, FULL, 2.35)
    for i, s in enumerate(NAMES):
        x = 3.55 + 1.5 * i
        c.circle((x, 4.6), SIZES[6 - i] * 0.0052, fill="white", color="#BE123C", width=0.9, dash="dashed")
        c.circle((x, 1.75), SIZES[i] * 0.0052, fill=tint(CLOUD, 0.55), color="ink", width=0.8)
        c.label((x, 3.35), rf"\mathrm{{{s}}}", pos="center")
        c.label((x, 2.85), str(Z[s]), pos="center", size="footnotesize")
        c.label((x, 0.65), str(SIZES[i]), pos="center", size="footnotesize")
    c.segment((0.35, 4.4), (0.75, 4.8), color="#BE123C", width=2.0)
    c.segment((0.35, 4.8), (0.75, 4.4), color="#BE123C", width=2.0)
    c.text((1.0, 4.6), "wrong", pos="right")
    c.path([(0.3, 1.75), (0.48, 1.55), (0.8, 2.0)], color="#0F6868", width=2.0)
    c.text((1.0, 1.75), "right", pos="right")
    c.text((2.35, 2.85), "electrons", pos="left", size="footnotesize")
    c.text((2.35, 0.65), "radius (pm)", pos="left", size="footnotesize")
