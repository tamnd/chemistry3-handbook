"""P1, Chapter 11, fig:sha-points-on-a-sphere. Four points on a ball push each other apart, step by step."""

import numpy as np
from _p1_11 import BEST, MARK, downhill

from chb.figlib import FULL, domains, figure, models, tint

START = [(0.10, 0.75, 0.65), (0.75, 0.35, 0.56), (-0.45, 0.30, 0.84), (0.25, -0.35, 0.90)]
WAY = downhill(START, 400)
SHOWN = (0, 2, 6, 400)
SUMS = [domains.energy(WAY[k]) for k in SHOWN]
assert abs(SUMS[-1] - BEST[4]) < 6e-5 and all(a > b for a, b in zip(SUMS, SUMS[1:], strict=False))
R = 1.12


<<<<<<< HEAD
def best_angles(n, power):
    """All angles between n points at their best places, when the score of a pair is 1/r**power."""
    i, j = np.triu_indices(n, 1)
    found = None
    for seed in range(6):                                   # from several starts, because one can end in a poor place
        p = np.random.default_rng(seed).normal(size=(n, 3))
        p /= np.linalg.norm(p, axis=1, keepdims=True)
        score, step = np.inf, 0.1
        while step > 1e-9:
            d = p[:, None] - p[None]
            r = np.linalg.norm(d, axis=2)
            np.fill_diagonal(r, np.inf)
            push = (d / r[..., None] ** (power + 2)).sum(axis=1)
            push -= (push * p).sum(axis=1, keepdims=True) * p
            q = p + step * push / max(np.linalg.norm(push), 1e-30)
            q /= np.linalg.norm(q, axis=1, keepdims=True)
            now = float((np.linalg.norm(q[i] - q[j], axis=1) ** -power).sum())
            p, score, step = (q, now, 1.3 * step) if now < score - 1e-14 else (p, score, step / 2)
        if found is None or score < found[0] - 1e-9:
            found = (score, p)
    return np.sort(np.degrees(np.arccos(np.clip((found[1][i] * found[1][j]).sum(axis=1), -1, 1))))


# The text says that the best places of 2, 3, 4 and 6 groups are the same with 1/r, 1/r^2 and 1/r^6.
for _n in (2, 3, 4, 6):
    _p = domains.directions(_n)[0]
    _i, _j = np.triu_indices(_n, 1)
    _known = np.sort(np.degrees(np.arccos(np.clip((_p[_i] * _p[_j]).sum(axis=1), -1, 1))))
    for _power in (1, 2, 6):
        assert np.abs(best_angles(_n, _power) - _known).max() < 0.05, (_n, _power)


=======
>>>>>>> origin/main
@figure("p1-11-points-on-a-sphere", size=(FULL, 2.0), panels=4, share=False, kind="molecule-3d",
        alt="A ball with four points, four times. At the start all four are close together on the front. After two and "
            "after six steps they are further apart. At the end they are the corners of a tetrahedron. The push of all pairs "
            "falls to 3.674.")
def points_on_a_sphere(*panels):
    for c, k, total in zip(panels, SHOWN, SUMS, strict=True):
        c.fixed = 1.0
        c.circle((0, 0), R, fill=tint(MARK, 0.92), color="muted", width=0.8)
        for z, p in sorted((models.view(p, 25, 12)[2], tuple(p)) for p in WAY[k]):
            x, y, _ = models.view(np.array(p), 25, 12)
            front = z >= 0
            c.segment((0, 0), (R * x, R * y), color=MARK if front else tint(MARK, 0.5), width=1.1)
            c.circle((R * x, R * y), 0.13 if front else 0.10, n=36, fill=MARK if front else tint(MARK, 0.5), color="ink", width=0.5)
        c.point((0, 0), r=1.4)
        c.text((0, -1.62), f"push {total:.3f}")
        c.caption = "the start" if k == 0 else "the end" if k == SHOWN[-1] else f"after {k} steps"
