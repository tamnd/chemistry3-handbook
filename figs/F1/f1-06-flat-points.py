"""F1, Chapter 6, fig:var-flat-points. Three places where both slopes are zero: a lowest point, a highest point and a pass."""

from _f1_06 import HOLD_P, HOLD_T, SURF, Surface

from chb.figlib import FULL, figure

SHAPES = ((lambda x, y: x * x + y * y, "lowest point"), (lambda x, y: 2 - x * x - y * y, "highest point"), (lambda x, y: 1 + x * x - y * y, "pass"))
for f, _ in SHAPES:
    assert abs(f(1e-4, 0) - f(-1e-4, 0)) < 1e-12 and abs(f(0, 1e-4) - f(0, -1e-4)) < 1e-12


@figure("f1-06-flat-points", size=(FULL, 2.0), kind="graph",
        alt="Three small surfaces, each with two cuts through its middle point. In a bowl both cuts have their lowest point there. On a "
            "dome both have their highest point there. On a pass one cut has its lowest point and the other its highest point there.")
def flat_points(c):
    xs = [-1 + 0.05 * i for i in range(41)]
    for i, (f, name) in enumerate(SHAPES):
        s = Surface(c, f, (-1, 1), (-1, 1), (0, 2), size=(3.0, 3.0, 2.0), elevation=32)
        mid = s.at(0, 0, 1)
        shift = (5.4 * i - mid[0], -mid[1])
        at = s.at
        s.at = lambda *q, at=at, shift=shift: at(*q) + shift
        s.mesh(nx=10, ny=10, color=SURF, k=(0.9, 0.6), line=0.35)
        c.curve([s.at(x, 0) for x in xs], color=HOLD_T, width=1.8)
        c.curve([s.at(0, y) for y in xs], color=HOLD_P, width=1.8)
        c.point(s.at(0, 0), r=2.6)
        c.text((5.4 * i, -2.5), name, pos="center")
