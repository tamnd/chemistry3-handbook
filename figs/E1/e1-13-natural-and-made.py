"""E1, Chapter 13, fig:cla-natural-and-made. An orange and a factory lead to one molecule of vitamin C."""

from _e1 import page
from _e1_13 import FRONT, GREY, note, quad

from chb.figlib import FULL, figure, tint
from chb.figlib import molecules as mo

VITAMIN = mo.structure("structures/ascorbic-acid.yaml")
BOND = 0.72


@figure("e1-13-natural-and-made", size=(FULL, 2.0), kind="structure",
        alt="Left an orange, right a factory. An arrow goes from each to the same skeletal formula of vitamin C in the middle, with the words vitamin "
            "C, C6H8O6.")
def ways(c):
    page(c, FULL, 2.0)
    c.circle((1.6, 2.9), 0.95, color=FRONT, width=1.2, fill=tint("#F59E0B", 0.35))
    c.path([(1.6, 3.85), (1.75, 4.35)], color="ink", width=1.4)
    c.path([(1.75, 4.2), (2.15, 4.5), (2.55, 4.3), (2.15, 4.1)], closed=True, color="#15803D", width=0.9, fill=tint("#15803D", 0.4))
    c.path([(10.7, 1.95), (10.7, 3.3), (11.4, 3.75), (11.4, 3.3), (12.1, 3.75), (12.1, 3.3), (12.8, 3.75), (12.8, 1.95)], closed=True, color=GREY,
           width=1.1, fill=tint(GREY, 0.7))
    quad(c, 10.85, 3.42, 11.1, 4.4, color=GREY, width=1.0, fill=tint(GREY, 0.5))
    for x in (11.05, 11.65, 12.25):
        quad(c, x, 2.4, x + 0.3, 2.75, color=GREY, width=0.7, fill="white")
    xs, ys = [p[0] for p in VITAMIN.xy], [p[1] for p in VITAMIN.xy]
    mid = (6.75, 2.95)
    first = (mid[0] + BOND * (VITAMIN.xy[0][0] - (min(xs) + max(xs)) / 2), mid[1] + BOND * (VITAMIN.xy[0][1] - (min(ys) + max(ys)) / 2))
    mo.skeletal(c, VITAMIN, at=first, bond=BOND)
    c.arrow((2.8, 2.9), (4.0, 2.9), width=1.2)
    c.arrow((10.5, 2.9), (9.35, 2.9), width=1.2)
    note(c, 1.6, 0.75, "from the fruit", "center")
    note(c, 11.75, 0.75, "from a factory", "center")
    note(c, mid[0], 0.75, r"vitamin C, $\mathrm{C_6H_8O_6}$", "center")
