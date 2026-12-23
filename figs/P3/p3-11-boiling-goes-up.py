"""P3, Chapter 11, fig:osm-boil. One lower line of water and two crossings that move away from each other. A drawing, not to scale."""

from _p3_11 import BRINE, ICE, STEAM, WATER, arrowhead, dot, draw, page, physics, rect, tint, words

from chb.figlib import FULL, figure


def cross(p, q):
    """Where two lines y = a + b x cut each other."""
    x = (q[0] - p[0]) / (p[1] - q[1])
    return x, p[0] + p[1] * x


@figure("p3-11-boiling-goes-up", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="Chemical potential against temperature. A flat line for ice, a steeper one for water and a steep one for steam. A dashed line for salt water lies lower than that of water. It cuts the line of ice farther to the left and the line of steam a little farther to the right. "
            "So the range of the liquid grows on both sides.")
def boil(c):
    page(c, FULL, 3.2)
    f = physics.Frame(c, (0, 10), (0, 6), box=(0.9, 1.3, 12.9, 7.3))
    ice, liquid, brine, steam = (5.6, -0.12), (6.32, -0.36), (5.72, -0.36), (22.52, -2.52)
    a, b, a2, b2 = cross(ice, liquid), cross(liquid, steam), cross(ice, brine), cross(brine, steam)
    assert abs(a[0] - 3.0) < 0.01 and abs(a2[0] - 0.5) < 0.01 and abs(b[0] - 7.5) < 0.01 and 7.7 < b2[0] < 7.8
    rect(c, *f(a2[0], 0), *f(b2[0], 6), tint(BRINE, 0.88), None)
    c.path([tuple(f(0, 0)), tuple(f(10, 0))], color="ink", width=1.0, arrow="->")
    c.path([tuple(f(0, 0)), tuple(f(0, 6.15))], color="ink", width=1.0, arrow="->")
    for x in (a[0], b[0]):
        draw(c, f, [(x, 0), (x, 6)], WATER, 0.9, "dotted")
    for x in (a2[0], b2[0]):
        draw(c, f, [(x, 0), (x, 6)], BRINE, 0.9, "dotted")
    draw(c, f, [(0, 5.6), (6.2, 5.6 - 0.12 * 6.2)], ICE, 2.2)
    draw(c, f, [(0.9, 6.32 - 0.36 * 0.9), (9.2, 6.32 - 0.36 * 9.2)], WATER, 2.0)
    draw(c, f, [(0, 5.72), (9.2, 5.72 - 0.36 * 9.2)], BRINE, 2.0, "dashed")
    draw(c, f, [(6.6, 22.52 - 2.52 * 6.6), (8.7, 22.52 - 2.52 * 8.7)], STEAM, 2.2)
    for p, col in ((a, WATER), (b, WATER), (a2, BRINE), (b2, BRINE)):
        dot(c, f(*p), col, 0.09)
    words(c, *f(5.5, 5.25), "ice", ICE)
    words(c, *f(6.3, 4.5), "water", WATER)
    words(c, *f(4.4, 3.72), "salt water", BRINE)
    words(c, *f(8.55, 1.6), "steam", STEAM, pos="right")
    arrowhead(c, tuple(f(a[0] - 0.1, 0.75)), tuple(f(a2[0] + 0.1, 0.75)), BRINE, 1.6)
    arrowhead(c, tuple(f(b[0] - 0.75, 0.75)), tuple(f(b2[0] - 0.02, 0.75)), BRINE, 1.6)
    words(c, *f(1.75, 0.4), "freezes colder", BRINE, size="footnotesize")
    words(c, *f(b[0] - 0.15, 0.32), "boils hotter", BRINE, pos="left", size="footnotesize")
    words(c, 6.9, 0.85, "temperature", "mutedtext")
    words(c, *f(a[0], -0.33), "0 °C", WATER, size="footnotesize")
    words(c, *f(b[0], -0.33), "100 °C", WATER, size="footnotesize")
    words(c, 0.45, 7.75, r"$\mu$", "mutedtext")
