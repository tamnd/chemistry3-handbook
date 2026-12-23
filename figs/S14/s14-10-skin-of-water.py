"""S14, Chapter 10, fig:ice-skin-of-water. A molecule inside the water, and one at the top."""

from _s14 import MARK, page
from _s14_10 import HALF, WET, dots, step, water

from chb.figlib import BACK, FULL, figure, tint

LONG, FAR, R = 0.72, 2.0, 0.33


def four(c, m, ways):
    """A molecule at m that gives two H downward and takes two from above; ways has the neighbours that are there."""
    down = {"dl": -90 - HALF, "dr": -90 + HALF}
    up = {"ul": 90 + HALF, "ur": 90 - HALF}
    h = dict(zip(down, water(c, m, -90, r=R, long=LONG, width=3.0), strict=True))
    for k, a in down.items():
        if k in ways:
            q = step(m, a, FAR)
            water(c, q, a, r=R, long=LONG, width=3.0)
            dots(c, h[k], q, 0.22, R, r=0.05, gap=0.17)
    for k, a in up.items():
        if k in ways:
            q = step(m, a, FAR)
            g = water(c, q, a + 180 + (HALF if k == "ul" else -HALF), r=R, long=LONG, width=3.0)
            near = min(g, key=lambda p: (p[0] - m[0]) ** 2 + (p[1] - m[1]) ** 2)
            dots(c, near, m, 0.22, R, r=0.05, gap=0.17)
    c.circle(m, 0.52, color=MARK, width=1.4)


@figure("s14-10-skin-of-water", size=(FULL, 2.9), kind="particles",
        alt="Two pictures of water molecules. Inside the water a molecule has dotted lines to four neighbours, two above and two below. At the top of the water a molecule has lines "
            "to two neighbours below; above it is air.")
def skin(c):
    page(c, FULL, 2.9)
    c.text((0.3, 7.05), "(a)", pos="right", gap=0)
    c.text((6.95, 7.05), "(b)", pos="right", gap=0)
    c.polygon([(0.95, 1.1), (6.35, 1.1), (6.35, 6.75), (0.95, 6.75)], fill=tint(WET, 0.88), color=None, layer=BACK)
    c.polygon([(7.6, 1.1), (13.0, 1.1), (13.0, 4.75), (7.6, 4.75)], fill=tint(WET, 0.88), color=None, layer=BACK)
    c.segment((7.6, 4.75), (13.0, 4.75), color=WET, width=1.3)
    four(c, (3.65, 3.9), ("ul", "ur", "dl", "dr"))
    four(c, (10.3, 4.15), ("dl", "dr"))
    c.text((10.3, 6.2), "air: no neighbour above", size="small")
    c.text((3.65, 0.6), "inside: four neighbours", size="small")
    c.text((10.3, 0.6), "at the top: no line goes up", size="small")
