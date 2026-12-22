"""F1, Chapter 6, fig:var-one-at-a-time. A model of a yield over temperature and time, and a chemist who changes one of them at a time."""

import math

from _f1_06 import HOLD_P, HOLD_T, SURF

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

A, B, C = 8.0, 6.0, 9.0                          # the curvatures; A C is larger than B², so the point is a top


def share(t, h):
    """The yield in percent at t °C after h hours: 90 at the top, at 50 °C and 3 h."""
    u, v = (t - 50) / 10, h - 3
    return 90 - A * u * u - 2 * B * u * v - C * v * v


def best(fn, lo, hi, n=20000):
    return max((lo + (hi - lo) * i / n for i in range(n + 1)), key=fn)


T1 = best(lambda t: share(t, 1), 30, 90)
H1 = best(lambda h: share(T1, h), 0, 6)
T2 = best(lambda t: share(t, H1), 30, 90)
assert [round(q, 2) for q in (T1, H1, T2)] == [65.0, 2.0, 57.5]
assert [round(share(*q), 1) for q in ((40, 1), (65, 1), (65, 2), (50, 3))] == [22.0, 72.0, 81.0, 90.0]


def ring(level, n=240):
    """The line of one yield: the square is completed as in the proof of thm:var-bowl-or-pass."""
    rest = 90 - level
    for i in range(n + 1):
        k = 2 * math.pi * i / n
        v = math.sqrt(rest / (C - B * B / A)) * math.sin(k)
        yield 50 + 10 * (math.sqrt(rest / A) * math.cos(k) - B * v / A), 3 + v


assert all(abs(share(*q) - 60) < 1e-9 for q in ring(60))


@figure("f1-06-one-at-a-time", size=(WIDE, 2.6), kind="graph",
        alt="A map with the temperature from 35 to 80 degrees across and the time from 0.5 to 5 hours upwards. The lines of equal yield are "
            "long ellipses that lean to the left. A way starts at 40 degrees and 1 hour, goes to the right to 65 degrees, then up to 2 hours, "
            "and stops at 81 percent. The top, 90 percent, lies up and to the left, at 50 degrees and 3 hours.")
def one_at_a_time(c):
    f = ph.Frame(c, (35, 80), (0.5, 5), box=(0, 0, 11.0, 5.0))
    f.axes("", "", "", "", xticks=(40, 50, 60, 70, 80), yticks=(1, 2, 3, 4, 5))
    for level in (85, 80, 70, 60, 50):
        run = []
        for x, y in [*ring(level), (math.inf, 0)]:
            if 35 <= x <= 80 and 0.5 <= y <= 5:
                run.append(f(x, y))
            else:
                if len(run) > 1:
                    c.curve(run, color=SURF, width=0.9)
                run = []
    for level, y in ((80, 3.75), (70, 4.12), (60, 4.4), (50, 4.62)):
        x = max((q for q in ring(level) if abs(q[1] - y) < 0.05), key=lambda q: q[0])
        c.text(f(*x), str(level), pos="center", size="footnotesize", color=SURF, halo=True, gap=0)
    c.segment(f(40, 1), f(65, 1), color=HOLD_P, width=1.8)
    c.segment(f(65, 1), f(65, 2), color=HOLD_T, width=1.8)
    c.circle(f(40, 1), 0.09, fill="white", color="ink", width=1.0)
    c.text(f(40, 1), "start", pos="above", gap=4, halo=True)
    f.point(65, 2, r=2.8)
    f.point(50, 3, r=2.8)
    c.text(f(65, 2), "she stops: 81", pos="right", gap=6, halo=True)
    c.text(f(50, 3), "top: 90", pos="above", gap=5, halo=True)
    c.text((0.1, 5.6), "time (h)", pos="right", gap=0)
    c.text((11.0, -1.1), "temperature (°C)", pos="left", gap=0)
