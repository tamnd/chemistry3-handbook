"""I2, Chapter 4, fig:cfs-error-split. The wrong picture of one orbital cut in two, and the right one of a set in two groups."""

from _i2 import cross, hook
from _i2_04 import AIMS, BETWEEN, FIVE, GREY, LOBES, _lobe, cloud, page, panel, tint

from chb.figlib import FULL, figure


@figure("i2-04-error-split-orbital", size=(FULL, 2.2), aspect="auto", kind="orbital",
        alt="Left, with a cross: one clover leaf with four lobes, an arrow, and two halves with two lobes each. Right, with a hook: five whole clouds "
            "in one row, an arrow, and the same five whole clouds in two rows, two above and three below.")
def error_split_orbital(c):
    page(c, FULL, 2.2)
    panel(c, 0.1, 0.1, 4.7, 5.45, "wrong")
    panel(c, 4.9, 0.1, 13.35, 5.45, "right")
    cross(c, 0.6, 5.1)
    hook(c, 5.4, 5.1)
    cloud(c, (1.3, 2.6), "x2-y2", 0.8, turn=-90, tilt=90, hue=GREY, axes=0)
    c.arrow((2.25, 2.6), (2.85, 2.6))
    for y, keep, hue in ((3.6, (0, 1), AIMS), (1.6, (2, 3), BETWEEN)):
        half(c, (3.75, y), keep, hue)
    for k, name in enumerate(FIVE):
        cloud(c, (5.65 + 0.77 * k, 2.6), name, 0.4, hue=GREY, axes=0, metal=0.04)
    c.arrow((9.3, 2.6), (9.9, 2.6))
    for k, name in enumerate(("z2", "x2-y2")):
        cloud(c, (11.1 + 1.05 * k, 3.7), name, 0.5, axes=0, metal=0.04)
    for k, name in enumerate(("xy", "xz", "yz")):
        cloud(c, (10.55 + 1.05 * k, 1.7), name, 0.5, axes=0, metal=0.04)
    c.text((2.4, 0.5), "one orbital, cut", gap=0, color="muted")
    c.text((9.1, 0.5), "five before, five after", gap=0, color="muted")


def half(c, o, keep, hue):
    """Two lobes of the clover leaf: a drawing of the error."""
    for k in keep:
        way = LOBES["x2-y2"][k]
        pts = [(o[0] + 0.8 * x, o[1] + 0.8 * y) for x, y in _lobe("x2-y2", way, -90, 90)]
        c.polygon(pts, fill=tint(hue, 0.58), color=hue, width=1.0)
