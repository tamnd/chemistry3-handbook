"""S14, Chapter 6, fig:shp-groups-that-part. Three points on a ball that push each other, in four steps."""

import itertools
import math

import numpy as np
from _s14 import page

from chb.figlib import FULL, figure, models, tint

START = [(14, 85), (17, 215), (12, 320)]                   # the angle from the reader's side, and the direction round it


def step(p, size=0.05):
    d = p[:, None] - p[None]
    r = np.linalg.norm(d, axis=2) + np.eye(len(p))
    push = (d / r[..., None] ** 3).sum(axis=1)
    push -= (push * p).sum(axis=1, keepdims=True) * p
    far = np.linalg.norm(push, axis=1).max()
    p = p + push * min(size, 0.05 / max(far, 1e-9))        # no point moves more than 0.05 of the radius in one step
    return p / np.linalg.norm(p, axis=1, keepdims=True)


def angles(p):
    return sorted(math.degrees(math.acos(float(np.clip(a @ b, -1, 1)))) for a, b in itertools.combinations(p, 2))


@figure("s14-06-groups-that-part", size=(FULL, 1.62), kind="molecule-3d",
        alt="Four balls in a row, each with three orange points and lines from the middle to them. At the start the points are close "
            "together on the front. After more steps they are farther apart. At the end they stand on a circle round the middle, with 120 "
            "degrees between them.")
def part(c):
    page(c, FULL, 1.62)
    p = np.array([(math.sin(a) * math.cos(b), math.sin(a) * math.sin(b), math.cos(a)) for a, b in np.radians(START)])
    shown, turns = {}, (0, 5, 10, 400)
    for k in range(turns[-1] + 1):
        if k in turns:
            shown[k] = p
        p = step(p)
    assert all(abs(a - 120) < 0.05 for a in angles(shown[400]))
    for i, k in enumerate(turns):
        at, r = (1.75 + 3.32 * i, 2.45), 1.25
        view = {"turn": -14.0, "tilt": 12.0, "at": at, "scale": r, "flat": True}
        c.circle(at, r, fill=tint("#6B7280", 0.88), color="muted", width=0.9)
        c.circle((at[0] - 0.42, at[1] + 0.5), 0.2, fill="white", color=None)
        ring = [models._place((math.cos(t), math.sin(t), 0), **view) for t in np.linspace(0, 2 * math.pi, 121)]
        for (a, za, _), (b, zb, _) in itertools.pairwise(ring):
            c.segment(a, b, color="muted", width=0.6 if (za + zb) > 0 else 0.35)
        for d in shown[k]:
            q, z, _ = models._place(d, **view)
            c.segment(at, q, width=1.1, dash="solid" if z > -0.05 else "dashed")
            c.circle(q, 0.15 if z > -0.05 else 0.12, fill="#B45309", color="white", width=0.8)
        c.circle(at, 0.07, fill="ink", color=None)
        low = angles(shown[k])[0]
        c.text((at[0], 0.72), "start" if k == 0 else "at the end" if k == 400 else f"after {k} steps", size="small")
        c.label((at[0], 0.3), rf"\text{{smallest angle }} {low:.0f}^\circ", pos="center", size="footnotesize", color="mutedtext")
        if i:
            c.arrow((at[0] - 1.95, 2.45), (at[0] - 1.4, 2.45), width=1.2)
