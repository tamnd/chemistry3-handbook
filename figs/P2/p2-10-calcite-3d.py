"""P2, Chapter 10, fig:sto-calcite. Calcite from the side and two of its carbonate layers from above, from entry 7020139 of
the Crystallography Open Database (a = 498.69 pm, c = 1703.35 pm, space group R -3 c)."""

import math

from _p2_10 import MARK

from chb.figlib import FULL, figure
from chb.figlib import elements as el

COLOURS = "real"
A, C, X = 498.69, 1703.35, 0.26569
CENTRES = ((0, 0, 0), (2 / 3, 1 / 3, 1 / 3), (1 / 3, 2 / 3, 2 / 3))
CELL = [("Ca", (0, 0, z)) for z in (0, 0.5)] + [("C", (0, 0, z)) for z in (0.25, 0.75)]
CELL += [("O", (s * u, s * v, z)) for s, z in ((1, 0.25), (-1, 0.75)) for u, v in ((X, 0), (0, X), (-X, -X))]


def place(u, v, w):
    """A point in pm, with the long axis of the cell upright."""
    return A * (u - v / 2), A * v * math.sqrt(3) / 2, C * w


ATOMS = []
for name, (u, v, w) in CELL:
    for du, dv, dw in CENTRES:
        for i in range(-4, 5):
            for j in range(-4, 5):
                for k in range(-1, 2):
                    ATOMS.append((name, place(u + du + i, v + dv + j, w + dw + k)))
HEIGHTS = sorted({round(p[2], 3) for n, p in ATOMS if n != "O" and 0 <= p[2] <= C})
GAPS = {round(b - a) for a, b in zip(HEIGHTS, HEIGHTS[1:], strict=False)}
assert GAPS == {142} and len(CELL) * 3 == 30
NEAR = sorted(math.dist((0, 0, 0), p) for n, p in ATOMS if n == "O")[:7]
assert 230 < NEAR[0] < NEAR[5] < 240 < 300 < NEAR[6]          # six oxygen atoms round each calcium
RADII = {"Ca": 0.62, "C": 0.24, "O": 0.42}
TILT, SCALE = math.radians(4), 1 / 72


@figure("p2-10-calcite-3d", size=(FULL, 3.2), kind="crystal",
        alt="Left a piece of calcite from the side. Flat layers of calcium ions and flat layers of carbonate ions follow each "
            "other, 142 pm apart. Right two carbonate ions from above: a carbon atom with three oxygen atoms at the corners "
            "of a triangle, and the triangle of the next layer points the other way.")
def calcite(c):
    def inside(p):
        return abs(p[0]) < 520 and abs(p[1]) < 150 and -20 < p[2] < 870

    def seen(p):
        x, y, z = p
        return x * SCALE, (z * math.cos(TILT) + y * math.sin(TILT)) * SCALE

    parts = [(p[1], "Ca", seen(p)) for n, p in ATOMS if n == "Ca" and inside(p)]
    for q in (p for n, p in ATOMS if n == "C" and inside(p)):
        near = [p for n, p in ATOMS if n == "O" and math.dist(p, q) < 160]
        assert len(near) == 3
        parts.append((q[1], "C", seen(q)))
        for p in near:
            parts.append((p[1], "O", seen(p)))
            parts.append((max(p[1], q[1]) + 0.1, "bond", (seen(q), seen(p))))
    for _, name, what in sorted(parts, key=lambda t: -t[0]):
        if name == "bond":
            c.segment(*what, color="ink", width=1.6)
        else:
            c.circle(what, RADII[name], color="ink", width=0.5, fill=el.colour(name))
    x = 9.8
    for k in range(2, 7):
        c.segment((x - 0.4, 142 * k * SCALE), (x + 0.2, 142 * k * SCALE), color="muted", width=0.7)
        c.text((x + 0.5, 142 * k * SCALE), "carbonate" if k % 2 else "calcium", pos="right", gap=0)
    for k in (0, 1):
        c.segment((x - 0.4, 142 * k * SCALE), (x + 0.2, 142 * k * SCALE), color="muted", width=0.7)
        c.arrow((x - 0.1, 71 * SCALE), (x - 0.1, 142 * k * SCALE), color=MARK, width=0.9)
    c.text((x + 0.5, 71 * SCALE), "142 pm", pos="right", gap=0, color=MARK)
    for y, s, words in ((9.4, 1, "one layer"), (3.0, -1, "the next layer")):
        ring = [place(s * u, s * v, 0) for u, v in ((X, 0), (0, X), (-X, -X))]
        ends = [(17.4 + p[0] / 75, y + p[1] / 75) for p in ring]
        for p in ends:
            c.segment((17.4, y), p, color="ink", width=2.2)
        for p in ends:
            c.circle(p, 0.62, color="ink", width=0.6, fill=el.colour("O"))
        c.circle((17.4, y), 0.36, color="ink", width=0.6, fill=el.colour("C"))
        c.text((17.4, y - 2.75), words)
