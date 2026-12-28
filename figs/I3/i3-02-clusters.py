"""I3, Chapter 2, Section 4: metals that count each other, and two cages of the answers. fig:ctn-pair, fig:ctn-triangle, fig:ctn-cluster-table,
fig:ctn-octahedron, fig:ctn-answer-cluster."""

import math

from _i3 import (
    DISC,
    EDGE,
    OTHER,
    WRONG,
    bold,
    ce,
    cross,
    hook,
    page,
    say,
)
from _i3_complex import SIX, draw, laid, seen
from _i3_numbers import MANGANESE_PAIR, OSMIUM_TRIANGLE, table

from chb.figlib import FULL, figure, tint

COLOURS = "real"


def cage(c, o, points, edges, sign, turn, tilt, scale, r=0.34, numbers=False, faces=()):
    """A skeleton of metals: points in space with their edges. An edge is behind when both of its ends are behind the middle. numbers writes
    a number on each edge."""
    at = [seen(p, turn, tilt) for p in points]
    spot = [(o[0] + scale * x, o[1] + scale * y) for x, y, _ in at]
    for f in faces:
        c.polygon([spot[k] for k in f], fill=tint(OTHER, 0.82), color=None, width=0)
    for i, j in sorted(edges, key=lambda e: at[e[0]][2] + at[e[1]][2]):
        c.segment(spot[i], spot[j], color="white", width=5.0)
        back = at[i][2] + at[j][2] < -0.3
        c.segment(spot[i], spot[j], color="#94A3B8" if back else EDGE, width=2.0 if back else 2.8)
    for k in sorted(range(len(points)), key=lambda k: at[k][2]):
        c.circle(spot[k], r, fill=DISC, color=EDGE, width=1.0)
        c.label(spot[k], rf"\mathrm{{{sign}}}", pos="center", gap=0, size="footnotesize")
    if numbers:
        for n, (i, j) in enumerate(edges, 1):
            m = ((spot[i][0] + spot[j][0]) / 2, (spot[i][1] + spot[j][1]) / 2)
            c.circle(m, 0.17, fill="white", color=None, width=0)
            say(c, m[0], m[1], f"${n}$", size="footnotesize")
    return spot


@figure("i3-02-pair-of-manganese", size=(FULL, 2.7), aspect="auto", kind="molecule-3d",
        alt="A molecule from a crystal: two manganese atoms side by side, each with five carbon monoxide. The distance between them is 290 pm. The carbon "
            "monoxide of one half stand in the gaps of the other half.")
def two(c):
    page(c, FULL, 2.7)
    a, b = (MANGANESE_PAIR[0][k][1] for k in (0, 1))
    mid = tuple((p + q) / 2 for p, q in zip(a, b, strict=True))
    right = tuple(p - q for p, q in zip(a, b, strict=True))
    mol = laid(MANGANESE_PAIR, mid, right, (-0.994, 2.745, 0.717))
    at = draw(c, (4.9, 3.75), mol, 14, 12, 0.82)
    lo, hi = sorted((at[0], at[1]))
    y = 0.72
    for p in (lo, hi):
        c.segment((p[0], p[1] - 0.6), (p[0], y - 0.12), color="muted", width=0.8, dash="dashed")
    m = (lo[0] + hi[0]) / 2
    c.arrow((m, y), (lo[0], y), color=OTHER, width=1.3)
    c.arrow((m, y), (hi[0], y), color=OTHER, width=1.3)
    say(c, m, 0.33, bold("290 pm"), color=OTHER)
    x = 9.7
    say(c, x, 5.75, "each manganese:", pos="right")
    for k, (w, n) in enumerate((("its own", "7"), ("five CO", "10"), ("the other metal", "1"))):
        say(c, x, 5.15 - 0.52 * k, w, pos="right")
        say(c, 13.0, 5.15 - 0.52 * k, f"${n}$", pos="left")
    c.segment((x, 3.8), (13.1, 3.8), color="ink", width=0.9)
    say(c, x, 3.5, bold("total"), pos="right")
    say(c, 13.0, 3.5, bold("18"), pos="left")
    say(c, x, 2.4, "no atom stands between", pos="right", color="mutedtext")
    say(c, x, 1.95, "the two metals", pos="right", color="mutedtext")


@figure("i3-02-triangle-and-tetrahedron", size=(FULL, 2.55), aspect="auto", kind="molecule-3d",
        alt="Left a molecule from a crystal: three osmium atoms in a triangle, each with four carbon monoxide. Right four rhodium atoms at the corners of a "
            "tetrahedron with its six edges, without the carbon monoxide.")
def three(c):
    page(c, FULL, 2.55)
    os = [OSMIUM_TRIANGLE[0][k][1] for k in (0, 3, 5)]
    mid = tuple(sum(p[i] for p in os) / 3 for i in range(3))
    right = tuple(p - q for p, q in zip(os[1], os[0], strict=True))
    up = tuple(p - q for p, q in zip(os[2], mid, strict=True))
    draw(c, (3.7, 3.55), laid(OSMIUM_TRIANGLE, mid, right, up), 24, 22, 0.62)
    say(c, 3.7, 0.72, ce("Os3(CO)12"))
    say(c, 3.7, 0.27, r"$8 + 4\times 2 + 2 = 18$ for each metal")
    pts = ((0, 0, 1), *((0.9428 * math.cos(math.radians(a)), 0.9428 * math.sin(math.radians(a)), -1 / 3) for a in (10, 130, 250)))
    cage(c, (10.2, 3.3), pts, ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)), "Rh", 0, 14, 2.0)
    say(c, 10.2, 0.72, "the four metals of " + ce("Rh4(CO)12"))
    say(c, 10.2, 0.27, r"$9 + 3\times 2 + 3 = 18$ for each metal")


