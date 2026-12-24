"""F7, Chapter 9, fig:see-area. An odd curve and an even curve with their areas on both sides of the mirror."""

from _f7 import MIRROR, page
from _f7_09 import LESS, MORE, sign, tint

from chb.figlib import FULL, figure

T = [-1 + k / 40 for k in range(81)]


def odd(x):
    return 2.4 * x * (1.15 - x * x)


def even(x):
    return 0.35 + 1.0 * x * x


@figure("f7-09-integral-as-an-area", size=(FULL, 2.2), kind="graph",
        alt="Two graphs with a mirror at zero. The odd curve is below the axis on the left and above it on the right. The two areas have the same size and opposite signs, and the sum is zero. The even curve is above the axis on both sides, and the two areas add up.")
def areas(c):
    page(c, FULL, 2.2)
    for x0, f, title, total in ((3.4, odd, "odd curve", "sum: 0"), (10.1, even, "even curve", "sum: twice one side")):
        y0 = 2.75
        left = sum(f(t / 1000) for t in range(-1000, 0)) / 1000
        right = sum(f(t / 1000) for t in range(1, 1001)) / 1000
        assert abs(left + right) < 1e-9 if f is odd else abs(left - right) < 1e-9
        for s in (-1, 1):
            side = [t for t in T if t * s >= 0]
            c.path([(x0, y0)] + [(x0 + 2.4 * t, y0 + 1.5 * f(t)) for t in (side if s > 0 else side[::-1])] + [(x0 + 2.4 * s, y0)], closed=True, color=None,
                   fill=tint(MORE if f(0.5 * s) > 0 else LESS, 0.6))
            sign(c, (x0 + 1.45 * s, y0 + (0.6 if f(0.5 * s) > 0 else -0.6)), f(0.5 * s) > 0, 0.16)
        c.path([(x0 + 2.4 * t, y0 + 1.5 * f(t)) for t in T], width=2.0)
        c.segment((x0 - 2.7, y0), (x0 + 2.7, y0), width=1.0)
        c.segment((x0, 0.95), (x0, 4.95), color=MIRROR, width=1.8, dash="dashed")
        c.text((x0, 5.3), title)
        c.text((x0, 0.55), total)
