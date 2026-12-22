"""P1, Chapter 12, fig:mag-nitrogen-falls-oxygen-stays. Two cold liquids between the poles of one magnet."""

from _p1_12 import IRON, NITROGEN, OXYGEN, UP, MARK, poles

from chb.figlib import FULL, figure, tint

COLOURS = "real"


def vessel(c, x, y, liquid):
    """A tilted vessel whose lip is at (x, y)."""
    a = [(x, y), (x - 0.55, y - 0.22), (x - 1.2, y + 0.75), (x - 0.25, y + 1.3), (x + 0.15, y + 0.35)]
    c.polygon([(x, y), (x - 0.55, y - 0.22), (x - 0.98, y + 0.42), (x + 0.02, y + 0.42)], fill=liquid, color=None)
    c.path([a[0], a[1], a[2]], color="ink", width=1.1)
    c.path([a[3], a[0]], color="ink", width=1.1)


@figure("p1-12-nitrogen-falls-oxygen-stays", size=(FULL, 2.35), kind="apparatus",
        alt="Two drawings of a magnet with two poles. On the left liquid nitrogen runs from a vessel through the gap and "
            "falls out below; one arrow, the weight, points down. On the right liquid oxygen forms a pale blue bridge "
            "from pole to pole; the arrow of the weight points down and an equal arrow of the magnet points up.")
def falls_and_stays(c):
    c.fixed = 1.0
    for x, liquid, name in ((0, NITROGEN, "liquid nitrogen"), (7.2, OXYGEN, "liquid oxygen")):
        poles(c, x, 0, gap=1.1)
        vessel(c, x, 1.35, liquid)
        c.text((x + 0.35, 1.85), name, pos="right", gap=1)
    # nitrogen: a stream through the gap, and drops
    c.path([(-0.1, 1.35), (0.05, 1.2), (0.09, -1.25), (-0.07, -1.25), (-0.1, 1.05)], closed=True, fill=NITROGEN,
           color="ink", width=0.6)
    for y in (-1.5, -1.8, -2.15):
        c.circle((0.01, y), 0.08, fill=NITROGEN, color="ink", width=0.6)
    c.arrow((0.42, -0.95), (0.42, -1.75), color="ink", width=1.4)
    c.text((0.42, -1.4), "weight", pos="right", gap=4)
    # oxygen: a bridge between the poles
    top = [(-0.55 + 1.1 * k / 20, 0.36 - 0.2 * (1 - (k / 10 - 1) ** 2)) for k in range(21)]
    low = [(0.55 - 1.1 * k / 20, -0.36 - 0.12 * (1 - (k / 10 - 1) ** 2)) for k in range(21)]
    c.path([(7.2 + a, b) for a, b in top + low], closed=True, fill=OXYGEN, color="ink", width=0.7)
    c.arrow((7.2, -0.15), (7.2, -1.35), color="ink", width=1.4)
    c.arrow((7.2, -0.15), (7.2, 1.25), color=UP, width=1.4)
    c.text((7.2, -1.05), "weight", pos="right", gap=4)
    c.text((7.2, 1.12), "pull of the magnet", pos="right", gap=4, color=UP)
