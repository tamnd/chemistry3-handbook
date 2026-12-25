"""I2, Chapter 2, fig:lig-strips-result. What the three strips do on a stiff cross and on a metal that gives way. Computed."""

import math

from _i2_02 import arc_arrow, bite, metal, page, panel

from chb.figlib import FULL, figure

STRIPS = (("short", 4.4, "#C2410C", 1.3, 67), ("middle", 5.25, "#2563EB", 0.4, 82), ("long", 6.0, "#15803D", -0.3, 97))


@figure("i2-02-bite-result", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Left the marks on two arms of the stiff cross, 5.66 cm apart, and three lines from the upper mark: the short strip ends 1.3 cm before the next mark, "
            "the middle one 0.4 cm before it, the long one 0.3 cm behind it. Right three pairs of legs of 4.0 cm with the strips between their ends: the "
            "angles are 67, 82 and 97 degrees.")
def bite_result(c):
    page(c, FULL, 2.75)
    panel(c, 0.1, 0.15, 5.9, 6.8, "the metal is stiff")
    panel(c, 6.05, 0.15, 13.35, 6.8, "the metal gives way")
    s, o = 0.74, (1.0, 1.1)
    a, b = (o[0], o[1] + 4 * s), (o[0] + 4 * s, o[1])
    c.segment(o, (a[0], a[1] + 1.05), width=1.1)
    c.segment(o, (b[0] + 1.05, b[1]), width=1.1)
    gap = math.dist(a, b) / s
    u, v = ((b[0] - a[0]) / gap / s, (b[1] - a[1]) / gap / s), (math.sqrt(0.5), math.sqrt(0.5))
    for k, (name, apart, hue, miss, _) in enumerate(STRIPS):
        assert round(gap - apart, 1) == miss
        w = 0.3 + 0.42 * k
        p = (a[0] + w * v[0], a[1] + w * v[1])
        q = (p[0] + apart * s * u[0], p[1] + apart * s * u[1])
        e = (p[0] + gap * s * u[0], p[1] + gap * s * u[1])
        c.segment(e, q, color="muted", width=1.0, dash="dashed")
        c.segment(p, q, color=hue, width=2.0)
        for z in (p, q):
            c.point(z, color=hue, r=1.9)
        c.text((5.75, 5.75 - 0.5 * k), rf"\strut {name}: {abs(miss)} cm " + ("short" if miss > 0 else "too long"), pos="left", gap=0, color=hue,
               size="footnotesize")
    c.segment(a, b, color="light", width=1.0)
    for p in (a, b):
        c.circle(p, 0.1, fill="ink", color=None)
    metal(c, o, "M", 0.28)
    for k, (name, apart, hue, _, angle) in enumerate(STRIPS):
        true = bite(4.0, apart)
        assert round(true) == angle, true
        o = (7.28 + 2.43 * k, 2.35)
        r = 4 * 0.345
        p, q = ((o[0] + t * r * math.sin(math.radians(true / 2)), o[1] + r * math.cos(math.radians(true / 2))) for t in (-1, 1))
        for z in (p, q):
            c.segment(o, z, width=1.1)
        c.segment(p, q, color=hue, width=2.2)
        for z in (p, q):
            c.point(z, color=hue, r=2.0)
        arc_arrow(c, o, 0.5, 90 - true / 2, 90 + true / 2)
        metal(c, o, "", 0.16)
        c.text((o[0], o[1] - 0.6), rf"\strut {angle}$^\circ$", gap=0, size="normalsize")
        c.text((o[0], o[1] + 2.15), rf"\strut {name}", gap=0, color=hue)
    c.text((9.7, 0.6), r"\strut every leg stands for 4.0 cm", gap=0, color="mutedtext", size="footnotesize")
