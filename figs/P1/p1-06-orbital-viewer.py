"""P1, Chapter 6, fig:orb-orbital-viewer. The still picture: 2p along z as a cloud, as a slice with the line of 90 percent, and
as a radial graph. On the web the moving figure `orbital` of chb takes its place."""

import math

import numpy as np
from _p1_06 import A0, SHADE, page, speckle
from _p1_06d import MINUS, PLUS, RING, peaks, shell, slice_dots

from chb import orbitals
from chb.figlib import FULL, figure
from chb.figlib import physics as ph
from chb.figlib.models import view

S = 1.75 / 560                            # cm for 1 pm
CLOUD = orbitals.cloud(2, 1, 0, 1500)
# the surface of 90 percent: psi has the same size on it, and 90 percent of the dots have a larger one
_all = orbitals.cloud(2, 1, 0, 20000)
EDGE = float(np.quantile(np.abs(orbitals.psi(2, 1, 0, _all[:, :3])), 0.1))


def edge(t):
    """The two distances in pm where the direction t from the axis cuts the surface, or nothing."""
    r = np.linspace(0.01, 14, 6000)
    f = np.abs(orbitals.radial(2, 1, r) * math.sqrt(3 / (4 * math.pi)) * math.cos(t)) - EDGE
    at = np.nonzero(np.sign(f[1:]) != np.sign(f[:-1]))[0]
    return [float(r[i]) * A0 for i in at]


@figure("p1-06-orbital-viewer", size=(FULL, 2.25), kind="orbital", aspect="auto",
        alt="Three pictures of the orbital 2p along the z axis. Left: a cloud of dots with one half above and one below, in "
            "two colours, with three axes. Middle: a slice through the nucleus with two closed curves, one round each half, "
            "that hold 90 percent of the dots. Right: the radial graph, one hill that is highest at 212 picometres.")
def viewer(c):
    page(c, 13.46, 5.7)
    a = np.array((2.2, 3.15))
    for name, q in (("x", (0, 0, 1)), ("y", (1, 0, 0)), ("z", (0, 1, 0))):
        v = 1.95 * view(q, 30, 15)[:2]
        c.segment(a - v, a + v, color=SHADE, width=0.5)
        c.label(a + v, name, pos=math.degrees(math.atan2(v[1], v[0])), tick=True, size="footnotesize")
    seen = view(CLOUD[:, [1, 2, 0]], 30, 15) * A0
    for sign, colour in ((1, PLUS), (-1, MINUS)):
        speckle(c, (a + S * p[:2] for p, d in zip(seen, CLOUD) if d[3] == sign and math.hypot(*p[:2]) < 610), colour=colour, size=1.0)
    b = (6.6, 3.15)
    for sign, colour in ((1, PLUS), (-1, MINUS)):
        speckle(c, ((b[0] + S * y, b[1] + S * z) for y, z, s in slice_dots(2, 1, 0, 1300) if s == sign and math.hypot(y, z) < 610),
                colour=colour, size=0.8)
    for up in (1, -1):
        near, far = [], []
        for t in np.linspace(-math.pi / 2, math.pi / 2, 361):
            e = edge(t)
            if len(e) == 2:
                near.append((b[0] + S * e[0] * math.sin(t), b[1] + up * S * e[0] * math.cos(t)))
                far.append((b[0] + S * e[1] * math.sin(t), b[1] + up * S * e[1] * math.cos(t)))
        c.path(far + near[::-1], color="ink", width=1.0, closed=True, layer=3)
    c.segment((b[0] - 1.9, b[1]), (b[0] + 1.9, b[1]), color=RING, width=1.1, dash="dashed", layer=3)
    f = ph.Frame(c, (0, 800), (0, 40), box=(9.6, 1.3, 13.0, 4.6))
    f.axes("", "", xticks=(0, 200, 400, 600, 800), yticks=(0, 20, 40))
    f.curve(lambda r: shell(2, 1, r), 0, 800, color="#1D4ED8", width=1.6)
    assert abs(peaks(2, 1)[0] - 212) <= 1
    c.text((11.3, 0.78), "distance in pm", pos="center", gap=0, size="footnotesize")
    c.text((9.6, 4.85), "dots in a shell of 1 pm", pos="above right", gap=0, size="footnotesize")
    c.text((a[0], 0.2), "a cloud", pos="center", gap=0)
    c.text((b[0], 0.2), "a slice and the 90 percent line", pos="center", gap=0)
    c.text((11.3, 0.2), "a radial graph", pos="center", gap=0)
