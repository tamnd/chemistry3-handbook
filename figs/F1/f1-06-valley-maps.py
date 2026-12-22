"""F1, Chapter 6, fig:var-valley-maps. The way of a walker in fog, on two maps of the same sum of squares."""

import math

from _f1_06 import HOLD_P, HOLD_T, SURF
from _f1_06d import BEST_A, BEST_B, BEST_C, LEAST, MEAN, N, SX, SXX, SY, flat_a, flat_b, total

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

STEPS = (250, 1000, 2250, 4000)          # s² above the floor of the valley


def ring(extra, cross):
    """The line on which the sum is `extra` above the least one; `cross` is the sum of x, or 0 when the axis stands at the mean."""
    sxx = SXX if cross else SXX - SX ** 2 / N
    rest = sxx - cross ** 2 / N
    out = []
    for i in range(121):
        k = 2 * math.pi * i / 120
        v = math.sqrt(extra / rest) * math.sin(k)
        out.append((math.sqrt(extra / N) * math.cos(k) - cross * v / N, v))
    return out


q = ring(1000, SX)[17]
assert abs(total(BEST_A + q[0], BEST_B + q[1]) - LEAST - 1000) < 1e-6
q = ring(1000, 0)[17]
assert abs(total(BEST_C + q[0] - (BEST_B + q[1]) * MEAN, BEST_B + q[1]) - LEAST - 1000) < 1e-6


@figure("f1-06-valley-maps", size=(FULL, 2.7), kind="graph",
        alt="Two maps with lines of equal sum of squares. On the left the constant A is across and the slope B upwards. The lines are long thin "
            "ellipses that lie aslant, and a way with corners goes in many small steps along the valley. On the right the height C at "
            "the mean is across. The ellipses stand straight, and the way reaches the middle in two steps.")
def valley_maps(c):
    left = ph.Frame(c, (-60, 45), (1.0, 1.9), box=(0, 0, 6.4, 4.8))
    right = ph.Frame(c, (95, 155), (1.0, 1.9), box=(8.6, 0, 15.0, 4.8))
    for f, cross, (a0, b0), ticks in ((left, SX, (BEST_A, BEST_B), (-60, -40, -20, 0, 20, 40)), (right, 0.0, (BEST_C, BEST_B), (100, 110, 120, 130, 140, 150))):
        f.axes("", "", "", "", xticks=ticks, yticks=(1.0, 1.2, 1.4, 1.6, 1.8), over=0.25)
        for extra in STEPS:
            pts = [(a0 + u, b0 + v) for u, v in ring(extra, cross)]
            run = []
            for x, y in [*pts, (math.inf, 0)]:
                if f.xr[0] <= x <= f.xr[1] and f.yr[0] <= y <= f.yr[1]:
                    run.append(f(x, y))
                else:
                    if len(run) > 1:
                        c.curve(run, color=SURF, width=0.8)
                    run = []
        c.point(f(a0, b0), r=2.6)
    a, b = 38.0, 1.4                                    # the walker holds one letter and goes until it is flat
    for k in range(14):
        a2 = a if k % 2 == 0 else flat_a(b)
        b2 = flat_b(a) if k % 2 == 0 else b
        c.segment(left(a, b), left(a2, b2), color=HOLD_P if k % 2 == 0 else HOLD_T, width=1.7)
        a, b = a2, b2
    assert BEST_A + 5 < a
    c.segment(right(150, 1.12), right(BEST_C, 1.12), color=HOLD_T, width=1.7)
    c.segment(right(BEST_C, 1.12), right(BEST_C, BEST_B), color=HOLD_P, width=1.7)
    for f, q in ((left, (38, 1.4)), (right, (150, 1.12))):
        c.circle(f(*q), 0.09, fill="white", color="ink", width=1.0)
        c.text(f(*q), "start", pos="above", gap=4, halo=True)
    for x, words in ((0.0, "constant $A$ (s)"), (8.6, "height $C$ (s)")):
        c.text((x + 6.5, -1.05), words, pos="left", gap=0)
        c.text((x, 5.35), "slope $B$ (s/mg)", pos="right", gap=0)


assert round(SY) == 626
