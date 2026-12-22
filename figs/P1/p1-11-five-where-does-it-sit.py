"""P1, Chapter 11, fig:sha-five-where-does-it-sit. The two places for one lone pair among five groups, and the molecule."""

import numpy as np

from chb.figlib import FULL, domains, figure, models, molecules

SF4 = molecules.structure("structures/sulfur-tetrafluoride.yaml")
ANGLES = sorted(domains.angle(SF4, i, 2, j) for i in (1, 3, 4, 5) for j in (1, 3, 4, 5) if i < j)
assert round(ANGLES[-1], 1) == 173.1 and round(ANGLES[-2], 1) == 101.6 and round(ANGLES[0], 1) == 87.8
TOP, RING = 3 / np.sqrt(2) + 1 / 2, 2 / np.sqrt(2) + 2 / np.sqrt(3)
assert round(TOP, 3) == 2.621 and round(RING, 3) == 2.569


def relaxed(w):
    """Five points on a ball, the lone pair pushes w times: the angle of the two on top and below, and that of the two others."""
    def score(a, b):
        at = [(1, 0, 0), (-np.sin(a), np.cos(a), 0), (-np.sin(a), -np.cos(a), 0), (-np.cos(b), 0, np.sin(b)), (-np.cos(b), 0, -np.sin(b))]
        i, j = np.triu_indices(5, 1)
        push = np.array([w, 1, 1, 1, 1])
        return float((push[i] * push[j] / np.linalg.norm(np.array(at)[i] - np.array(at)[j], axis=1)).sum())
    a, b, step, now = 0.02, 1.0, 0.1, score(0.02, 1.0)
    while step > 1e-7:
        then, a2, b2 = min((score(a + x, b + y), a + x, b + y) for x, y in ((step, 0), (-step, 0), (0, step), (0, -step)))
        a, b, now, step = (a2, b2, then, step) if then < now - 1e-14 else (a, b, now, step / 2)
    return 180 - 2 * np.degrees(a), 2 * np.degrees(b)


# The text: with the push 1.25 the points give 169 and 124 degrees, and the measured angles are 173.1 and 101.6.
assert [round(x) for x in relaxed(1.0)] == [180, 120] and [round(x) for x in relaxed(1.25)] == [169, 124]
assert [round(x) for x in relaxed(1.5)] == [157, 129]                # a harder push opens the second angle still more


@figure("p1-11-five-where-does-it-sit", size=(FULL, 2.1), panels=3, share=False, kind="molecule-3d",
        alt="An atom A with four X and a lone pair, twice. Left the lone pair is on top and has three neighbours at 90 "
            "degrees. In the middle it is on the triangle and has two neighbours at 90 degrees. Right the measured model "
            "of sulfur tetrafluoride: the lone pair is on the triangle, and two F are almost in one line.")
def five_where_does_it_sit(a, b, c):
    bonds, lone = domains.directions(5, 1)
    top = np.array([(0, -1, 0), *[(np.sin(t), 0, np.cos(t)) for t in np.radians([70, 190, 310])], (0, 1, 0)])
    domains.groups(a, 5, 1, places=top, turn=20, tilt=14, scale=0.85)
    a.caption = "three near neighbours"
    domains.groups(b, 5, 1, places=np.array([*bonds, *lone]), turn=30, tilt=14, scale=0.85)
    b.caption = "two near neighbours"
    # the measured directions, turned so that the two F of the long line stand up as in (b)
    xyz = np.array(models.mo.solid(SF4)[1])
    d = np.array([(p - xyz[1]) / np.linalg.norm(p - xyz[1]) for p in xyz[[0, 2, 3, 4]]])
    d = d[:, [1, 0, 2]] * np.array([-1, 1, 1])                 # the lone pair is at (0, 1, 0) of the record
    pair = domains.spread(d, 1)
    assert pair[0][0] < -0.99
    domains.groups(c, 5, 1, centre="S", ends="F", places=np.array([*d, *pair]), turn=205, tilt=14, scale=0.93)
    c.caption = "sulfur tetrafluoride"
