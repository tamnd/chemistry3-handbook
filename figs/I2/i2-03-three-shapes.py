"""I2, Chapter 3, fig:cis-three-shapes. Three shapes with six places, from the side and from above, with numbered places."""

import math

from _i2_03 import centre, hexagon, octahedron, page, panel, plain, prism, tint

from chb.figlib import FULL, figure

HUE = "#1D4ED8"


def dot(c, p, words, r=0.3):
    c.circle(p, r, fill=tint(HUE, 0.8), color=HUE, width=1.0)
    c.text(p, words, gap=0, size="footnotesize")


def ring(c, at):
    for p, q in zip(at, at[1:] + at[:1], strict=True):
        c.segment(p, q, color="light", width=1.0)


@figure("i2-03-three-shapes", size=(FULL, 3.4), aspect="auto", kind="three-views",
        alt="Three columns: a flat hexagon, a prism and an octahedron. Above, each shape is seen from the side with a metal in the middle and places numbered "
            "1 to 6. Below, each is seen from above. In the prism 1 lies over 4, 2 over 5 and 3 over 6. In the octahedron 1 lies over the metal and 2 under it.")
def three_shapes(c):
    page(c, FULL, 3.4)
    names = [str(k + 1) for k in range(6)]
    for k, title in enumerate(("flat hexagon", "prism", "octahedron")):
        x = 2.3 + 4.43 * k
        panel(c, x - 2.12, 0.1, x + 2.12, 8.5, title, bold=True)
        c.text((x - 2.0, 4.55), r"\strut from above", pos="right", gap=0, color="mutedtext", size="footnotesize")
        c.segment((x - 2.0, 4.85), (x + 2.0, 4.85), color="light", width=0.8)
    x, y = 2.3, 6.45
    side = [(x + 1.5 * math.sin(k * math.pi / 3), y + 0.62 * math.cos(k * math.pi / 3)) for k in range(6)]
    ring(c, side)
    for k in (0, 1, 5, 2, 4, 3):
        plain(c, (x, y), side[k], 0.25, 0.3)
    centre(c, (x, y), "M", 0.26)
    for k in range(6):
        dot(c, side[k], names[k], 0.27)
    at = hexagon(c, x, 2.3, "M", ["A"] * 6, s=1.4, r=0.3, words=False)
    for k in range(6):
        dot(c, at[k], names[k])
    at = prism(c, 6.8, 6.45, "M", ["A"] * 6, s=1.0, r=0.3, words=False)
    for k in (2, 5, 0, 3, 1, 4):
        dot(c, at[k], names[k], 0.28)
    at = octahedron(c, 11.16, 6.45, "M", ["A"] * 6, s=1.2, r=0.3, words=False, frame=True)
    for k in range(6):
        dot(c, at[k], names[k], 0.28)
    o = (6.73, 2.1)
    tri = [(o[0] - 1.35, o[1] - 0.55), (o[0] + 1.0, o[1] - 1.05), (o[0] + 0.35, o[1] + 1.6)]
    ring(c, tri)
    for p, words in zip(tri, ("1, 4", "2, 5", "3, 6"), strict=True):
        plain(c, o, p, 0.25, 0.36)
        dot(c, p, words, 0.4)
    centre(c, o, "M", 0.28)
    o = (11.16, 2.3)
    four = [(o[0] - 1.05, o[1] - 1.05), (o[0] + 1.05, o[1] - 1.05), (o[0] + 1.05, o[1] + 1.05), (o[0] - 1.05, o[1] + 1.05)]
    ring(c, four)
    for p, words in zip(four, ("3", "4", "5", "6"), strict=True):
        plain(c, o, p, 0.3, 0.3)
        dot(c, p, words)
    dot(c, o, "1, 2", 0.42)
