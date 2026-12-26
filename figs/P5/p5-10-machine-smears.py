"""P5, Chapter 10, fig:wid-smear. A window that is wider than the line, at three places, and what the machine writes down."""

import numpy as np
from _p5_10 import FULL, GREY, INK, MEET, TOOL, W, Graph, figure, gauss, page, say, says, seen, tint

H, STEP = 3.6, 0.001
X = np.arange(-3, 3 + STEP / 2, STEP)
TRUE = 10 ** (-1.0 / (1 + (2 * X / 0.13) ** 2))
SEEN = seen(TRUE, STEP, 0.25)
assert abs(-np.log10(SEEN.min()) - 0.40) < 0.006


@figure("p5-10-machine-smears", size=(FULL, H), kind="drawing",
        alt="Above, the light behind the tube: a thin cut down to 10 percent. Three windows, each drawn as a soft grey hill wider than the cut, stand to its left, on it and beside it. Below, what the machine writes at these three places as dots on a broad shallow curve that goes down only to 40 percent.")
def draw(c):
    page(c, FULL, H)
    keep = np.abs(X) <= 0.6
    a = Graph(c, (1.3, 5.25, W - 0.35, 8.55), (-0.6, 0.6), (0, 105))
    b = Graph(c, (1.3, 1.05, W - 0.35, 4.35), (-0.6, 0.6), (0, 105))
    for m, tone in ((-0.35, 0.75), (0.0, 0.6), (0.2, 0.75)):
        v = np.linspace(m - 0.24, m + 0.24, 61)
        c.polygon(a.at([(v[0], 0), *[(float(k), 60 * gauss(float(k), m, 0.25)) for k in v], (v[-1], 0)]), color=TOOL, fill=tint(TOOL, tone), width=0.9, opacity=0.6)
        s = float(np.interp(m, X, SEEN)) * 100
        c.arrow((a.x(m), a.r[1] - 0.1), (b.x(m), b.y(s) + 0.17), color=TOOL, width=1.2)
        b.dot(m, s, 0.11, TOOL)
    a.line(list(zip(X[keep][::4], 100 * TRUE[keep][::4], strict=True)), MEET, 1.8)
    b.line(list(zip(X[keep][::4], 100 * TRUE[keep][::4], strict=True)), MEET, 0.8, "dotted")
    b.line(list(zip(X[keep][::4], 100 * SEEN[keep][::4], strict=True)), INK, 1.8)
    a.frame((0, 50, 100), grid=False)
    b.frame((0, 50, 100), [(v, f"{v:g}".replace("-", "−")) for v in (-0.6, -0.4, -0.2, 0, 0.2, 0.4, 0.6)], grid=False)
    b.names("distance from the middle, cm⁻¹")
    say(c, 1.2, 8.88, r"light behind the tube, \%, and three windows", pos="right", color=GREY)
    say(c, 1.55, b.y(22), [r"what the machine", r"writes, \%"], pos="right", color=GREY)
    say(c, b.x(0.17), b.y(25), "true: down to 10", pos="right", color=MEET)
    say(c, b.x(0.17), b.y(25) + 0.45, "seen: down to 40", pos="right", color=INK)
    says(c, W - 0.35, 1.4, "calculated")
