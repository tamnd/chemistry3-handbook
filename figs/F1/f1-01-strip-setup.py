"""F1, Chapter 1, fig:uni-strip-setup. The strip of coffee filter, the cup, and the wet edge at three times (simulated)."""

from _f1_01 import NUMBER, WATER, WHOLE
from _f1_01b import front

from chb.figlib import FULL, figure

U = 0.4                                           # figure cm for each real cm
W = 2 * U                                         # the strip is 2 cm wide
HEIGHTS = [(30, "30 s"), (120, "2 min"), (300, "5 min")]
assert [round(front(t)) for t, _ in HEIGHTS] == [21, 40, 61]


def strip(c, x, y, top, wet=None, numbers=True):
    """A strip with its lower end at (x, y), `top` cm long, the wet part up to `wet` mm above the line 0."""
    c.polygon([(x, y), (x + W, y), (x + W, y + top * U), (x, y + top * U)], fill="white", color="muted", width=0.9)
    if wet is not None:
        h = (1 + wet / 10) * U
        c.polygon([(x, y), (x + W, y), (x + W, y + h), (x, y + h)], fill="#9FC3DE", color="none", width=0)
        c.segment((x, y + h), (x + W, y + h), color=NUMBER, width=1.8)
    for k in range(7):
        h = y + (1 + k) * U
        c.segment((x, h), (x + W, h), color="ink", width=1.3 if k == 0 else 0.6)
        if numbers:
            c.text((x + W + 0.12, h), str(k), pos="right", gap=0)


@figure("f1-01-strip-setup", size=(FULL, 2.6), panels=3, kind="apparatus",
        alt="Left: a strip of paper with seven lines, numbered from 0 to 6. The line 0 is one centimetre above the lower end. Middle: the "
            "strip hangs from a pencil that lies on a cup, and the line 0 is at the surface of the water. Right: three strips after 30 "
            "seconds, 2 minutes and 5 minutes. The wet edge is near the lines 2, 4 and 6.")
def strip_setup(paper, cup, later):
    c = paper
    c.fixed = 1.0
    strip(c, 0, 0, 11)
    c.segment((-0.3, 0), (-0.3, U), color=WHOLE, width=1.0)
    for y in (0, U):
        c.segment((-0.4, y), (-0.2, y), color=WHOLE, width=1.0)
    c.text((-0.5, U / 2), "1 cm", pos="left", gap=0, color=WHOLE)
    c.segment((0, 11 * U + 0.15), (W, 11 * U + 0.15), color=WHOLE, width=1.0)
    c.text((W / 2, 11 * U + 0.4), "2 cm", pos="center", color=WHOLE)
    c.view(-1.7, 1.9, -0.5, 5.0)

    c = cup
    c.fixed = 1.0
    w, h, low = 2.9, 9.2 * U, 0.5 * U
    x = (w - W) / 2
    c.polygon([(0.06, 0), (w - 0.06, 0), (w - 0.03, low + U), (0.03, low + U)], fill=WATER, color="none", width=0)
    strip(c, x, low, 8.7)
    c.segment((0.03, low + U), (w - 0.03, low + U), color=NUMBER, width=0.8)
    c.path([(0, h), (0.08, 0), (w - 0.08, 0), (w, h)], color="ink", width=1.4)
    c.segment((-0.35, h + 0.08), (w + 0.35, h + 0.08), color="#C48A2C", width=4.5)
    c.text((w / 2, h + 0.42), "pencil", pos="center")
    c.view(-0.5, 3.4, -0.5, 5.0)

    c = later
    c.fixed = 1.0
    c.polygon([(-0.25, 0), (3.45, 0), (3.45, low + U), (-0.25, low + U)], fill=WATER, color="none", width=0)
    for k, (t, words) in enumerate(HEIGHTS):
        strip(c, 1.2 * k, low, 8.7, wet=front(t), numbers=False)
        c.text((1.2 * k + W / 2, h + 0.42), words, pos="center", color=NUMBER)
    c.view(-0.35, 3.55, -0.5, 5.0)
