"""F1, Chapter 1, fig:uni-inverse-temperature. °C, K and 10³ K/T as three rulers, the first two in step and the third backwards."""

from _f1_01 import NUMBER, UNIT, WHOLE

from chb.figlib import FULL, figure

ZERO = 273.15
assert round(1000 / (25 + ZERO), 3) == 3.354


@figure("f1-01-inverse-temperature", size=(FULL, 2.5), kind="graph",
        alt="Three rulers. The first goes from 0 to 100 degrees Celsius, the second shows the same temperatures from 273 to 373 kelvin, in step "
            "with the first. The third is a ruler of 1000 kelvin over T with even marks from 2.7 to 3.6. On it 100 degrees Celsius is at the left "
            "end and 0 degrees at the right end, and the steps of 20 degrees get longer toward the cold side. Thin lines join the same "
            "temperature on the second and the third ruler and cross each other.")
def inverse_temperature(c):
    c.fixed = 1.0
    x0, w = 2.5, 10.3

    def even(t):
        return x0 + w * t / 100

    def back(t):
        lo, hi = 1000 / (100 + ZERO), 1000 / ZERO
        return x0 + w * (1000 / (t + ZERO) - lo) / (hi - lo)

    ys = (4.7, 3.55, 0.35)
    for y, name, colour in zip(ys, ("$t$ in °C", "$T$ in K", r"$10^3\,\mathrm{K}/T$"), (NUMBER, NUMBER, UNIT), strict=True):
        c.segment((x0 - 0.15, y), (x0 + w + 0.15, y), color=colour, width=1.5)
        c.text((0, y), name, pos="right", gap=0, color=colour)
    for t in range(0, 101, 20):
        c.segment((even(t), ys[0] - 0.1), (even(t), ys[0] + 0.1), color=NUMBER, width=1.1)
        c.text((even(t), ys[0] + 0.4), str(t), pos="center", color=NUMBER)
        c.segment((even(t), ys[1] - 0.1), (even(t), ys[1] + 0.1), color=NUMBER, width=1.1)
        c.text((even(t), ys[1] + 0.4), str(round(t + ZERO)), pos="center", color=NUMBER)
        c.segment((even(t), ys[1] - 0.15), (back(t), ys[2] + 0.15), color="muted", width=0.8)
        c.circle((back(t), ys[2]), 0.08, fill="muted", color="none")
    c.segment((even(25), ys[1] - 0.15), (back(25), ys[2] + 0.15), color=WHOLE, width=1.6)
    c.circle((even(25), ys[1]), 0.1, fill=WHOLE, color="none")
    c.circle((back(25), ys[2]), 0.1, fill=WHOLE, color="none")
    for m in range(27, 37):
        t = 10000 / m - ZERO
        c.segment((back(t), ys[2] - 0.12), (back(t), ys[2]), color=UNIT, width=1.0)
        c.text((back(t), ys[2] - 0.45), f"{m / 10:.1f}", pos="center", color=UNIT)
