"""M2, Chapter 14, fig:flp-minerals. Three ways in which twins show themselves, or do not. Drawings, no measured forms."""

from _m2_14 import (
    BACK,
    BAD,
    COLD,
    FULL,
    MARK,
    SECOND,
    arrow,
    figure,
    page,
    say,
    tint,
)


def cube(c, x, y, a, dx, dy, ink, layer):
    """A cube seen a little from the right and from above."""
    p = [(x, y), (x + a, y - 0.25 * a), (x + a, y + 0.75 * a), (x, y + a)]
    c.polygon(p, color="ink", width=0.9, fill=tint(ink, 0.7), layer=layer)
    c.polygon([p[1], (p[1][0] + dx, p[1][1] + dy), (p[2][0] + dx, p[2][1] + dy), p[2]], color="ink", width=0.9, fill=tint(ink, 0.5), layer=layer)
    c.polygon([p[3], p[2], (p[2][0] + dx, p[2][1] + dy), (p[3][0] + dx, p[3][1] + dy)], color="ink", width=0.9, fill=tint(ink, 0.85), layer=layer)


@figure("m2-14-twins-in-minerals", size=(FULL, 2.5), kind="drawing",
        alt="Left a flat crystal with a corner that goes inward at the top, like the tail of a swallow; a dashed line runs down its middle. In the middle a cube with corners of a second, turned cube coming out of its faces. "
            "Right a six-sided column with a point, with irregular patches of a second colour.")
def minerals(c):
    page(c, FULL, 2.5)
    x = 2.2
    for s, ink in ((-1, COLD), (1, SECOND)):
        c.polygon([(x, 1.5), (x + s * 1.15, 2.2), (x + s * 1.15, 5.7), (x, 4.6)], color="ink", width=1.0, fill=tint(ink, 0.72))
    c.segment((x, 1.25), (x, 5.3), color=BAD, width=1.6, dash="dashed", layer=MARK)
    arrow(c, (x + 0.02, 5.95), (x + 0.02, 5.4), BAD, 1.4)
    say(c, x, 0.75, "gypsum", "side by side")
    x = 6.75
    cube(c, x - 1.1, 2.35, 1.5, 0.75, 0.55, COLD, BACK)
    for a, b, m in (((-0.85, 2.45), (-0.05, 2.65), (-0.95, 1.95)), ((0.75, 2.7), (1.0, 3.75), (1.7, 3.05)), ((-0.35, 4.25), (0.7, 4.15), (0.4, 5.0))):
        c.polygon([(x + a[0], a[1]), (x + b[0], b[1]), (x + m[0], m[1])], color="ink", width=0.8, fill=tint(SECOND, 0.72), layer=MARK)
    say(c, x, 0.75, "fluorite", "through each other")
    x = 11.25
    w = (-1.1, -0.6, 0.6, 1.1)
    for i, shade in ((0, 0.6), (1, 0.78), (2, 0.6)):
        c.polygon([(x + w[i], 1.5), (x + w[i + 1], 1.5), (x + w[i + 1], 4.3), (x + w[i], 4.3)], color="ink", width=1.0, fill=tint(COLD, shade))
        c.polygon([(x + w[i], 4.3), (x + w[i + 1], 4.3), (x, 5.8)], color="ink", width=1.0, fill=tint(COLD, shade + 0.08))
    c.polygon([(x - 0.5, 1.9), (x + 0.1, 1.7), (x + 0.45, 2.3), (x + 0.2, 2.9), (x + 0.4, 3.4), (x - 0.15, 3.7), (x - 0.45, 3.2), (x - 0.25, 2.5)], color=BAD, width=1.0, dash="dashed", fill=tint(SECOND, 0.6), layer=MARK)
    c.polygon([(x + 0.68, 2.6), (x + 1.02, 2.4), (x + 1.0, 3.5), (x + 0.75, 3.8)], color=BAD, width=1.0, dash="dashed", fill=tint(SECOND, 0.5), layer=MARK)
    say(c, x, 0.75, "quartz", "hidden inside")
