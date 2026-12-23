"""P4, Chapter 3, fig:hon-check-which-weights. Three ideas about the weight of six points."""

from _p4_03 import FULL, USED, frame, math, page

from chb.figlib import figure

TS, YS = (2, 6, 10, 14, 18, 22), (4.42, 3.98, 3.62, 3.19, 2.86, 2.39)     # invented, min and ln c
C = [math.exp(y) for y in YS]
SIZES = ([3.0] * 6, [max(0.8, 5.4 * y / C[0]) for y in C], [max(0.8, 5.4 * C[-1] / y) for y in C])


@figure("p4-03-check-which-weights", size=(FULL, 1.95), kind="graph",
        alt="Three plots, A, B and C, of the same six rings on a line of logarithms that falls. In A all rings have one size. In B the first ring is "
            "the largest and they shrink towards the end. In C the first one is tiny and they grow towards the end.")
def three(c):
    page(c, FULL, 1.95)
    for i, name in enumerate("ABC"):
        x = 0.75 + 4.5 * i
        f = frame(c, (0, 25), (2, 5), (x, 0.9, x + 3.1, 4.0))
        f.axes("t", "\\ln c", "min" if i == 2 else "", "", xticks=(0, 10, 20), yticks=(2, 3, 4, 5), over=0.2)
        for t, y, r in zip(TS, YS, SIZES[i], strict=True):
            c.point(f(t, y), color=USED, r=r, hollow=True)
        c.text((x + 2.6, 4.1), name, pos="center")
