"""P3, Chapter 3, fig:tab-check-trace. An invented run with three marks for the rise."""

from _p3_03 import HEAT, STOCK, grey, page, physics, words

from chb.figlib import FULL, figure

W = 0.9 * FULL
S1, S2, TA, YA, TB, YB, TM = 0.010, -0.020, 4.0, 0.42, 12.0, 3.15, 7.0      # K/min; the two readings; the moment
X = 8.0                                                                     # the slopes are drawn steeper by this factor


@figure("p3-03-check-read-the-trace", size=(W, 2.9), aspect="auto", kind="graph",
        alt="A run with a slow climb, a quick rise and a slow fall. Mark A goes from the first reading to the highest point, B is the step between the two lines "
            "at t m, and C is the difference between the last reading before and the reading after.")
def check(c):
    page(c, W, 2.9)
    f = physics.Frame(c, (0, 16), (-0.1, 4.2), box=(0.9, 0.9, 11.7, 6.6))
    f.axes("", "", "", "", xticks=(), yticks=())
    lo, hi = (lambda t: YA + X * S1 * (t - TA)), (lambda t: YB + X * S2 * (t - TB))
    low, high = YA + S1 * (TM - TA), YB + S2 * (TM - TB)
    assert abs(low - 0.45) < 1e-9 and abs(high - 3.25) < 1e-9
    knots = [(TA, lo(TA)), (5.0, 0.62), (5.6, 1.4), (6.3, 2.5), (7.3, 3.3), (8.5, 3.60), (10.0, 3.46), (TB, YB)]
    pts = _smooth(knots)
    c.path([tuple(f(0, lo(0))), *[tuple(f(*p)) for p in pts], tuple(f(16, hi(16)))], color=STOCK, width=1.8)
    c.segment(tuple(f(TA, lo(TA))), tuple(f(TM + 1, lo(TM + 1))), color=STOCK, width=1.0, dash="dashed")
    c.segment(tuple(f(TB, hi(TB))), tuple(f(TM - 1, hi(TM - 1))), color=STOCK, width=1.0, dash="dashed")
    c.segment(tuple(f(TM, -0.1)), tuple(f(TM, lo(TM))), color="muted", width=0.8, dash="dotted")
    top = max(p[1] for p in pts)
    for x, a, b, name in ((1.2, lo(0), top, "A"), (TM, lo(TM), hi(TM), "B"), (13.4, YA, YB, "C")):
        c.arrow(tuple(f(x, a)), tuple(f(x, b)), color=HEAT, width=1.8, both=True)
        words(c, *(f(x, (a + b) / 2) + (0.35, 0)), name, HEAT, size="large")
    c.segment(tuple(f(0.8, top)), tuple(f(8.8, top)), color="muted", width=0.6, dash="dotted")
    c.segment(tuple(f(TA, YA)), tuple(f(13.8, YA)), color="muted", width=0.6, dash="dotted")
    for x, y in ((0, lo(0)), (TA, YA), (TB, YB)):
        c.circle(tuple(f(x, y)), 0.08, n=20, fill=STOCK, color=None)
    p = f(TM, -0.1)
    c.text((p[0], p[1] - 0.1), r"$t_\mathrm{m}$", pos="below", gap=1)
    words(c, 11.0, 0.4, "time")
    grey(c, 0.1, 7.05, "temperature (slopes drawn too steep)", pos="right")


def _smooth(k):
    """A Catmull-Rom line through the points."""
    out = []
    q = [k[0], *k, k[-1]]
    for a, b, d, e in zip(q, q[1:], q[2:], q[3:]):
        for i in range(12):
            t = i / 12
            out.append(tuple(0.5 * (2 * b[j] + (d[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * d[j] - e[j]) * t * t + (3 * b[j] - a[j] - 3 * d[j] + e[j]) * t ** 3)
                             for j in (0, 1)))
    return [*out, k[-1]]
