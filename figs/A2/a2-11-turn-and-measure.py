"""A2, Chapter 11, fig:noe-turn. The OH group of carvacrol, turned to the hydrogen atom c and turned to the CH3 group."""

from _a2_11 import FULL, NOE, between, figure, frames, math, models, molecules, np, page, solid, words

O, H, C1, HC, METHYL = 9, 23, 8, 24, (20, 21, 22)                         # numbers from 0 in the record
SCALE, TURN, TILT = 0.7, 8, 12


def turned(xyz, angle):
    """The atoms with the hydrogen atom of the OH turned round the bond C-O by an angle in degrees; 0 is towards c."""
    out = np.array(xyz)
    ax = xyz[O] - xyz[C1]
    ax = ax / np.linalg.norm(ax)
    v, t = xyz[H] - xyz[C1], math.radians(angle)
    out[H] = xyz[C1] + v * math.cos(t) + np.cross(ax, v) * math.sin(t) + ax * ax.dot(v) * (1 - math.cos(t))
    return out


@figure("a2-11-turn-and-measure", size=(FULL, 2.5), aspect="auto", kind="structure",
        alt="Two models of carvacrol. In the left one the OH group is turned to the hydrogen atom c of the ring, and a dotted thread says 2.2 "
            "angstroms. In the right one it is turned to the CH3 group, and a dotted thread to its nearest hydrogen atom says 2.1 angstroms.")
def two(c):
    page(c, FULL, 2.5)
    _, xyz = solid("carvacrol")
    xyz = xyz - (xyz.min(axis=0) + xyz.max(axis=0)) / 2
    for (x, _, _), angle, want in zip(frames(c, ("turned to c", r"turned to the CH$_3$ group"), 5.7), (0, 180), (2.21, 2.12), strict=True):
        at = (x, 2.75)
        p = turned(xyz, angle)
        far = lambda i: np.linalg.norm(p[i] - p[H])
        to = HC if angle == 0 else min(METHYL, key=far)
        assert abs(far(to) - want) < 0.01
        models.molecule(c, molecules.structure("structures/carvacrol.yaml"), TURN, TILT, SCALE, at, xyz=p)
        a, b = (np.array(at) + SCALE * models.view(p[i], TURN, TILT)[:2] for i in (H, to))
        m = between(c, a, b, colour=NOE, bend=-0.45, short=0.24, width=1.9)
        words(c, m[0] + (-0.1 if angle == 0 else 0.65), m[1] + (0.35 if angle == 0 else 0.25), f"{far(to):.1f} Å", colour=NOE)
        q = np.array(at) + SCALE * models.view(p[HC], TURN, TILT)[:2]
        words(c, q[0] - 0.38, q[1] + 0.08, "c")
