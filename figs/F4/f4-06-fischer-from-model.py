"""F4, Chapter 6, fig:dep-hoop. A chain of four carbons that is held for the cross: every bond eclipsed, the chain bent away
from the eye, and the cross that the eye sees."""

import math

import numpy as np
from _f4_06 import COS, H_LENGTH, SIN, B, _threes, cross, eye, ladder, page, unit

from chb.figlib import FULL, figure, models, molecules

COLOURS = "real"
PATH = "structures/erythrose-open.yaml"           # O1 C2 C3 O4 C5 O6 C7 O8, then the hydrogens


def held():
    """The places of the atoms. The eye is at the end of the third axis; the second axis is up."""
    c3, c4 = np.array([0, B / 2, 0]), np.array([0, -B / 2, 0])
    up, down = np.array([0, COS, -SIN]), np.array([0, -COS, -SIN])
    c2, c5 = c3 + B * up, c4 + B * down
    s, f = math.sin(math.radians(60)) * SIN, 0.5 * SIN
    right3, left3 = np.array([s, COS, f]), np.array([-s, COS, f])
    right4, left4 = np.array([s, -COS, f]), np.array([-s, -COS, f])
    o3, o4 = c3 + 1.43 * right3, c4 + 1.43 * right4
    a = np.array([0.0, 1.0, 0.0])
    o1 = c2 + 1.21 * unit(np.array([0.75, 0.45, -0.3]))
    h2 = c2 + H_LENGTH * unit(np.array([-0.75, 0.45, -0.3]))
    t = [c5 + k * d for k, d in zip((1.43, H_LENGTH, H_LENGTH), _threes(c5 - c4, c3 - c4))]
    # O1, C2, C3, O(C3), C4, O(C4), C5, O(C5); then H on C2, C3, O, C4, O, C5, C5, O
    return np.array([o1, c2, c3, o3, c4, o4, c5, t[0], h2, c3 + H_LENGTH * left3, o3 + 0.96 * unit(right3 + 0.8 * a),
                     c4 + H_LENGTH * left4, o4 + 0.96 * unit(right4 - 0.8 * a), t[1], t[2], t[0] + 0.96 * unit(t[0] - c5 - (0, 0, 1.2))])


@figure("f4-06-fischer-from-model", size=(FULL, 2.6), aspect="auto", kind="molecule-3d",
        alt="At the left a model of erythrose, a sugar with four carbons, from the side. The chain bends away from an eye at the "
            "right, and H and OH of the two inner carbons point toward the eye. In the middle what the eye sees. At the right "
            "the cross with two rungs: CHO above, CH2OH below, both OH at the right.")
def fischer_from_model(c):
    page(c, FULL, 2.6, low=0.0)
    mol, xyz = molecules.structure(PATH), held()
    assert ladder(PATH, (2, 3, 5, 7)) == ["right", "right"]
    side = np.stack([xyz[:, 2], xyz[:, 1], -xyz[:, 0]], axis=-1)
    y = 3.75
    models.molecule(c, mol, scale=0.85, at=(3.0, y), xyz=side)
    c.segment((4.35, y), (5.05, y), color="muted", width=0.8, dash="dashed")
    eye(c, (5.35, y), -0.3)
    models.molecule(c, mol, scale=0.85, at=(8.0, y), xyz=xyz)
    cross(c, (11.6, y + 0.5), [("H", "OH"), ("H", "OH")], "CHO", "CH2OH", arm=0.8, step=1.0)
    for x, words in ((2.9, "from the side"), (8.0, "what the eye sees"), (11.6, "the cross")):
        c.text((x, 0.4), words, color="mutedtext")
