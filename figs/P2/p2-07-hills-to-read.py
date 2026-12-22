"""P2, Chapter 7, fig:cat-hills-to-read. Two drawn profiles for the questions about wrong ideas: a wide and a narrow hill of the
same height, and a path with three tops."""

from _p2_07 import MARK, PEROXIDE, smooth

from chb.figlib import FULL, figure

TOP, END = 3.0, -1.0
WIDE_HILL = [(0, 0), (0.8, 0), (4.0, TOP), (7.2, END), (8.0, END)]
NARROW = [(0, 0), (2.9, 0), (4.0, TOP), (5.1, END), (8.0, END)]
THREE = [(0, 0), (0.6, 0), (1.7, 1.7), (2.8, 0.7), (3.9, 3.0), (5.0, 0.2), (6.1, 1.6), (7.3, END), (8.0, END)]
_e = [e for _, e in THREE]
assert sum(b > a and b > c for a, b, c in zip(_e, _e[1:], _e[2:], strict=False)) == 3
assert sum(b < a and b < c for a, b, c in zip(_e, _e[1:], _e[2:], strict=False)) == 2


@figure("p2-07-hills-to-read", size=(FULL, 2.2), panels=2, kind="energy-profile",
        alt="Two drawings of energy against the order in which things come. (a) Two hills with the same start, the same top and "
            "the same end, one wide and one narrow. (b) One path with three tops and two valleys between them.")
def hills_to_read(a, b):
    for c in (a, b):
        c.arrow((-0.3, -1.6), (-0.3, 4.0), width=0.8)
        c.arrow((-0.3, -1.6), (8.5, -1.6), width=0.8)
        c.text((-0.3, 4.0), "energy", pos="above right", gap=2)
        c.text((8.5, -1.6), "what comes before what", pos="below left", gap=4)
    a.segment((1.6, TOP), (6.4, TOP), color="muted", width=0.5, dash="dotted")
    a.curve(smooth(WIDE_HILL), color=PEROXIDE, width=1.6)
    a.curve(smooth(NARROW), color=MARK, width=1.6, dash="dashed")
    b.curve(smooth(THREE), color=PEROXIDE, width=1.6)
    a.caption, b.caption = "a wide and a narrow hill", "three tops"
