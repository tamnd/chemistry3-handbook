"""M1, Chapter 7: inhibitor waits."""

import math

from _m1_07 import GREY, ONE, TWO, graph, page, words

from chb.figlib import FULL, figure


H = 2.4


def flask(stuff, catch, k=0.15, hours=8.0, dt=0.002):
    """Conversion against time. In one hour one unit of radicals is born; `stuff` units of the added substance catch them with the strength `catch`."""
    out, x, z = [(0.0, 0.0)], 0.0, stuff
    for i in range(round(hours / dt)):
        b = catch * z
        m = (-b + math.sqrt(b * b + 4)) / 2                # births 1 = m^2 + catch z m
        z = max(0.0, z - dt * b * m)
        x += dt * k * m * (1 - x)
        out.append(((i + 1) * dt, x))
    return out


@figure("m1-07-inhibitor-waits", size=(FULL, H), aspect="auto", kind="graph",
        alt="Conversion in percent against time in hours. With nothing added the curve climbs at once. With a good inhibitor it lies at zero for two hours and then "
            "climbs like the first. With a retarder it climbs from the start, but more slowly.")
def waits(c):
    page(c, FULL, H)
    f = graph(c, (0, 8), (0, 80), (1.4, 1.15, 9.3, 5.3), (0, 2, 4, 6, 8), (0, 20, 40, 60, 80), "time in hours", "conversion in percent")
    for stuff, catch, ink, dash, label, sub in ((0, 0, GREY, "solid", "nothing added", ""), (2, 400, ONE, "dashed", "good inhibitor", "waits, then the old speed"), (9, 0.35, TWO, "dotted", "retarder", "slower from the start")):
        pts = flask(stuff, catch)
        c.path([f(t, 100 * x) for t, x in pts[::40]], color=ink, width=1.9, dash=dash)
        y = f(0, 100 * pts[-1][1])[1]
        words(c, 9.55, y, label, ink, "right")
        if sub:
            words(c, 9.55, y - 0.4, sub, "mutedtext", "right")
