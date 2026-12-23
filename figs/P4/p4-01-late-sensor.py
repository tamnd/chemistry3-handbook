"""P4, Chapter 1, fig:rat-late-sensor. A true decay and what a sensor with a response time of 5 s shows, for three speeds."""

import math

from _p4_01 import FULL, HIDDEN, USED, frame, page

from chb.figlib import figure

TAU = 5.0                                              # s


def reading(k, t):
    """The sensor starts with the right value: S(0) = c0 = 1."""
    q = k * TAU
    if abs(q - 1) < 1e-9:
        return (1 + t / TAU) * math.exp(-t / TAU)
    return (math.exp(-k * t) - q * math.exp(-t / TAU)) / (1 - q)


assert round(-math.log(1 - 0.02 * TAU) / 0.02, 1) == 5.3


@figure("p4-01-late-sensor", size=(FULL, 2.3), kind="graph",
        alt="Three graphs with a thin true curve and a thick reading. Left, 0.02 per second over 100 seconds: the thick curve runs beside "
            "the thin one, about 5 seconds later. Middle, 0.2 per second over 30 seconds: the thick curve starts flat and falls much "
            "later. Right, 1 per second over 30 seconds: the thin curve is gone after 5 seconds, and the thick one falls slowly by itself.")
def late(c):
    page(c, FULL, 2.3)
    for j, (k, end, tick, foot) in enumerate(((0.02, 100, 50, "only late"), (0.2, 30, 10, "both"), (1.0, 30, 10, "only the sensor"))):
        x0 = 0.75 + 4.45 * j
        f = frame(c, (0, end), (0, 1.08), (x0, 1.3, x0 + 3.45, 4.75))
        f.axes("t", "S", "s", xticks=range(0, end + 1, tick), yticks=(0, 0.5, 1) if j == 0 else (),
               yticklabels=["0", "0.5", "1"] if j == 0 else (), over=0.2, grid=False)
        f.curve(lambda t, k=k: math.exp(-k * t), 0, end, color=USED, width=0.8)
        f.curve(lambda t, k=k: reading(k, t), 0, end, color=HIDDEN, width=1.9)
        c.label((x0 + 1.75, 5.45), f"k = {k:g}" + "\\,/\\text{s}", pos="center")
        c.text((x0 + 1.75, 0.3), foot, pos="center")
        if j == 0:
            c.text(f(18, reading(k, 18)), "sensor", pos="above right", gap=4, color=HIDDEN)
            c.text(f(30, math.exp(-k * 30)), "truth", pos="below left", gap=4, color=USED)
