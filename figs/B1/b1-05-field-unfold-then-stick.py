"""B1, Chapter 5, fig:fld-field-stick. Egg white: folded balls, open chains, a net."""

import math

import numpy as np
from _b1 import OILY, PROTEIN, STRUT, page, tint
from _b1_05 import SMALL, along, places, thread
from chb.figlib import FULL, figure

W, H = 4.1, 4.1


def frame(c, x, y, words):
    c.rounded_rect(x, y, x + W, y + H, 0.12, color="muted", width=0.8, fill="#F1F7FB")
    c.text((x + W / 2, y + H + 0.3), STRUT + words)


def drops(c, at, kinds=SMALL, r=0.085):
    for p, k in zip(at, kinds):
        if k in ("oily", "cys"):
            c.circle(p, r, n=24, fill=OILY, color="white", width=0.4)


def walk(rng, x, y, a, n, step, box):
    """A loose chain: a walk that turns slowly and stays in its box."""
    p = [np.array([x, y])]
    for _ in range(n):
        a += rng.normal(0, 0.75)
        for _ in range(30):
            q = p[-1] + step * np.array([math.cos(a), math.sin(a)])
            if box[0] < q[0] < box[2] and box[1] < q[1] < box[3]:
                break
            a += 0.5
        p.append(q)
    return np.array(p)


@figure("b1-05-field-unfold-then-stick", size=(FULL, 2.3), kind="drawing",
        alt="Three boxes in a row. First box, folded: nine threads wound to balls, apart from each other, with their ochre dots inside. Second box, open: the threads are loose "
            "and their ochre dots lie in the water. Third box, stuck: threads from all sides meet at knots where many ochre dots sit together, and they make one net.")
def draw(c):
    page(c, FULL, 2.3)
    x0 = (0.2, 4.68, 9.16)
    for x, words in zip(x0, ("folded", "open", "stuck")):
        frame(c, x, 0.85, words)
    rng = np.random.default_rng(12)
    for k in range(9):
        x, y = x0[0] + 0.75 + 1.3 * (k % 3) + rng.uniform(-0.14, 0.14), 1.6 + 1.3 * (k // 3) + rng.uniform(-0.14, 0.14)
        t = 360 * rng.random()
        thread(c, places(x, y, 0.17, t), width=1.4, halo=0.4, n=6)
        drops(c, places(x, y, 0.17, t))
    box = (x0[1] + 0.2, 1.05, x0[1] + W - 0.2, 0.85 + H - 0.2)
    for k in range(9):
        x, y = x0[1] + 0.75 + 1.3 * (k % 3), 1.6 + 1.3 * (k // 3)
        p = walk(rng, x - 0.3, y + rng.uniform(-0.2, 0.2), rng.uniform(-0.6, 0.6), 10, 0.22, box)
        thread(c, p, width=1.4, halo=0.6, n=6)
        drops(c, along(p, 19, 0.105))
    # knots on a net, and each thread goes through four of them
    knots = {(i, j): np.array([x0[2] + 0.55 + 1.0 * i + rng.uniform(-0.16, 0.16), 1.4 + 1.0 * j + rng.uniform(-0.16, 0.16)]) for i in range(4) for j in range(4)}
    ways = (((0, 0), (1, 0), (2, 0), (3, 0)), ((0, 3), (1, 3), (2, 3), (3, 3)), ((0, 1), (1, 2), (2, 2), (3, 1)), ((0, 2), (1, 1), (2, 1), (3, 2)),
            ((0, 0), (0, 1), (0, 2), (0, 3)), ((3, 0), (3, 1), (3, 2), (3, 3)), ((1, 0), (1, 1), (1, 2), (1, 3)), ((2, 0), (2, 1), (2, 2), (2, 3)), ((0, 1), (1, 0), (2, 1), (3, 0)),
            ((1, 3), (2, 2), (3, 3)))
    for w in ways:
        p = [knots[w[0]] + rng.normal(0, 0.05, 2)]
        for a, b in zip(w, w[1:]):
            d = knots[b] - knots[a]
            n = np.array([-d[1], d[0]])
            for t in (0.33, 0.66):
                p.append(knots[a] + t * d + rng.uniform(-0.22, 0.22) * n)
            p.append(knots[b] + rng.normal(0, 0.05, 2))
        thread(c, p, width=1.4, halo=0.4, n=6)
    for q in knots.values():
        c.circle(q, 0.23, n=36, fill=tint(OILY, 0.75), color=None)
        for k in range(5):
            a = 2 * math.pi * k / 5 + rng.random()
            c.circle(q + 0.12 * np.array([math.cos(a), math.sin(a)]), 0.075, n=24, fill=OILY, color="white", width=0.4)
    c.segment((0.4, 0.4), (0.95, 0.4), color=PROTEIN, width=1.6)
    c.text((0.95, 0.4), STRUT + "chain", pos="right", color="mutedtext", gap=3)
    c.circle((2.65, 0.4), 0.085, fill=OILY, color=None)
    c.text((2.7, 0.4), STRUT + "oily side chains", pos="right", color="mutedtext", gap=3)
    c.text((x0[1] + W / 2, 0.4), STRUT + "this can go back", color="mutedtext")
    c.text((x0[2] + W / 2, 0.4), STRUT + "this does not", color="mutedtext")