@figure("i3-02-sum-for-a-cluster", size=(FULL, 2.05), aspect="auto", kind="drawing",
        alt="A table of six molecules with electrons, bonds by the sum, and pairs of metals side by side. Mn2(CO)10, Fe2(CO)9 and Co2(CO)8: 34, 1, 1. Os3(CO)12: "
            "48, 3, 3. Rh4(CO)12: 60, 6, 6. Rh6(CO)16: 86, 11, 12, which does not fit.")
def six(c):
    page(c, FULL, 2.05)
    for x, a, b in ((4.3, "metals", "$n$"), (6.55, "electrons", "$e$"), (9.0, "bonds by the sum", "$(18n-e)/2$"), (11.9, "pairs side by side", "in the molecule")):
        say(c, x, 4.9, a, color="mutedtext")
        say(c, x, 4.42, b, color="mutedtext")
    say(c, 0.3, 4.42, "molecule", pos="right", color="mutedtext")
    c.segment((0.1, 4.12), (13.36, 4.12), color="ink", width=0.9)
    for k, r in enumerate(table("clusters.csv")):
        y = 3.8 - 0.63 * k
        n, e, b, s = (int(r[w]) for w in ("metals", "electrons_without_metal_bonds", "bonds_by_the_sum", "edges_of_the_shape"))
        assert 2 * b == 18 * n - e
        if b != s:
            c.rounded_rect(0.1, y - 0.31, 13.36, y + 0.31, 0.06, color=None, fill=tint(WRONG, 0.88))
        say(c, 0.3, y, ce(r["formula"]), pos="right")
        say(c, 4.3, y, f"${n}$")
        say(c, 6.55, y, f"${e}$")
        say(c, 9.0, y, bold(str(b)))
        say(c, 11.9, y, bold(str(s)))
        if b == s:
            hook(c, 12.95, y, 0.14)
        else:
            cross(c, 12.95, y, 0.13)


@figure("i3-02-octahedron-says-twelve", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Six rhodium atoms at the corners of an octahedron. Its edges carry the numbers 1 to 12. Beside it: electrons 54 + 32 = 86, bonds by the sum 11, "
            "edges 12.")
def twelve(c):
    page(c, FULL, 2.3)
    edges = [(i, j) for i in range(6) for j in range(i + 1, 6) if sum(a * b for a, b in zip(SIX[i], SIX[j], strict=True)) == 0]
    assert len(edges) == 12
    cage(c, (4.0, 2.95), SIX, edges, "Rh", 45, 35, 2.35, numbers=True)
    say(c, 8.0, 4.7, "metals", pos="right")
    say(c, 12.9, 4.7, r"$6\times 9 = 54$", pos="left")
    say(c, 8.0, 4.1, "sixteen CO", pos="right")
    say(c, 12.9, 4.1, r"$16\times 2 = 32$", pos="left")
    c.segment((8.0, 3.72), (12.95, 3.72), color="ink", width=0.9)
    say(c, 8.0, 3.35, "electrons", pos="right")
    say(c, 12.9, 3.35, "$86$", pos="left")
    say(c, 8.0, 2.4, "bonds by the sum", pos="right")
    say(c, 12.9, 2.4, bold("11"), pos="left")
    say(c, 8.0, 1.8, "edges of the octahedron", pos="right")
    say(c, 12.9, 1.8, bold("12"), pos="left")
    cross(c, 13.17, 2.1, 0.12)


@figure("i3-02-answer-cluster", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Two cages of five metal atoms. Left a pyramid on a square, with eight edges. Right two tetrahedra that share one face, with nine edges.")
def answer(c):
    page(c, FULL, 2.35)
    square = [(math.cos(math.radians(a)), math.sin(math.radians(a)), -0.3) for a in (0, 90, 180, 270)] + [(0, 0, 0.8)]
    e8 = [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (1, 4), (2, 4), (3, 4)]
    r = 1 / math.sqrt(3)
    double = [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a)), 0) for a in (0, 120, 240)] + [(0, 0, 0.8165), (0, 0, -0.8165)]
    e9 = [(0, 1), (1, 2), (0, 2), *((k, t) for t in (3, 4) for k in range(3))]
    assert len(e8) == 8 and len(e9) == 9
    assert all(abs(math.dist(double[i], double[j]) - 1) < 1e-3 for i, j in e9)
    cage(c, (3.4, 3.35), square, e8, "M", 45, 38, 1.95, numbers=True, r=0.3)
    cage(c, (10.0, 3.3), double, e9, "M", 9, 17, 2.45, numbers=True, r=0.3)
    say(c, 3.4, 0.75, "a pyramid on a square")
    say(c, 3.4, 0.28, bold("8 edges"))
    say(c, 10.0, 0.75, "two tetrahedra that share a face")
    say(c, 10.0, 0.28, bold("9 edges"))
