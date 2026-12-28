import math

from _p8_03 import EDGE, FILL, G, GAMMA, GREY, RHO, STRUT, WATER, cos, dot, page, tint, volume

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
PLASTICS = [("Teflon", 107.2, 87.6), ("acrylic glass", 77.6, 60.7), ("nylon", 91.0, 52.5)]


def largest(d, th, k=1.0):
    """The largest drop on a vertical wall in mm³, for the difference d of the cosines and a cap with the angle th."""
    one = volume(1, th)
    w = math.sqrt(k * GAMMA * d / (RHO * G * one))
    return 1e9 * one * w ** 3


@figure("p8-03-stays-or-runs", size=(0.95 * FULL, 2.75), kind="graph",
        alt="The largest drop on a vertical wall in cubic millimetres against the difference of the two cosines, from 0 to 0.8. The curve "
            "bends upwards from 0 to about 38. Teflon lies at 0.34 and 7, acrylic glass at 0.28 and 7.4, nylon at 0.63 and 25. Below the "
            "curve a drop stays, above it a drop runs.")
def stays(c):
    page(c, 0.95 * FULL, 2.75)
    f = ph.Frame(c, (0, 0.8), (0, 50), box=(1.3, 1.15, 10.6, 6.3))
    f.axes(r"\cos\theta_\mathrm{r}-\cos\theta_\mathrm{a}", r"\text{largest drop, mm}^3", xticks=[0, 0.2, 0.4, 0.6, 0.8], yticks=[0, 10, 20, 30, 40, 50])
    xs = [0.8 * i / 80 for i in range(81)]
    low = [f(x, largest(x, 80, 0.5)) for x in xs]
    high = [f(x, min(50, largest(x, 80, 1.2))) for x in xs]
    c.path([*low, *high[::-1]], closed=True, color=None, fill=tint(WATER, 0.8), layer=FILL)
    f.curve(lambda x: largest(x, 80), 0, 0.8, color=EDGE, width=2.0)
    for name, a, r in PLASTICS:
        d = cos(r) - cos(a)
        v = largest(d, (a + r) / 2)
        p = f(d, v)
        dot(c, p, r=0.09)
        left = name == "acrylic glass"
        c.text((p[0] + (-0.15 if left else 0.2), p[1] + (0.25 if left else -0.2)), STRUT + name, pos="left" if left else "right")
    c.text(f(0.25, 33), STRUT + "runs", color=GREY)
    c.text(f(0.7, 5), STRUT + "stays", color=GREY)
    p = f(0.8, largest(0.8, 80))
    c.text((p[0] + 0.1, p[1]), STRUT + "$k=1$", pos="right", color=EDGE)
