"""P7, Chapter 13, fig:pwr-guests-that-meet. Three kinds of guests in one host, and the voltage of each."""

import math

from _p7_13 import LITHIUM, MARK, STRUT, bead, box, graph, page

from chb.figlib import FULL, figure

RTF = 25.693                                           # mV at 25 degrees Celsius
RANDOM = {0, 3, 4, 8, 11, 12, 15, 17, 18, 19, 21, 22}
KINDS = (("do not care", 0, RANDOM), ("keep apart", -3, {k for k in range(24) if (k // 6 + k % 6) % 2 == 0}), ("sit together", 4, {k for k in range(24) if k % 6 < 3}))
assert all(len(taken) == 12 for _, _, taken in KINDS)


def volts(x, w):
    """E minus the constant part, mV; w is Omega in units of RT."""
    return -RTF * (math.log(x / (1 - x)) + w * (1 - 2 * x))


assert round(volts(0.2, 0) - volts(0.8, 0)) == 71


@figure("p7-13-guests-that-meet", size=(FULL, 3.3), kind="three-views",
        alt="Three columns, each with a house of 24 rooms, half full, and a graph of voltage against the share of full rooms. Do not care: balls in disorder, a gently falling line. Keep apart: balls in every second room, a line that falls more steeply. "
            "Sit together: all balls in the left half, a level line, with a dashed curve that dips below it and rises above it.")
def guests(c):
    page(c, FULL, 3.3)
    for n, (name, w, taken) in enumerate(KINDS):
        x0 = 1.55 + 4.1 * n
        for k in range(24):
            a, b = x0 + 0.15 + 0.5 * (k % 6), 5.45 + 0.5 * (k // 6)
            box(c, a, b, a + 0.5, b + 0.5, colour="muted", width=0.5)
            if k in taken:
                bead(c, a + 0.25, b + 0.25, 0.16)
        c.text((x0 + 1.65, 7.85), STRUT + name)
        f = graph(c, (0, 1), (-150, 150), (x0, 1.2, x0 + 3.3, 4.75), (0, 0.5, 1), (-100, 0, 100), "share of full rooms" if n == 1 else "", "", xl=["0", "0.5", "1"], yl=["−100", "0", "100"] if n == 0 else ["", "", ""])
        xs = [0.004 + 0.992 * k / 400 for k in range(401)]
        if w <= 2:
            c.curve([f(x, volts(x, w)) for x in xs if abs(volts(x, w)) <= 150], color=LITHIUM, width=1.9)
            continue
        lo, hi = 1e-6, 0.3                                    # the border of parting, where the curve is back at zero
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if volts(mid, w) > 0 else (lo, mid)
        assert 0.01 < lo < 0.03
        c.curve([f(x, volts(x, w)) for x in xs if lo < x < 1 - lo], color="muted", width=1.0, dash="dashed")
        for keep in ([x for x in [lo * k / 60 for k in range(1, 61)]], [1 - lo * k / 60 for k in range(60, 0, -1)]):
            c.curve([f(x, volts(x, w)) for x in keep if abs(volts(x, w)) <= 150], color=LITHIUM, width=1.9)
        c.segment(f(lo, 0), f(1 - lo, 0), color=LITHIUM, width=1.9, layer=MARK)
    c.text((0.35, 2.97), STRUT + r"\rotatebox{90}{voltage, mV}")
