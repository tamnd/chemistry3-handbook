"""P1, Chapter 6, fig:orb-density-as-shade. A thin slice through the cloud of 1s, and below it the density along the line
through the nucleus."""

from _p1_06 import A0, SHADE, page, speckle
from _p1_06c import WALL, density, one_s

from chb.figlib import WIDE, figure

HALF = 0.15 * A0
SLICE = [(x, y) for x, y, z in one_s(26000) if abs(z) < HALF]
assert 3000 < len(SLICE) < 4600                      # about 15 percent of the dots lie in the slice


@figure("p1-06-density-as-shade", size=(WIDE, 3.0), kind="graph",
        alt="Above, a thin slice through the cloud: a round patch of dots, thick at the nucleus and thin outside. A line runs "
            "through the nucleus. Below, a graph on the same scale of length from minus 200 to 200 picometres: the density "
            "along that line. It has a sharp point of 2.1 dots in a million for each cubic picometre at the nucleus and falls "
            "on both sides to 0.29 at 53 picometres.")
def density_as_shade(c):
    page(c, 10.6, 7.3)
    s, x0, y0 = 4.0 / 200, 5.6, 5.55
    speckle(c, ((x0 + s * x, y0 + s * y) for x, y in SLICE if abs(x) < 215 and abs(y) < 74), size=0.8)
    c.segment((x0 - 4.3, y0), (x0 + 4.3, y0), color="ink", width=0.7)
    c.circle((x0, y0), 0.06, color=None, fill=WALL, layer=3)
    b, h = 1.05, 2.3 / 2.15e-6
    c.segment((x0 - 4.3, b), (x0 + 4.3, b), color="ink", width=0.7)
    for r in (-200, -100, 0, 100, 200):
        c.segment((x0 + s * r, b), (x0 + s * r, b - 0.1), color="ink", width=0.6)
        c.text((x0 + s * r, b - 0.1), str(abs(r)), pos="below", gap=3, size="footnotesize")
    c.text((x0, 0.45), "distance from the nucleus in pm", pos="below", gap=2, size="footnotesize")
    for v in (1, 2):
        y = b + h * v * 1e-6
        c.segment((x0 - 4.3, y), (x0 + 4.3, y), color="#D5D9E0", width=0.5)
        c.text((x0 - 4.35, y), str(v), pos="left", gap=3, size="footnotesize")
    pts = [(x0 + s * r, b + h * density(abs(r))) for r in range(-215, 216)]
    c.path(pts, color="accent", width=1.5)
    for r in (-A0, A0):
        c.segment((x0 + s * r, b), (x0 + s * r, y0), color=SHADE, width=0.6, dash="dashed")
    c.text((x0 + s * A0, b + 1.45), "53 pm: 0.29", pos="right", gap=4, size="footnotesize")
    c.text((x0 - 4.3, b + 2.65), "millionths per pm³", pos="right", gap=2, size="footnotesize")
