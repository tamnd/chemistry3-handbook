"""F4, Chapter 6, fig:dep-six-butanes. Each four corners in a row of the chair are a piece of butane at 60 degrees."""

import numpy as np
from _f4_06 import B, chair, ends, page, spokes

from chb.figlib import FULL, figure, models, molecules

COLOURS = "real"


def ring():
    """Cyclohexane of ideal shape: six carbons in the order of the ring, then the hydrogens of each."""
    r, places, hs = B * np.sqrt(8 / 9), [], []
    for k in range(6):
        a, s = np.radians(60 - 60 * k), 1 if k % 2 == 0 else -1
        u = np.array([np.cos(a), 0, -np.sin(a)])
        p = r * u + (0, s * B / 6, 0)
        places.append(p)
        hs += [p + 1.09 * np.array([0, s, 0]), p + 1.09 * (np.sqrt(8 / 9) * u - (0, s / 3, 0))]
    return np.array(places + hs)


def turn_angle(a, b, c, d):
    """The turn angle about the bond from b to c. It is positive with the clock, seen with b in front."""
    u, v, w = b - a, c - b, d - c
    m, n = np.cross(u, v), np.cross(v, w)
    return np.degrees(np.arctan2(np.cross(m, n) @ v / np.linalg.norm(v), m @ n))


@figure("f4-06-chair-is-six-butanes", size=(FULL, 1.75), aspect="auto", kind="molecule-3d",
        alt="At the left a model of cyclohexane, C6H12, as a chair. In the middle the chair as lines, with four corners in a row "
            "in colour. At the right the view along the bond in the middle of these four: the two others stand at 60 degrees.")
def chair_is_six_butanes(c):
    page(c, FULL, 1.75, low=0.0)
    xyz = ring()
    assert abs(np.linalg.norm(xyz[0] - xyz[3]) - ends(60)) < 1e-9 and abs(np.linalg.norm(xyz[0] - xyz[1]) - B) < 1e-9
    assert [round(turn_angle(*(xyz[(k + j) % 6] for j in range(4)))) for k in range(6)] == [60, -60] * 3
    models.molecule(c, molecules.structure("structures/cyclohexane.yaml"), scale=0.72, at=(2.4, 2.5), xyz=xyz, turn=-13, tilt=14)
    o, size = np.array([7.3, 2.5]), 1.35
    p = [o + size * q[0] for q in chair()]
    for k in range(6):
        c.segment(p[k], p[(k + 1) % 6], color="muted", width=1.0)
    for k in (0, 1, 2):
        c.segment(p[k], p[k + 1], color="accent", width=2.6)
    for n, k in enumerate((0, 1, 2, 3), 1):
        d = p[k] - o
        c.text(p[k] + 0.32 * np.array([d[0] > 1, np.sign(d[1]) * (k != 1)]), str(n), color="accent")
    x, y = 11.6, 2.45
    c.circle((x, y), 0.5, width=1.0)
    spokes(c, (x, y), ("CH2", "H", "H"), 60, 1.1, inner=0.5)
    spokes(c, (x, y), ("CH2", "H", "H"), 0, 1.1)
    c.arc((x, y), 0.72, 30, 90, color="accent", width=1.0)
    c.text((x + 0.98, y + 0.98), "60°", color="accent")
    for x, words in ((2.4, "the model"), (7.3, "four corners in a row"), (11.6, "along the bond 2 to 3")):
        c.text((x, 0.45), words, color="mutedtext")
