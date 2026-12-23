"""P3, Chapter 5, fig:low-cp-over-t. The heat capacity divided by the temperature, with one strip of 30 K."""

from _p3_05 import ENTROPY, SOLID, YRATIO, dot, draw, note, page, physics, ratio, rect, tint, top, words

from chb.figlib import FULL, figure


@figure("p3-05-cp-over-t", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Heat capacity divided by temperature, against temperature. The curve starts at zero, climbs steeply to its peak of 0.795 at 44 K, and falls slowly to 0.49 at 298 K. A strip from 180 to 210 K "
            "under it is marked.")
def over(c):
    page(c, FULL, 3.0)
    f = physics.Frame(c, (0, 310), (0, 0.92), box=(1.2, 1.1, 13.0, 6.8))
    mid = ratio(195.0)
    a, b = f(180, 0), f(210, mid)
    rect(c, a[0], a[1], b[0], b[1], tint(ENTROPY, 0.7), ENTROPY, 0.9)
    f.axes("", "", "", "", xticks=(0, 50, 100, 150, 200, 250, 300), yticks=(0, 0.2, 0.4, 0.6, 0.8))
    pts = [(T, ratio(T)) for T, _, _ in SOLID if T <= 300]
    draw(c, f, pts, ENTROPY)
    peak = max(pts, key=lambda p: p[1])
    assert peak[0] == 44 and round(peak[1], 3) == 0.795
    dot(c, f(*peak), ENTROPY)
    words(c, *(f(*peak) + (0.2, 0.25)), "highest at 44 K", ENTROPY, pos="right")
    assert round(30 * mid, 1) == 15.5, 30 * mid
    note(c, tuple(f(195, 0.2)), tuple(f(222, 0.2)), "30 K wide, 0.517 high: 15.5 J/(mol K)")
    assert round(mid, 3) == 0.517, mid
    top(c, 7.3, YRATIO)
    words(c, 7.1, 0.35, "temperature in K")
