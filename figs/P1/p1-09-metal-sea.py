"""P1, Chapter 9, fig:bon-metal-sea. Copper cores in rows and loose electrons between them, without and with a cell."""

import numpy as np
from _p1_09 import MARK, PULL, tint

from chb.figlib import FULL, figure
from chb.figlib import elements as el
from chb.figlib import physics as ph

R, STEP, HIGH = 0.31, 1.0, 3 ** 0.5 / 2


def cores():
    return [(x * STEP + (0.5 if y % 2 else 0.0), y * HIGH) for y in range(4) for x in range(7 - y % 2)]


def walkers(drift, seed=12):
    """One electron for each core: a place between the cores and an arrow that runs over no core and stays inside."""
    rng, out = np.random.default_rng(seed), []
    balls = np.array(cores())
    while len(out) < len(balls):
        p, turn = rng.uniform((-0.5, -0.4), (6.5, 3.0)), rng.uniform(0, 2 * np.pi)
        v = 0.42 * np.array([np.cos(turn), np.sin(turn)]) + (drift * 0.42, 0)
        v *= max(1.0, 0.36 / np.hypot(*v))
        way = p + np.linspace(0, 1, 9)[:, None] * v
        if np.min(np.hypot(*(way[:, None] - balls[None]).transpose(2, 0, 1))) < R + 0.05:
            continue
        if not (np.all(way > (-0.52, -0.42)) and np.all(way < (6.52, 3.02))):
            continue
        if all(np.min(np.hypot(*(way[:, None] - w[None]).transpose(2, 0, 1))) > 0.13 for _, _, w in out):
            out.append((p, v, way))
    return [(p, v) for p, v, _ in out]


@figure("p1-09-metal-sea", size=(FULL, 2.2), panels=2, kind="particles",
        alt="Two pieces of copper. In each, balls with the sign Cu and a plus stand in rows, and one small dot for each "
            "ball, an electron, is somewhere between them. Left, the arrows on the dots point in all directions. "
            "Right, the ends of the piece are joined to a cell, and most arrows point a little to the positive end.")
def metal_sea(*panels):
    for i, (c, words) in enumerate(zip(panels, ("a piece of copper on the table", "the same piece in a circuit"), strict=True)):
        c.view(-1.1, 7.1, -1.9, 3.3)
        c.caption = words
        c.polygon([(-0.6, -0.5), (6.6, -0.5), (6.6, 3.1), (-0.6, 3.1)], fill=tint(PULL, 0.88), color="muted", width=0.7)
        for p in cores():
            el.atom(c, p, "Cu", r=R, charge=1, size="tiny")
        for p, v in walkers(0.9 * i):
            c.arrow(p, p + v, color=PULL, width=0.8)
            c.point(p, r=1.5, color=PULL)
        if i:
            c.path([(-0.6, 1.3), (-0.95, 1.3), (-0.95, -1.35), (2.7, -1.35)], width=0.9)
            c.path([(6.6, 1.3), (6.95, 1.3), (6.95, -1.35), (3.2, -1.35)], width=0.9)
            ph.battery(c, (2.7, -1.35), (3.2, -1.35), size=0.3, plate=0.6)
        else:
            c.point((1.3, -1.2), r=1.5, color=PULL)
            c.text((1.45, -1.2), "one loose electron", color=MARK, pos="right", gap=1)
