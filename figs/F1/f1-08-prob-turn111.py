"""F1, Chapter 8, fig:vec-prob-turn111. The three unit arrows in a cube, and the axis through its corner."""

import itertools
import math

import numpy as np
from _f1_08 import FIRST, SECOND, SUM, Stage

from chb.figlib import FULL, figure

TABLE = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]])        # its columns: where the three unit arrows go
assert (np.linalg.matrix_power(TABLE, 3) == np.eye(3)).all() and round(float(np.linalg.det(TABLE))) == 1
assert (TABLE @ (1, 1, 1) == (1, 1, 1)).all()
# the axes of the text are 1 toward the eye, 2 to the right and 3 up; the stage has x right, y up and z to the eye
STAGE = np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
assert round(float(np.linalg.det(STAGE))) == 1


@figure("f1-08-prob-turn111", size=(FULL, 2.6), panels=2, kind="drawing",
        alt="Left: a cube with three arrows 1, 2 and 3 along the edges that meet at one corner, and a green axis from this corner to the opposite one. "
            "Right: the same cube seen along the green axis. The three arrows are a star with angles of 120 degrees, and a curved arrow goes from 1 to 2.")
def prob_turn111(side, along):
    for c, turn, tilt in ((side, -28, 20), (along, -45, math.degrees(math.atan(1 / math.sqrt(2))))):
        scale = 1.75
        s = Stage(c, turn=turn, tilt=tilt, scale=scale)
        for p, q in itertools.combinations(itertools.product((0, 1), repeat=3), 2):
            if sum(i != j for i, j in zip(p, q, strict=True)) == 1:
                s.line(STAGE @ p, STAGE @ q, color="muted", width=0.8, lift=-3)
        if c is side:
            s.arrow((0, 0, 0), STAGE @ (1.25, 1.25, 1.25), color=SUM, width=2.0)
        for e, colour in zip(np.eye(3), (FIRST, SECOND, "ink"), strict=True):
            s.arrow((0, 0, 0), STAGE @ e, color=colour, width=2.2, lift=2)
        s.show()
        for k, (e, colour) in enumerate(zip(np.eye(3), (FIRST, SECOND, "ink"), strict=True), 1):
            u = np.array(s.at(STAGE @ (1.17 * e)))
            c.text(tuple(u), str(k), pos="center", color=colour)
        if c is along:
            u, v = (np.array(s.at(STAGE @ e)) for e in np.eye(3)[:2])
            a, b = (math.degrees(math.atan2(w[1], w[0])) for w in (u, v))
            b += 360 if b < a else 0
            assert abs(b - a - 120) < 1e-6                  # with the axis toward the eye the turn is against the clock
            c.path([(0.75 * math.cos(t), 0.75 * math.sin(t)) for t in np.radians(np.linspace(a + 8, b - 8, 40))], color=SUM, width=1.4, arrow="->")
            c.view(-2.0, 2.0, -1.9, 1.9)
        else:
            c.view(-1.5, 2.5, -1.4, 2.4)
        c.caption = "from the side" if c is side else "along the axis, toward you"
