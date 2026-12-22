"""F3, Chapter 11, fig:man-steady-and-wrong. The running mean of forty simulated laboratories, with a good method and with one that loses a tenth."""

import random

from _f3_11 import IN, KNOWN, OUT, mean, near

from chb.figlib import FULL, figure

R = random.Random(1)
GOOD = [130 + R.gauss(0, 13) + R.gauss(0, 6.8) for _ in range(40)]
LOSS = [0.9 * v for v in GOOD]


@figure("f3-11-steady-and-wrong", size=(FULL, 2.4), kind="graph",
        alt="Two rows of forty dots from left to right. The upper row begins at 157, comes down and stays near the line of the true value, 130. The "
            "lower row does the same and stays near 118, far below the line.")
def steady_and_wrong(c):
    def x(n):
        return 0.15 + 0.13 * n

    def y(v):
        return 2.4 * (v - 105) / 55
    assert abs(mean(GOOD) - 130.7) < 0.1 and abs(mean(LOSS) - 117.7) < 0.1
    c.segment((0, y(105)), (0, y(160)), width=0.6)
    c.segment((0, y(105)), (x(41), y(105)), width=0.6)
    for t in (110, 120, 130, 140, 150):
        c.tick((0, y(t)), direction=(1, 0))
        c.label((0, y(t)), str(t), pos="left", size="footnotesize", tick=True, gap=3)
    for n in (1, 10, 20, 30, 40):
        c.tick((x(n), y(105)))
        c.label((x(n), y(105)), str(n), pos="below", size="footnotesize", tick=True, gap=3)
    c.text((x(20), y(105) - 0.42), "number of laboratories in the mean", pos="center")
    c.text((0, y(162)), "mean so far, mg in 1 kg", pos="above right", gap=0)
    c.segment((0, y(130)), (x(41), y(130)), color=KNOWN, width=1.2)
    c.text((x(41), y(130)), "true value", pos="right", gap=3, color=KNOWN)
    for v, color in ((GOOD, IN), (LOSS, OUT)):
        for n in range(1, 41):
            c.point((x(n), y(mean(v[:n]))), color=color, r=2.3)
    c.text((x(27), y(138.5)), "errors in both directions", pos="center", color=IN)
    c.text((x(27), y(112)), "each one loses a tenth", pos="center", color=OUT)
