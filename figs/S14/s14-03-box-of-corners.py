"""S14, Chapter 3, fig:brg-box-of-corners. A net of the box of salt, to cut out and to fold."""

import math

from _s14_03 import MINUS, PLUS, STRUT, page, tint

from chb.figlib import FULL, figure

S, T = 2.1, 0.42                       # edge of the box and width of a tab, in cm of the page
CL, NA = 0.32, 0.176                   # radii of the ions in edges: they touch along the edge of the box, 0.5 apart
assert abs(CL + NA - 0.5) < 0.01


def sector(c, p, r, a0, a1, colour):
    pts = [(p[0] + r * math.cos(math.radians(a0 + (a1 - a0) * i / 30)), p[1] + r * math.sin(math.radians(a0 + (a1 - a0) * i / 30))) for i in range(31)]
    c.path([p, *pts], closed=True, color=colour, width=0.6, fill=tint(colour, 0.35))


def face(c, x, y):
    for i, j, a in ((0, 0, 0), (1, 0, 90), (1, 1, 180), (0, 1, 270)):
        sector(c, (x + S * i, y + S * j), CL * S, a, a + 90, MINUS)
    for u, v, a in ((0.5, 0, 0), (1, 0.5, 90), (0.5, 1, 180), (0, 0.5, 270)):
        sector(c, (x + S * u, y + S * v), NA * S, a, a + 180, PLUS)
    c.circle((x + S / 2, y + S / 2), CL * S, color=MINUS, width=0.6, fill=tint(MINUS, 0.35))


def tab(c, p, q, out):
    """A tab at the edge from p to q, on the side of the direction out."""
    d = (q[0] - p[0], q[1] - p[1])
    a = (p[0] + 0.14 * d[0] + T * out[0], p[1] + 0.14 * d[1] + T * out[1])
    b = (q[0] - 0.14 * d[0] + T * out[0], q[1] - 0.14 * d[1] + T * out[1])
    c.path([p, a, b, q], color="ink", width=1.1, fill="light")


@figure("s14-03-box-of-corners", size=(FULL, 3.0), kind="drawing",
        alt="A net of six equal squares in the form of a cross, with seven tabs. Each square has a quarter of a blue disc in each corner, a whole blue disc in the middle, and half a red disc in the middle of each side.")
def box_of_corners(c):
    page(c, FULL, 3.0)
    x0, y0 = 1.6, 2.72
    for i in range(4):
        face(c, x0 + S * i, y0)
    face(c, x0 + S, y0 + S)
    face(c, x0 + S, y0 - S)
    up, down = y0 + S, y0
    for i in (0, 2, 3):
        a, b = x0 + S * i, x0 + S * (i + 1)
        tab(c, (a, up), (b, up), (0, 1))
        tab(c, (a, down), (b, down), (0, -1))
    tab(c, (x0, down), (x0, up), (-1, 0))
    out = [(x0, up), (x0, down)], [(x0 + S, up), (x0 + S, up + S), (x0 + 2 * S, up + S), (x0 + 2 * S, up)], [(x0 + S, down), (x0 + S, down - S), (x0 + 2 * S, down - S), (x0 + 2 * S, down)], [(x0 + 4 * S, down), (x0 + 4 * S, up)]
    for line in out[1:]:
        c.path(line, color="ink", width=1.4)
    for i in range(1, 4):
        c.segment((x0 + S * i, down), (x0 + S * i, up), color="ink", width=0.7, dash="dashed")
    for i in (0, 1, 2, 3):
        for y in (up, down):
            c.segment((x0 + S * i, y), (x0 + S * (i + 1), y), color="ink", width=0.7, dash="dashed")
    c.segment((x0, down), (x0, up), color="ink", width=0.7, dash="dashed")
    c.segment((8.0, 6.9), (8.7, 6.9), color="ink", width=1.4)
    c.text((8.85, 6.9), STRUT + "cut", pos="right", gap=0)
    c.segment((8.0, 6.35), (8.7, 6.35), color="ink", width=0.7, dash="dashed")
    c.text((8.85, 6.35), STRUT + "fold", pos="right", gap=0)
    for y, colour, words in ((1.35, MINUS, r"\mathrm{Cl^{-}}"), (0.65, PLUS, r"\mathrm{Na^{+}}")):
        c.circle((8.3, y), 0.24, color=colour, width=0.6, fill=tint(colour, 0.35))
        c.label((8.85, y), words, pos="right", gap=0)
