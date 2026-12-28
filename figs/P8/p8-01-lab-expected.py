import math

from _p8 import EDGE, REPEL, STRUT, WATER, dot, page
from _p8_drop import share, water

from chb.figlib import FULL, MARK, figure
from chb.figlib import physics as ph

G = 9.81


def density(t):
    """Water, kg/m3, the formula of G. S. Kell."""
    return (999.83952 + 16.945176 * t - 7.9870401e-3 * t ** 2 - 46.170461e-6 * t ** 3 + 105.56302e-9 * t ** 4
            - 280.54253e-12 * t ** 5) / (1 + 16.879850e-3 * t)


def fifty(t, radius):
    """Mass of fifty slow drops in g for a tip with the outer radius in mm."""
    gamma = water(t) / 1000
    return 50e3 * 2 * math.pi * radius / 1000 * gamma / G * share(gamma / (density(t) * G) * 1e6 / radius ** 2)


assert abs(fifty(10, 2.0) - 3.07) < 0.02 and abs(fifty(45, 2.0) - 2.83) < 0.02


@figure("p8-01-lab-expected", size=(FULL, 2.7), kind="graph",
        alt="Mass of fifty drops against temperature from 0 to 50 degrees. For a tip of 2 millimetres the line falls from 3.1 to 2.8 "
            "grams. Dashed lines for 1.8 and 2.2 millimetres lie about 0.3 grams lower and higher. A bar of 0.06 grams shows one "
            "lost drop.")
def expected(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (0, 50), (2.4, 3.6), box=(1.5, 1.25, 10.4, 6.2))
    f.axes("", "", xticks=range(0, 51, 10), yticks=[2.4, 2.7, 3.0, 3.3, 3.6], yticklabels=["2.4", "2.7", "3.0", "3.3", "3.6"], over=0.15)
    ts = [n / 2 for n in range(101)]
    for radius, dash, width in ((2.2, "dashed", 1.0), (2.0, "solid", 1.8), (1.8, "dashed", 1.0)):
        ys = [fifty(t, radius) for t in ts]
        f.curve((ts, ys), color=EDGE if radius == 2.0 else WATER, dash=dash, width=width)
        c.text(f(50, ys[-1]), STRUT + f"tip of {radius:.1f} mm", pos="right", gap=4)
    for t in (10, 45):
        dot(c, f(t, fifty(t, 2.0)), EDGE, 0.1)
    c.segment(f(27, 3.03), f(27, 3.09), color=REPEL, width=2.4, layer=MARK)
    c.text(f(27.6, 3.09), STRUT + "one lost drop", pos="right", color=REPEL, gap=2)
    c.text(f(25, 2.4) - (0, 0.85), STRUT + "temperature, °C")
    c.text((1.7, 6.45), STRUT + "mass of fifty drops, g", pos="right", gap=0)
