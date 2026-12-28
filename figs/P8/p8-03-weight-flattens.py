from _p8_03 import EDGE, G, GAMMA, GREY, RHO, STRUT, math, page, rad, sin

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
L2 = GAMMA / (RHO * G)                              # the square of the capillary length, m²


def drop(b, th, n=260):
    """Width of the foot, height and volume of a drop with the radius b at its top and the contact angle th, in SI units. The angle p
    of the surface grows along the outline as the balance of tension and weight asks for."""
    x = z = p = vol = 0.0
    ds, end = min(b, 1.5e-3) * 3.2 / n, rad(th)

    def slope(x, z, p):
        s = math.sin(p)
        return math.cos(p), s, 2 / b + z / L2 - (1 / b if x < 1e-12 else s / x), math.pi * x * x * s

    while True:
        k = slope(x, z, p)
        m = slope(x + ds / 2 * k[0], z + ds / 2 * k[1], p + ds / 2 * k[2])
        q = min(1.0, (end - p) / (m[2] * ds))
        x, z, p, vol = x + q * ds * m[0], z + q * ds * m[1], p + q * ds * m[2], vol + q * ds * m[3]
        if q < 1:
            return 2 * x, z, vol


def seen(v, th):
    """What the formula of the cap makes of a drop with the volume v (mm³) and the true angle th."""
    lo, hi = 1e-4, 1e-1
    for _ in range(22):
        m = math.sqrt(lo * hi)
        lo, hi = (m, hi) if drop(m, th)[2] < v * 1e-9 else (lo, m)
    w, h, _ = drop(m, th)
    return 2 * math.degrees(math.atan(2 * h / w))


@figure("p8-03-weight-flattens", size=(0.95 * FULL, 2.8), kind="graph",
        alt="The angle from the formula against the true angle from 20 to 160 degrees. A straight grey line is a drop without weight. Three "
            "curves lie below it: at 160 degrees a drop of 10 cubic millimetres gives 144, one of 20 gives 138 and one of 50 gives 128.")
def weight(c):
    page(c, 0.95 * FULL, 2.8)
    f = ph.Frame(c, (0, 180), (0, 180), box=(1.35, 1.15, 9.2, 6.5))
    f.axes(r"\text{true angle, degrees}", r"\text{angle from the formula, degrees}", xticks=[0, 30, 60, 90, 120, 150, 180], yticks=[0, 30, 60, 90, 120, 150, 180])
    f.curve(lambda x: x, 0, 180, color=GREY, width=1.2)
    xs = [20, 40, 60, 80, 100, 120, 140, 160]
    for v, dash, width in ((10, "solid", 1.4), (20, "dashed", 1.6), (50, "solid", 2.4)):
        ys = [seen(v, x) for x in xs]
        f.curve((xs, ys), 20, 160, color=EDGE, width=width, dash=dash)
        x, y = f(160, ys[-1])
        c.text((x + 0.15, y + {10: 0.15, 20: -0.12, 50: -0.12}[v]), STRUT + f"{v} mm³", pos="right", color=EDGE)
    c.text((f(180, 180)[0] + 0.1, f(180, 178)[1]), STRUT + "no weight", pos="right", color=GREY)
