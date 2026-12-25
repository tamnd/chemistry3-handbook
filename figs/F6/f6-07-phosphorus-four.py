"""F6, Chapter 7, fig:krl-phosphorus. Four atoms of phosphorus at the corners of a tetrahedron. The still picture of the moving figure
krl-phosphorus-turns."""

from _f6_07 import GREY, INK, INKS, SOURCE, TODAY, figure, math, page, say, tint


EDGE = 221.0                                         # pm, between two neighbours
CORNERS = [(x * EDGE / math.sqrt(8), y * EDGE / math.sqrt(8), z * EDGE / math.sqrt(8)) for x, y, z in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))]
for i in range(4):
    for j in range(i):
        assert abs(math.dist(CORNERS[i], CORNERS[j]) - EDGE) < 1e-9
assert 4 * 31 == 124


def turned(p, turn, tilt):
    a, b = math.radians(turn), math.radians(tilt)
    x, z = p[0] * math.cos(a) + p[2] * math.sin(a), -p[0] * math.sin(a) + p[2] * math.cos(a)
    return x, p[1] * math.cos(b) - z * math.sin(b), p[1] * math.sin(b) + z * math.cos(b)


@figure("f6-07-phosphorus-four", size=(4.77, 2.5), aspect="auto", kind="molecule-3d",
        alt="Four equal balls marked P. Each one is joined to the three others by a stick, so that they are the corners of a body with "
            "four faces. One edge is marked 221 pm. Beside it: one molecule in the vapour 124, one atom 31, so four atoms.")
def phosphorus_four(c):
    page(c, 4.77, 2.5)
    s, x0, y0 = 0.0145, 3.3, 3.15
    P = [turned(p, 103, 10) for p in CORNERS]
    at = [(x0 + s * x, y0 + s * y) for x, y, _ in P]
    lines = [((P[i][2] + P[j][2]) / 2, "s", i, j) for i in range(4) for j in range(i)] + [(P[i][2], "b", i, i) for i in range(4)]
    for z, what, i, j in sorted(lines):
        near = (z + 140) / 280
        if what == "s":
            a, b = (tuple(at[p][q] + 0.18 * (at[o][q] - at[p][q]) for q in (0, 1)) for p, o in ((i, j), (j, i)))
            c.segment(a, b, color="#6B7280", width=7.0 + 2 * near)
            c.segment(a, b, color="#D5D9E0", width=5.0 + 2 * near)
        else:
            q = 0.6 + 0.12 * near
            c.circle(at[i], q, n=48, color=INKS["P"], fill=tint(INKS["P"], 0.55 - 0.2 * near), width=1.2)
            c.circle((at[i][0] - 0.2 * q, at[i][1] + 0.3 * q), 0.3 * q, n=30, color=tint(INKS["P"], 0.8), fill=tint(INKS["P"], 0.8), width=0.2)
            say(c, at[i][0], at[i][1], "P", size="normalsize")
    say(c, 6.9, 4.9, "the vapour, 1858", pos="right", color=SOURCE)
    say(c, 6.9, 4.3, "one molecule 124, one atom 31", pos="right", color=INK)
    say(c, 6.9, 3.75, rf"\textbf{{124 = 4 $\times$ 31}}", pos="right", color=INK, size="normalsize")
    say(c, 6.9, 2.45, "the shape, today", pos="right", color=TODAY)
    say(c, 6.9, 1.85, ["each atom has three neighbours,", "221 pm from middle to middle"], pos="right", color=INK)
    assert GREY
