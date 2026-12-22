"""F1, Chapter 8, fig:vec-prob-nets. Three patterns of six squares. A program folds them and counts the faces."""

import numpy as np

from chb.figlib import FULL, figure

NETS = ([(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)],
        [(0, 0), (1, 0), (2, 0), (3, 0), (0, 1), (2, 1)],
        [(0, 0), (1, 0), (2, 0), (3, 0), (0, 1), (2, -1)])


def faces(net):
    """The outward directions of the six squares after folding, as a set. A cube has six."""
    e = np.eye(3, dtype=int)
    done = {net[0]: (e[0], e[1], e[2])}                     # right, up and outward of a square
    todo = [net[0]]
    while todo:
        x, y = todo.pop()
        r, u, n = done[x, y]
        for (dx, dy), way in (((1, 0), (-n, u, r)), ((-1, 0), (n, u, -r)), ((0, 1), (r, -n, u)), ((0, -1), (r, n, -u))):
            q = (x + dx, y + dy)
            if q in net and q not in done:
                done[q] = way
                todo.append(q)
    return {tuple(int(v) for v in d[2]) for d in done.values()}


assert [len(faces(n)) for n in NETS] == [6, 5, 6]


@figure("f1-08-prob-nets", size=(FULL, 1.75), panels=3, kind="drawing",
        alt="Three patterns of six equal squares. The first is a staircase of three pairs. The second is a row of four with a square above the first "
            "and one above the third. The third is a row of four with a square above the first and one below the third.")
def prob_nets(*panels):
    k = 0.72
    for c, net in zip(panels, NETS, strict=True):
        c.fixed = 1.0
        mx, my = (max(p[0] for p in net) + min(p[0] for p in net) + 1) / 2, (max(p[1] for p in net) + min(p[1] for p in net) + 1) / 2
        for x, y in net:
            c.polygon([(k * (x + a - mx), k * (y + b - my)) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))], fill="light", color="ink", width=1.2)
        c.view(-1.6, 1.6, -1.2, 1.2)
