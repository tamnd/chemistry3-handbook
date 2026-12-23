"""P4, Chapter 14, fig:osc-problem-loops. Two loops of Lotka and two records of x."""

from _p4_14 import FULL, HIDDEN, frame, lotka, once, page, trace

from chb.figlib import figure

SMALL, LARGE = once(1.5), once(4)
assert f"{SMALL[1]:.2f} {LARGE[1]:.2f}" == "6.38 8.06"


@figure("p4-14-problem-two-loops", size=(FULL, 2.7), kind="graph",
        alt="Left, a map with a small loop P and a large loop Q round the point (1, 1). Right, two records of x against the time over 20 units. Record 1 "
            "has narrow peaks of height 4 at 0, 8.1 and 16.1 and is near zero between them. Record 2 is a soft wave between 0.6 and 1.5 with its "
            "peaks at 0, 6.4, 12.8 and 19.1.")
def two(c):
    page(c, FULL, 2.7)
    f = frame(c, (0, 4.4), (0, 4.4), (0.9, 1.0, 5.9, 6.1))
    f.axes("x", "y", "", "", xticks=(0, 1, 2, 3, 4), yticks=(0, 1, 2, 3, 4), over=0.15)
    for (run, _), name, at in ((SMALL, "P", (1.62, 1.3)), (LARGE, "Q", (2.6, 3.4))):
        trace(c, f, [r[1] for r in run], [r[2] for r in run], color=HIDDEN, width=1.4)
        c.text(f(*at), name, pos="center")
    for y, x0, name in ((4.1, 4, "record 1"), (1.0, 1.5, "record 2")):
        g = frame(c, (0, 20), (0, 4.4), (7.6, y, 12.7, y + 2.0))
        g.axes("t" if y < 2 else "", "x", "", "", xticks=(0, 5, 10, 15, 20), xticklabels=None if y < 2 else [""] * 5, yticks=(0, 2, 4), over=0.12)
        run = lotka(x0, 1, 20)
        trace(c, g, [r[0] for r in run[::10]], [r[1] for r in run[::10]], color=HIDDEN, width=1.4)
        c.text((10.4, y + 2.35), name, pos="center")
