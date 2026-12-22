"""F1, Chapter 6, fig:var-saddle. Two valleys with a pass between them, as a reaction finds them. A model surface, with no scale."""

from _f1_06 import HOLD_P, HOLD_T, Surface

from chb.figlib import WIDE, figure


def f(x, y):
    """Two valleys at x = -1 and x = 1, and a pass at x = 0. Both slopes are zero at (0, 0)."""
    return (x * x - 1) ** 2 + 1.6 * y * y


H = 1e-5
assert abs(f(H, 0) - f(-H, 0)) < 1e-12 and abs(f(0, H) - f(0, -H)) < 1e-12
assert f(0.1, 0) < f(0, 0) < f(0, 0.1) and f(1, 0) == f(-1, 0) == 0


@figure("f1-06-saddle", size=(WIDE, 2.9), kind="energy-profile",
        alt="A surface with two hollows and a pass between them. A green line runs from the first hollow over the pass into the second. At the "
            "pass a violet line crosses it, and this line has its lowest point there.")
def saddle(c):
    s = Surface(c, f, (-1.45, 1.45), (-0.95, 0.95), (0, 2.7), size=(6.0, 3.6, 2.7), azimuth=118, elevation=40)
    s.mesh(nx=20, ny=12, k=(0.95, 0.55), line=0.35)
    xs = [-1 + 0.04 * i for i in range(51)]
    way = [s.at(x, 0) for x in xs]
    c.curve(way, color=HOLD_T, width=2.2)
    c.arrow(way[-3], way[-1], color=HOLD_T, width=2.2)
    c.curve([s.at(0, -0.95 + 0.05 * i) for i in range(39)], color=HOLD_P, width=1.8)
    c.point(s.at(0, 0), r=2.8)
    c.point(s.at(-1, 0), r=2.4)
    c.text(s.at(-1, 0), "before", pos="below", halo=True, gap=5)
    c.text(s.at(1, 0), "after", pos="below", halo=True, gap=5)
    c.text(s.at(0, 0), "pass", pos="above right", halo=True, gap=5)
