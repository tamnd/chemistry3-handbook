"""E1, Chapter 10, fig:glu-gecko-without-glue. The foot of a gecko, and hairs that split."""

from _e1_10 import GROUND_EDGE, WATER, area, page, tint, words

from chb.figlib import FULL, figure, photo

HAIR = "#7C5C3B"


@figure("e1-10-gecko-without-glue", size=(FULL, 3.0), kind="photograph",
        alt="Left: a photograph of the foot of a gecko on glass, seen from below. Five wide toes spread out, each with pale bands across it. Right: a drawing of three hairs on a toe that come down to the "
            "glass. Each hair splits twice, and each last branch ends in a small flat plate that lies on the glass.")
def gecko(c):
    page(c, FULL, 3.0)
    p = photo.show(c, photo.read("photos/gecko-foot-on-glass"), 6.35, (0.1, 7.3))
    assert p
    x0, x1 = 7.2, 13.3
    area(c, [(x0, 6.2), (x1, 6.2), (x1, 6.75), (x0, 6.75)], "#E7D3B8", GROUND_EDGE)
    area(c, [(x0, 1.45), (x1, 1.45), (x1, 1.85), (x0, 1.85)], tint(WATER, 0.75), "ink", 0.8)
    for k in range(3):
        x = 8.2 + 2.05 * k
        c.segment((x, 6.2), (x, 4.7), color=HAIR, width=3.4)
        for s in (-1, 1):
            a = (x + 0.48 * s, 3.5)
            c.segment((x, 4.72), a, color=HAIR, width=2.0)
            for t in (-1, 0, 1):
                b = (a[0] + 0.3 * t, 2.05)
                c.segment(a, b, color=HAIR, width=1.1)
                c.path([b, (b[0] + 0.02, 1.9), (b[0] + 0.2, 1.88)], color=HAIR, width=1.8)
    words(c, 10.25, 7.1, "the skin of the toe")
    words(c, 9.22, 5.55, "a hair")
    words(c, 10.25, 1.15, "the glass; one end is 200 nm wide")
