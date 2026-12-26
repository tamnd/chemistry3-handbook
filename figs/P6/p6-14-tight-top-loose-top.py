"""P6, Chapter 14, fig:top-tight-loose. Two tops of the same height: a tight one with few states and a loose one with many."""

from _p6_14 import cos, ENERGY, FULL, GREY, page, radians, sin, slope, SMALL, steps, two_atoms, WAY, words

from chb.figlib import figure


@figure("p6-14-tight-top-loose-top", size=(FULL, 2.9), kind="energy-profile",
        alt="Two hills of equal height. On the left the two partners stand side by side in one fixed way, and the ladder at the top "
        "has two wide steps. On the right one partner turns with a curved arrow, and the ladder has many close steps.")
def f(c):
    page(c, FULL, 2.9)
    for x0, name, color, ys in ((0.5, "tight", ENERGY, (0, 0.55)), (7.2, "loose", WAY, [0.13 * i for i in range(9)])):
        slope(c, x0, x0 + 5.7, 1.3, 2.0, sharp=2.0, foot=0.8)
        m = x0 + 2.85
        steps(c, m - 1.0, m + 0.2, [3.45 + y for y in ys], color=color, width=1.3)
        words(c, m + 0.35, 3.75, "few states" if x0 < 1 else "many states", pos="right", size=SMALL, color=color)
        two_atoms(c, m - 0.42, 5.65, "H", "I", turn=90, r=0.36)
        two_atoms(c, m + 0.42, 5.65, "H", "I", turn=90 if x0 < 1 else 40, r=0.36)
        if x0 > 1:
            pts = [radians(j) for j in range(-60, 91, 6)]
            c.path([(m + 0.42 + 0.98 * cos(j), 5.65 + 0.85 * sin(j)) for j in pts], color=color, width=1.7, arrow="->")
        words(c, m - 1.5, 5.65, name, pos="left", color=color)
        words(c, x0 + 0.45, 0.4, "valley", pos="right", size=SMALL)
    c.segment((3.35, 3.3), (10.05, 3.3), color=GREY, width=0.8, dash="dashed")
    words(c, 6.7, 3.5, "same height", size=SMALL, color=GREY)
