"""S14, Chapter 3, fig:brg-crystal-meter. Tube, slit, crystal and chamber from above, with the angle and twice the angle."""

from _s14_03 import FILL, RAY, STEEL, STRUT, along, page, tint

from chb.figlib import FULL, figure

A = 24.0


def turned(p, angle, pts):
    """Points (along, across) in a piece that is turned by the angle around p."""
    return [along(along(p, angle, u), angle + 90, v) for u, v in pts]


@figure("s14-03-first-crystal-meter", size=(FULL, 2.75), kind="apparatus",
        alt="From above. A tube on the left sends a thin violet beam through two slits to a crystal on a round table with a scale. The face of the crystal makes the angle theta with the beam. The reflected ray goes to a long chamber on an arm. The angle between the old way of the beam and the reflected ray is two theta.")
def crystal_meter(c):
    page(c, FULL, 2.75)
    o = (6.6, 2.35)
    c.circle(o, 1.95, color=STEEL, width=1.0, fill=tint(STEEL, 0.92), layer=FILL)
    for t in range(0, 360, 10):
        c.segment(along(o, t, 1.95), along(o, t, 1.95 - (0.22 if t % 30 == 0 else 0.12)), color=STEEL, width=0.7)
    c.rounded_rect(0.2, o[1] - 0.55, 1.6, o[1] + 0.55, 0.12, color="ink", width=1.0, fill="light")
    for x in (2.7, 3.9):
        for s in (1, -1):
            c.path([(x, o[1] + s * 0.07), (x + 0.16, o[1] + s * 0.07), (x + 0.16, o[1] + s * 0.95), (x, o[1] + s * 0.95)], closed=True, color="ink", width=0.8, fill="#6B7280")
    c.path(turned(o, A, [(-1.15, 0), (1.15, 0), (1.15, -0.55), (-1.15, -0.55)]), closed=True, color="#1D4ED8", width=1.0, fill=tint("#2563EB", 0.6))
    for v in (0.14, 0.28, 0.42):
        c.path(turned(o, A, [(-1.1, -v), (1.1, -v)]), color="#1D4ED8", width=0.6)
    c.path(turned(o, 2 * A, [(2.35, 0.42), (5.0, 0.42), (5.0, -0.42), (2.35, -0.42)]), closed=True, color="ink", width=1.0, fill=tint("#B45309", 0.75), layer=FILL)
    c.path(turned(o, 2 * A, [(2.55, 0.22), (4.8, 0.22)]), color="ink", width=1.4)
    c.arrow((1.6, o[1]), (4.9, o[1]), color=RAY, width=1.8)
    c.segment((1.6, o[1]), o, color=RAY, width=1.8)
    c.arrow(o, along(o, 2 * A, 4.6), color=RAY, width=1.8)
    c.segment(o, (o[0] + 4.7, o[1]), color=RAY, width=0.9, dash="dashed")
    c.segment(along(o, A, 1.15), along(o, A, 3.4), color="ink", width=0.7, dash="dashed")
    c.angle(o, (9, o[1]), along(o, A, 2), r=62)
    c.label(along(o, A / 2, 2.62), r"\theta", pos="center")
    c.angle(o, (9, o[1]), along(o, 2 * A, 2), r=94)
    c.label(along(o, 0.72 * 2 * A, 3.75), r"2\theta", pos="center")
    c.text((0.9, o[1] - 1.0), STRUT + "tube")
    c.text((3.4, o[1] - 1.4), STRUT + "slits")
    c.text((9.1, 0.75), STRUT + "crystal on a round table", pos="right", gap=0)
    c.segment((9.0, 0.8), along(o, A - 25, 0.75), color="muted", width=0.7)
    c.text((11.0, 5.9), STRUT + "chamber")
