"""P2, Chapter 12, fig:cor-oxygen-in-drop. Oxygen in a drop on iron, and the oxygen that reaches the metal."""

import math

from _p2_12 import ANGLE, A, arc, layer, oxygen

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import physics as ph

LEVELS = (0.8, 0.6, 0.4, 0.2)
K = 1.25                                                                     # units of the drawing for one millimetre


def line_of(level):
    """The line of one concentration: the arc through both rims that belongs to the angle level * ANGLE."""
    return arc(angle=level * ANGLE, x0=K * A, y0=3.7, k=K)


@figure("p2-12-oxygen-in-drop", size=(FULL, 3.4), kind="graph",
        alt="Above, a section of a drop, eight millimetres wide and 1.7 high, with lines of equal oxygen. All lines "
            "meet at the two rims: the oxygen falls from its full value at the surface to zero at the metal, over 1.7 "
            "millimetres in the middle and over almost nothing at the rim. Below, the oxygen that reaches the metal, "
            "compared with the middle: 1 in the middle, 2.3 at three millimetres, 5.3 at 3.6 millimetres, and it "
            "goes on rising to the rim.")
def oxygen_in_drop(c):
    c.path(arc(x0=K * A, y0=3.7, k=K), closed=True, color=None, fill=tint("accent", 0.45), layer=BACK)
    for n, level in enumerate(LEVELS):
        pts = line_of(level)
        mid = pts[len(pts) // 2]
        assert abs(oxygen(0, (mid[1] - 3.7) / K) - level) < 1e-9
        c.path(pts, closed=True, color=None, fill=tint("accent", 0.6 + 0.1 * n), layer=BACK)
        c.path(pts, color="ink", width=0.5)
        c.text((K * A, mid[1] - 0.17), f"{level:.1f}", size="scriptsize")
    c.path(arc(x0=K * A, y0=3.7, k=K), color="ink", width=1.2)
    c.segment((-0.4, 3.7), (2 * K * A + 0.4, 3.7), width=1.6)
    c.text((K * A, 3.42), "iron: the oxygen is used up here", color="muted")
    c.text((1.2, 5.55), "air: 1", pos="center")
    c.label((2 * K * A + 0.6, 5.5), "c/c_\\mathrm{surface}", pos="right", gap=0)
    f = ph.Frame(c, (-4, 4), (0, 8), box=(0, 0, 2 * K * A, 2.6))
    f.axes("x", "", "mm", "", xticks=range(-4, 5), yticks=(0, 2, 4, 6, 8))
    end = A * math.sqrt(1 - 1 / 8)                                           # where the curve leaves the frame
    f.curve(lambda x: layer(0) / layer(x), -end, end, color="accent", width=1.8)
    c.point(f(3.6, layer(0) / layer(3.6)), color="accent", r=2.4)
    assert round(layer(0) / layer(3), 1) == 2.3
    c.text(f(3.4, 5.3), "5.3 times", pos="left", gap=0)
    c.text((2 * K * A + 0.6, 1.7), "oxygen that reaches", pos="right", gap=0)
    c.text((2 * K * A + 0.6, 1.25), "the iron; 1 is the", pos="right", gap=0)
    c.text((2 * K * A + 0.6, 0.8), "value in the middle", pos="right", gap=0)
