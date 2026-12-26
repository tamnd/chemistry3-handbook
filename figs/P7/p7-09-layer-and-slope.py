"""P7, Chapter 9, fig:way-layer-and-slope. The profile after one second and its tangent at the metal."""

from _p7 import STRUT, WATER, page, tint
from _p7_09 import BACK, layer, names, profile

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

T = 1.0
DELTA = 1e6 * layer(T)
assert round(DELTA) == 47 and round(100 * profile(1e-6 * DELTA, T)) == 79


@figure("p7-09-layer-and-slope", size=(FULL, 3.0), kind="graph",
        alt="The concentration as a part of the full one against the distance from the metal, 0 to 150 micrometres, after one second. A dashed straight line touches the curve at the metal and "
            "reaches one at 47 micrometres. The piece from 0 to 47 is shaded: the diffusion layer. At its end the curve is at 0.79.")
def slope(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (0, 150), (0, 1.15), box=(1.6, 1.25, 12.7, 6.5))
    c.path([f(0, 0), f(DELTA, 0), f(DELTA, 1.15), f(0, 1.15)], closed=True, color=None, fill=tint(WATER, 0.85), layer=BACK)
    f.axes("", "", "", "", xticks=(0, 50, 100, 150), yticks=(0, 0.5, 1), over=0.12)
    names(c, f, "distance from the metal, µm", "part of the full concentration", down=0.85, up=0.2)
    c.segment(f(0, 1), f(150, 1), color="muted", width=0.8, dash="dashed")
    xs = [0.75 * k for k in range(201)]
    f.curve((xs, [profile(1e-6 * x, T) for x in xs]), color="accent", width=2.4)
    c.segment(f(0, 0), f(DELTA * 1.12, 1.12), color="ink", width=1.5, dash="dashed")
    c.segment(f(DELTA, 0), f(DELTA, 1), color="ink", width=0.9)
    f.point(DELTA, profile(1e-6 * DELTA, T))
    c.arrow(f(0, 0.12), f(DELTA, 0.12), color="ink", width=1.0, both=True)
    c.text(f(DELTA * 0.62, 0.12), r"$\delta$", pos="above", gap=3)
    c.text(f(DELTA, 0.12), STRUT + "47 µm", pos="right", gap=4)
    c.text(f(DELTA, 0.79), STRUT + "79 percent", pos=-35, gap=4)
    c.text(f(3, 0.86), STRUT + "tangent", pos="right", gap=0)
