"""P4, Chapter 10, fig:whl-tree. Four rounds of a chain that only turns and of a chain that branches."""

from _p4_10 import BACK, FORWARD, FULL, page, tint

from chb.figlib import figure


@figure("p4-10-tree-against-line", size=(FULL, 2.9), kind="drawing",
        alt="Left, one carrier in each of five rows under each other. Right, a tree with 1, 2, 4, 8 and 16 carriers in the rows. In the middle "
            "stand the rounds from 0 to 4.")
def tree(c):
    page(c, FULL, 2.9)
    ys = [5.8 - 1.2 * i for i in range(5)]
    c.text((1.4, 6.75), "it only turns", pos="center", color=FORWARD)
    c.text((8.6, 6.75), "it branches", pos="center", color=BACK)
    c.text((3.4, 6.75), "round", pos="center", color="muted")
    spot = lambda i, k: (8.6 + 8.2 * ((k + 0.5) / 2**i - 0.5), ys[i])
    for i, y in enumerate(ys):
        c.text((3.4, y), str(i), pos="center", color="muted")
        if i:
            c.segment((1.4, ys[i - 1]), (1.4, y), color=tint(FORWARD, 0.4), width=1.2)
        for k in range(2**i):
            if i:
                c.segment(spot(i - 1, k // 2), spot(i, k), color=tint(BACK, 0.5), width=0.9)
    for i, y in enumerate(ys):
        c.point((1.4, y), color=FORWARD, r=3.2)
        c.text((0.7, y), "1", pos="center", color=FORWARD)
        for k in range(2**i):
            c.point(spot(i, k), color=BACK, r=3.2)
        c.text((13.2, y), str(2**i), pos="center", color=BACK)
