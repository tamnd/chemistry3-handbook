"""T2, Chapter 2, the pictures of the film: its profile, how it drains, and a coat of paint."""

from _t2 import GREY, says
from _t2_02 import (AMBER, BACK, BLUE, FULL, MOMENTUM, ROSE, SYRUP, WATER, dot, drain, face, flux, graph, hatch, math, page, rect, tint, words)

from chb.figlib import figure

PAINT = "#B91C1C"


@figure("t2-02-film-profile", size=(FULL, 2.9), kind="graph",
        alt="The speed in a film of syrup of 1 mm against the way from the free face to the wall. It is 10.8 centimetres in a second at the "
            "face, where the curve is level, and zero at the wall. A dashed line at 7.2 is the mean.")
def profile(c):
    page(c, FULL, 2.9)
    g = graph(c, (3.0, 1.4, 10.0, 6.1), (0, 1), (0, 12), [0, 0.2, 0.4, 0.6, 0.8, 1], [0, 4, 8, 12], "way from the face to the wall in mm",
              "speed in cm/s, downwards")
    rect(c, 3.0, 1.4, 10.0, 6.1, colour=None, fill=AMBER, k=0.92, width=0, layer=BACK)
    hatch(c, 10.0, 1.4, 10.4, 6.1)
    top = 100 * face(1e-3)
    c.path([g(k / 50, top * (1 - (k / 50) ** 2)) for k in range(51)], color=MOMENTUM, width=2.0)
    c.segment(g(0, 2 * top / 3), g(1, 2 * top / 3), color=ROSE, width=1.0, dash="dashed")
    words(c, *(g(0.12, 7.2)[0], g(0, 6.5)[1]), "mean: 7.2", pos="right", colour=ROSE)
    words(c, g(0.03, 0)[0], g(0, 11.5)[1], "10.8 at the face", pos="right", colour=MOMENTUM)
    words(c, 1.25, 3.7, ["air:", "nothing", "crosses"])
    words(c, 10.7, 3.7, ["wall:", "speed zero,", "flux greatest"], pos="right")
    flux(c, (5.4, 2.0), (6.0, 2.0), "momentum", width=1.0)
    flux(c, (7.4, 2.0), (9.0, 2.0), "momentum", width=2.2)
    says(c, 13.2, 0.3, "computed")


@figure("t2-02-film-on-sheet-shape", size=(FULL, 2.9), kind="graph",
        alt="Three sheets of 10 cm with a film of syrup after 30 seconds, 2 minutes and 8 minutes. Each film is thin at the top and thick at "
            "the bottom, like half a parabola on its side: 124, 62 and 31 micrometres at the lower edge.")
def shape(c):
    page(c, FULL, 2.9)
    y0, y1 = 1.4, 6.4                                                  # 10 cm on 5 cm
    for x, t, name in ((1.5, 30, "after 30 s"), (6.6, 120, "after 2 min"), (10.3, 480, "after 8 min")):
        c.path([(x + 50 * 500 * drain(0.10 * (k / 80) ** 2, t), y1 - (y1 - y0) * (k / 80) ** 2) for k in range(81)] + [(x, y0)], closed=True, color=AMBER, width=1.2,
               fill=tint(AMBER, 0.62), layer=BACK)
        rect(c, x - 0.12, y0, x, y1, colour=GREY, fill=GREY, k=0.5, width=0.7)
        d = 1e6 * drain(0.10, t)
        words(c, x - 0.1, 0.85, f"{d:.0f} µm at the edge", pos="right", colour=AMBER)
        words(c, x - 0.1, 6.85, name, pos="right")
    c.arrow((0.95, y0), (0.95, y1), color="ink", width=0.7, both=True)
    words(c, 0.85, 3.9, ["10", "cm"], pos="left")
    says(c, 13.2, 0.3, "computed")


@figure("t2-02-film-gets-thin", size=(FULL, 2.9), kind="graph",
        alt="The mean thickness of the film on a sheet of 10 cm against the time from 0 to 10 minutes. The curve for syrup falls from more "
            "than 100 micrometres to 59 after one minute and 29 after four minutes. The curve for water lies near the bottom, at 9 after one minute.")
def thin(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.3, 1.4, 10.9, 6.2), (0, 10), (0, 120), [0, 1, 2, 4, 6, 8, 10], [0, 30, 60, 90, 120], "time in minutes", "mean film in µm")
    mean = lambda m, of: 2e6 / 3 * drain(0.10, 60 * m, of)             # noqa: E731
    for of, col, name in ((SYRUP, AMBER, "syrup"), (WATER, BLUE, "water")):
        first = (mean(1, of) / 120) ** 2
        ms = [max(first, 0.004) * (10 / max(first, 0.004)) ** (k / 120) for k in range(121)]
        c.path([g(m, mean(m, of)) for m in ms], color=col, width=2.0)
        words(c, 11.1, g(0, mean(10, of))[1] + 0.05, name, pos="right", colour=col)
    for m, t in ((1, "1 min: 59 µm"), (4, "4 min: 29 µm")):
        dot(c, *g(m, mean(m, SYRUP)), 0.1, AMBER)
        words(c, g(m, 0)[0] + 0.2, g(0, mean(m, SYRUP))[1] + 0.3, t, pos="right", colour=AMBER)
    says(c, 13.2, 0.3, "computed")


@figure("t2-02-paint-and-runs", size=(FULL, 2.8), kind="drawing",
        alt="Two walls with paint. On the left a thin coat with a short arrow for its speed and an even edge. On the right a coat of twice "
            "the thickness with an arrow four times as long, and tears that run down the wall.")
def paint(c):
    page(c, FULL, 2.8)
    for x, d, name, v in ((0.6, 0.28, "thin coat", 0.55), (7.3, 0.56, "twice the thickness", 2.2)):
        # cut from the side
        hatch(c, x + 0.9, 1.5, x + 1.3, 5.7)
        rect(c, x + 0.9 - d, 1.5, x + 0.9, 5.7, colour=PAINT, fill=PAINT, k=0.5, width=0.8)
        c.arrow((x + 0.72 - d, 5.0), (x + 0.72 - d, 5.0 - v), color="ink", width=1.4)
        words(c, x + 0.9, 0.95, "from the side")
        # from the front
        rect(c, x + 2.3, 1.5, x + 5.3, 5.7, colour=GREY, fill=GREY, k=0.94, width=0.8, layer=BACK)
        n = 90
        low = []
        for k in range(n + 1):
            s = k / n
            y = 3.6
            if d > 0.4:
                y -= sum(a * math.exp(-(((s - m) / 0.045) ** 2)) for m, a in ((0.12, 1.0), (0.33, 1.7), (0.55, 0.7), (0.74, 1.5), (0.92, 0.9)))
            low.append((x + 2.3 + 3.0 * s, y))
        c.path([(x + 2.3, 5.7), *low, (x + 5.3, 5.7)], closed=True, color=PAINT, width=0.8, fill=tint(PAINT, 0.5))
        words(c, x + 3.8, 0.95, "from the front")
        words(c, x + 2.95, 6.35, name)
