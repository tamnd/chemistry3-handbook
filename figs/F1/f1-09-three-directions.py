"""F1, Chapter 9, fig:eig-three-directions. The flask as a sum of three parts, at the start and after 10 minutes, with bars."""

from _f1_09 import FAST, FIRST, KEEP, OTHER, SECOND, THIRD, flask, num, parts

from chb.figlib import FULL, figure

U = 1 / 133.4                                          # drawing units for one molecule


@figure("f1-09-three-directions", size=(FULL, 3.3), kind="graph",
        alt="Two rows of bars for A, B and C. At the start the fast part has 100, minus 133 and 33, the slow part 0, 133 and minus 133, and "
            "the part at rest 0, 0 and 100. Their sum is 100, 0, 0. After 10 minutes the fast part has 13.5, minus 18 and 4.5, the slow part "
            "0, 80.9 and minus 80.9, the part at rest is the same, and the sum is 13.5, 62.8 and 23.6.")
def three_directions(c):
    for t, y in ((0, 0.0), (10, -3.5)):
        p = parts(t)
        for i, (v, words, ink) in enumerate(((p[0], "fast part", FAST), (p[1], "slow part", OTHER), (p[2], "at rest", KEEP), (flask(t), "the flask", "ink"))):
            x = 3.55 * i
            c.path([(x - 0.25, y), (x + 2.45, y)], color="ink", width=0.9)
            for j, (h, k, s) in enumerate(zip(v, (FIRST, SECOND, THIRD), "ABC", strict=True)):
                xj = x + 0.3 + 0.8 * j
                if abs(h) > 0.05:
                    c.path([(xj - 0.24, y), (xj + 0.24, y), (xj + 0.24, y + h * U), (xj - 0.24, y + h * U)], closed=True, color=k, fill=k, width=0.5)
                    c.text((xj, y + h * U + (0.2 if h > 0 else -0.2)), num(h, 0 if t == 0 or i == 2 else 1), pos="center", gap=0, color=k)
                c.text((xj, y + (-0.2 if h > -0.05 else 0.2)), s, pos="center", gap=0, color=k)
            if t == 0:
                c.text((x + 1.1, 1.75), words, pos="center", gap=0, color=ink)
            if i:
                c.text((x - 0.68, y), "+" if i < 3 else "=", pos="center", gap=0)
        c.text((-0.6, y + 0.0), "start" if t == 0 else "10 min", pos="left", gap=0)
    c.view(-1.9, 13.2, -4.6, 2.0)
