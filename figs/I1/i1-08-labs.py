"""I1, Chapter 8, the pages of the reader: paper tetrahedra, and the lead in the blood beside the years of the rules."""

import importlib.util
import math
import os

from _i1_08 import MARK, STICK, page, rect, tri

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"   # dark mode of the site keeps them

PAPER = "#FBF7EA"

_spec = importlib.util.spec_from_file_location("i1_08_lead", os.path.join(os.path.dirname(os.path.abspath(__file__)), "i1-08-lead.py"))


def _blood():
    module = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(module)
    return module.blood


@figure("i1-08-lab-paper-tetrahedra", size=(FULL, 3.0), kind="drawing",
        alt="Left, a large triangle with sides of 12 cm and three broken fold lines from middle to middle; an arrow leads to the tetrahedron that it "
            "becomes, 6 cm on each edge. Middle, a sheet of paper with two strips, 5.2 cm high; each strip has five triangles in a zigzag with marks at 0, "
            "6, 12 and 18 cm below and 3, 9 and 15 above; eight triangles have a dot. Right, two triangles that share a corner, and three in a ring.")
def paper(c):
    page(c, FULL, 3.0)
    r3 = math.sqrt(3)
    # the large triangle
    s, x0, y0 = 3.6, 0.25, 4.05
    a, b, top = (x0, y0), (x0 + s, y0), (x0 + s / 2, y0 + s * r3 / 2)
    c.polygon([a, b, top], fill=PAPER, width=1.2)
    m = [((p[0] + q[0]) / 2, (p[1] + q[1]) / 2) for p, q in ((a, b), (b, top), (top, a))]
    for p, q in ((0, 1), (1, 2), (2, 0)):
        c.segment(m[p], m[q], dash="dashed", color=MARK, width=1.2)
    c.label((x0 + s / 2, y0), r"12\ \mathrm{cm}", pos="below", gap=5, size="footnotesize")
    c.text((x0 + 2.6, y0 + 2.55), "fold", pos="right", gap=0, size="footnotesize", color=MARK)
    c.arrow((x0 + s / 2, 3.3), (x0 + s / 2, 2.55), color=STICK, width=2.0)
    # the tetrahedron, seen a little from above
    p, q, r, t = (1.05, 0.85), (2.75, 0.75), (2.35, 1.35), (2.05, 2.3)
    c.polygon([p, q, t], fill=PAPER, width=1.2)
    c.polygon([q, t, r], fill="#E9DFC0", width=1.2)
    c.segment(p, r, dash="dashed", color="muted", width=0.7)
    c.label(((p[0] + q[0]) / 2, 0.75), r"6\ \mathrm{cm}", pos="below", gap=5, size="footnotesize")
    # the sheet with two strips: 21 x 29.7 cm at k
    k = 0.215
    x0, y0 = 4.6, 0.75
    rect(c, x0, y0, x0 + 21 * k, y0 + 29.7 * k, fill="white", width=1.0)
    h = 6 * r3 / 2
    assert abs(h - 5.2) < 0.01
    count = 0
    for low in (17.5, 6.0):
        u = lambda x, y, low=low: (x0 + (1.5 + x) * k, y0 + (low + y) * k)   # noqa: E731
        for y in (0, h):
            c.segment(u(-0.8, y), u(18.8, y), color="muted", width=0.7)
        for i in range(5):
            pts = [(3 * i, 0), (3 * i + 6, 0), (3 * i + 3, h)] if i % 2 == 0 else [(3 * i, h), (3 * i + 6, h), (3 * i + 3, 0)]
            used = count < 8
            count += 1
            c.polygon([u(*v) for v in pts], fill=PAPER if used else None, width=1.0 if used else 0.6)
            if used:
                c.circle(u(sum(v[0] for v in pts) / 3, sum(v[1] for v in pts) / 3), 0.07, fill=STICK, width=0.3)
        for x in (0, 6, 12, 18):
            c.label(u(x, 0), str(x), pos="below", gap=3, size="footnotesize")
        for x in (3, 9, 15):
            c.label(u(x, h), str(x), pos="above", gap=3, size="footnotesize")
    c.arrow((x0 + 21 * k + 0.25, y0 + 17.5 * k), (x0 + 21 * k + 0.25, y0 + (17.5 + h) * k), both=True, width=0.8)
    c.label((x0 + 21 * k + 0.3, y0 + (17.5 + h / 2) * k), r"5.2\ \mathrm{cm}", pos="right", gap=3, size="footnotesize")
    # a pair and a ring of three
    s = 1.45
    d = s / r3
    for sign in (-1, 1):
        tri(c, (11.95 + sign * d, 2.35 + 0.0), 0 if sign < 0 else 180, s, fill=PAPER)
    c.text((11.95, 1.25), "a pair", pos="center", gap=0, size="footnotesize")
    from _i1_08 import ring
    for at, angle in ring(3, (11.95, 5.7), s, 90):
        tri(c, at, angle, s, fill=PAPER)
    c.text((11.95, 3.85), "a ring of three", pos="center", gap=0, size="footnotesize")


@figure("i1-08-data-blood-lead", size=(FULL, 3.1), kind="graph",
        alt="The lead in the blood of children over the years 1970 to 2020, median and 95th percentile of thirteen surveys, with broken lines in the "
            "gaps. Six thin upright lines stand at 1973, 1975, 1978, 1986, 1995 and 1996.")
def data_blood(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (1970, 2021), (0, 30), box=(1.15, 0.85, 13.1, 6.6))
    f.axes("", "", "", "", xticks=(1970, 1980, 1990, 2000, 2010, 2020), yticks=(0, 5, 10, 15, 20, 25, 30), over=0.15)
    for year, side in ((1973, "above left"), (1975, "above"), (1978, "above right"), (1986, "above"), (1995, "above left"), (1996, "above right")):
        c.segment(f(year, 0), f(year, 31.2), color=MARK, width=0.9)
        c.label(f(year, 31), str(year), pos=side, gap=2, size="scriptsize", color=MARK)
    c.label((0.95, 7.55), r"\text{lead}\ (\mathrm{\mu g/dL})", pos="right", gap=0, size="footnotesize")
    c.text((13.1, 0.12), "year", pos="left", gap=0, size="footnotesize")
    _blood()(c, f)
    c.text(f(1997, 11.5), "high", pos="right", gap=0, size="footnotesize", color="#B45309")
    c.text(f(1984.5, 6.4), "middle", pos="left", gap=0, size="footnotesize")
