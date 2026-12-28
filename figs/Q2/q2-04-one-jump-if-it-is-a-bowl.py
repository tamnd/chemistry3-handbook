"""Q2, Chapter 4, fig:min-one-jump. A step along the slope and the step of Newton from (-0.60, 1.40)."""
from _q2_04 import FULL, HYBRID, MB, SLOPE, STRUT, figure, land, lines, math, page


@figure("q2-04-one-jump-if-it-is-a-bowl", size=(FULL, 2.8), kind="graph",
        alt="The bottom of the left valley, enlarged. The lines of equal height are long narrow ellipses that lie aslant. From one start a short green line goes a small part of the way along the valley, and a long blue arrow ends at the lowest place.")
def chart(c):
    page(c, FULL, 2.8)
    x, y = -0.60, 1.40
    e, gx, gy, xx, xy, yy = MB.surface(x, y)
    assert [round(v, 2) for v in (gx, gy)] == [-16.83, -16.42] and [round(v) for v in (xx, xy, yy)] == [2202, -1814, 2195]
    d = xx * yy - xy * xy
    n = (x - (yy * gx - xy * gy) / d, y - (xx * gy - xy * gx) / d)
    assert math.dist(n, (-0.5568, 1.4432)) < 2e-4
    s = (x - 0.0002 * gx, y - 0.0002 * gy)
    f = land(c, (-0.645, -0.515), (1.375, 1.465), (1.6, 0.95, 10.0, 6.765), levels=(-146.65, -146.5, -146.2, -145.7, -145, -144, -142.8), n=90, xticks=(-0.62, -0.58, -0.54), yticks=(1.38, 1.42, 1.46), aside=1.1)
    low = f(-0.5582, 1.4417)
    c.point(low, color="ink", r=2.6)
    c.arrow(f(x, y), f(*n), color=HYBRID, width=2.0)
    c.segment(f(x, y) + (-0.1, 0.1), f(*s) + (-0.1, 0.1), color=SLOPE, width=3.2)
    c.point(f(x, y), color="ink", r=1.8)
    c.text(f(x, y) + (0.0, -0.35), STRUT + "start", gap=0, halo=True)
    c.text(low + (0.25, 0.3), STRUT + "lowest place", pos="right", gap=0, halo=True)
    lines(c, 11.7, 5.4, "along the slope:", "8 percent of", "the way", color=SLOPE)
    lines(c, 11.7, 3.2, "Newton: 97 percent", "of the way", color=HYBRID)
    whole = math.dist((x, y), (-0.5582, 1.4417))
    assert [round(100 * (1 - math.dist(p, (-0.5582, 1.4417)) / whole)) for p in (s, n)] == [8, 97]
