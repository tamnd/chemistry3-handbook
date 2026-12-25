"""B2, Chapter 12: the collector. The still picture of the moving figure of the same name."""

import math

from _b2_12 import CLUSTER, EDGES, GREY, lines, page, tint, words

from chb.figlib import FULL, figure

H = 3.2
SIZE = {"Mn": 0.42, "Ca": 0.5, "O": 0.3}
INK = {"Mn": "#7C3AED", "Ca": "#15803D", "O": "#C30503"}
MID, SCALE, EYE = (5.0, 4.2), 1.35, 14


@figure("b2-12-cluster-with-four-manganese", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Ten balls joined by sticks. Three violet balls for manganese, a large green one for calcium and four red ones for oxygen stand at the corners of a crooked cube. "
            "A fourth manganese ball hangs outside at the lower left, held by two oxygen balls.")
def cluster(c):
    page(c, FULL, H)
    todo = []

    def place(p):
        f = EYE / (EYE - p[2])
        return MID[0] + SCALE * f * p[0], MID[1] + SCALE * f * p[1], f

    for i, j in EDGES:
        p, q = CLUSTER[i], CLUSTER[j]
        a, b = place(p[1:]), place(q[1:])
        long = math.dist(p[1:], q[1:]) > 2.6
        z = (p[3] + q[3]) / 2
        todo.append((min(p[3], q[3]) - 0.01, lambda a=a, b=b, z=z, long=long: c.segment(a[:2], b[:2], color="#6B7280" if z > 0 else "#A5ACB6", width=3.6 if z > 0 else 2.4,
                                                                        dash="dashed" if long else "solid")))
    for name, *p in CLUSTER:
        kind = name.rstrip("12345")
        x, y, f = place(p)
        r = SIZE[kind] * f * 1.0

        def ball(x=x, y=y, r=r, kind=kind, name=name):
            c.circle((x, y), r, fill=tint(INK[kind], 0.0 if kind == "O" else 0.25), color="#374151", width=0.8)
            c.text((x, y), name if kind == "Mn" else kind, color="white", gap=0)

        todo.append((p[2], ball))
    for _, draw in sorted(todo, key=lambda t: t[0]):
        draw()
    lines(c, 11.4, 6.3, ["neighbours", "Mn and Mn", "2.9 Å apart"])
    lines(c, 11.4, 4.2, ["the cube:", "Mn1, Mn2, Mn3,", "Ca and four O"], "mutedtext")
    lines(c, 11.4, 2.3, ["outside: Mn4"], "mutedtext")
    words(c, 11.4, 1.1, "dashed: 2.65 Å", GREY)
