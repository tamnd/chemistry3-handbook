"""P1, Chapter 1, fig:ato-root-of-time. The mean square and its root on Perrin's middle track, from our reading of it."""

from _p1_01 import GRAIN, MARK, SQUARE, TRACK, mean_square

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

T = [0.5 * k for k in range(1, 7)]                                            # min
S = [mean_square(TRACK, k) * SQUARE ** 2 for k in range(1, 7)]                # um2
BAR = [s * (k / 31) ** 0.5 for k, s in enumerate(S, 1)]                       # as if 31/k separate steps were measured
SLOPE = sum(s * t / b ** 2 for s, t, b in zip(S, T, BAR, strict=True)) / sum(t * t / b ** 2 for t, b in zip(T, BAR, strict=True))
assert [round(s) for s in S[:4]] == [37, 72, 96, 134] and round(SLOPE) == 72
assert all(abs(s - SLOPE * t) < b for s, t, b in zip(S, T, BAR, strict=True))


@figure("p1-01-root-of-time", size=(FULL, 2.5), kind="graph",
        alt="Two graphs against the time from 0 to 3 minutes. On the left the mean square of the distance has six points "
            "with bars near a straight line through zero. On the right the root of it lies on a curve that rises "
            "quickly and then more and more slowly.")
def root_of_time(c):
    f = ph.Frame(c, (0, 3.2), (0, 400), box=(0, 0, 5.0, 4.6))
    f.axes("t", "", "min", "", xticks=(0, 1, 2, 3), yticks=(0, 100, 200, 300, 400))
    f.curve(lambda t: SLOPE * t, 0, 3.2, color=MARK)
    f.errorbars(T, S, yerr=BAR, color=GRAIN)
    c.text((2.5, 5.25), "mean square in µm²")
    g = ph.Frame(c, (0, 3.2), (0, 20), box=(7.4, 0, 12.4, 4.6))
    g.axes("t", "", "min", "", xticks=(0, 1, 2, 3), yticks=(0, 5, 10, 15, 20))
    g.curve(lambda t: (SLOPE * t) ** 0.5, 0, 3.2, color=MARK)
    g.errorbars(T, [s ** 0.5 for s in S], yerr=[b / 2 / s ** 0.5 for s, b in zip(S, BAR, strict=True)], color=GRAIN)
    c.text((9.9, 5.25), "root of it in µm")
