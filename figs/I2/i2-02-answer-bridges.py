"""I2, Chapter 2, fig:lig-answer-bridges. The account of the places, and two octahedra that share a corner, an edge and a face."""

import math

from _i2_02 import HUE, page, panel, space

from chb.figlib import FULL, figure
from chb.figlib import table as tb

D = 191
METAL_HUE, GREY = "#475569", "#94A3B8"
E = [(D, 0, 0), (-D, 0, 0), (0, D, 0), (0, -D, 0), (0, 0, D), (0, 0, -D)]


def turn_to_x(points, way):
    """Turns points so that the direction way becomes the direction to the right."""
    n = math.hypot(*way)
    u = [x / n for x in way]
    h = [0, 0, 1] if abs(u[2]) < 0.9 else [0, 1, 0]
    g = sum(a * b for a, b in zip(h, u, strict=True))
    w = [a - g * b for a, b in zip(h, u, strict=True)]
    n = math.hypot(*w)
    w = [x / n for x in w]
    v = [w[1] * u[2] - w[2] * u[1], w[2] * u[0] - w[0] * u[2], w[0] * u[1] - w[1] * u[0]]
    return [tuple(sum(a * b for a, b in zip(p, e, strict=True)) for e in (u, w, v)) for p in points]


def pair_of(shared):
    """Two octahedra round (0, 0, 0) and round its partner, with the corners in shared in common. The partner is the mirror image through the
    middle of what they share. Gives the atoms, the sticks and the distance of the two metals."""
    mid = [sum(p[k] for p in shared) / len(shared) for k in range(3)]
    other = [2 * m for m in mid]
    n2 = sum(m * m for m in mid)

    def mirror(p):
        g = 2 * (sum(a * b for a, b in zip(p, mid, strict=True)) - n2) / n2
        return tuple(a - g * b for a, b in zip(p, mid, strict=True))
    pts = [(0, 0, 0), tuple(other), *shared, *(p for p in E if p not in shared), *(mirror(p) for p in E if p not in shared)]
    pts = turn_to_x([[a - b for a, b in zip(p, mid, strict=True)] for p in pts], mid)
    n = len(shared)
    atoms = [(p, "", METAL_HUE if k < 2 else HUE["O"] if k < 2 + n else GREY, 0.22 if k < 2 else 0.17 if k < 2 + n else 0.12) for k, p in enumerate(pts)]
    sticks = [(i, j, HUE["O"] if j < 2 + n else GREY) for i in (0, 1) for j in range(2, len(pts)) if abs(math.dist(pts[i], pts[j]) - D) < 1]
    return atoms, sticks, math.hypot(*other)


@figure("i2-02-answer-bridges", size=(FULL, 3.1), aspect="auto", kind="structure",
        alt="Above an account: two cobalt ions have twelve places. Six ammonia fill six, and three hydroxide ions fill two each, which is six more. Below three "
            "pairs of octahedra. They share one corner, and the metals are 382 pm apart. They share an edge: 270 pm. They share a face: 221 pm.")
def answer_bridges(c):
    page(c, FULL, 3.1)
    t = tb.Table(c, [["places at two cobalt ions", r"$2 \times 6$", "12"], ["six ammonia, one place each", r"$6 \times 1$", "6"],
                     ["three hydroxide, two places each", r"$3 \times 2$", "6"]], height=0.62, widths=[6.0, 2.0, 1.2], at=(2.1, 7.7),
                 align=["left", "right", "right"])
    t.tint(row=2, color=HUE["O"], k=0.88)
    for k, (word, shared, pm, turn, tilt) in enumerate((("one corner", E[:1], 382, 0, 0), ("one edge", [E[0], E[2]], 270, -14, 16),
                                                        ("one face", [E[0], E[2], E[4]], 221, -20, 14))):
        x0 = 0.1 + 4.45 * k
        panel(c, x0, 0.15, x0 + 4.35, 5.45, word)
        atoms, sticks, apart = pair_of(shared)
        assert round(apart) == pm and len(sticks) == 12, (apart, len(sticks))
        if k == 0:
            turn, tilt = -18, 16
        space(c, (x0 + 2.17, 3.1), atoms, sticks, turn, tilt, 0.0053)
        c.text((x0 + 2.17, 0.7), rf"\strut metal to metal {pm} pm", gap=0, size="footnotesize")
