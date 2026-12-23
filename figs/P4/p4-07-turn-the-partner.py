"""P4, Chapter 7, fig:hit-turn. The still picture of the moving figure: NO flies at ozone, from the side and as the NO sees it."""

from _p4_07 import FULL, INK, SHAPE, label, math, np, page

from chb.figlib import elements, figure, models
from chb.figlib import molecules as mo

H = 2.6
COLOURS = "real"
TURN, TILT, TOUCH = 25, 20, 3.0                           # degrees, and the distance at which two balls touch, in angstroms
NO = 1.15077                                              # the length: Huber and Herzberg, in the NIST Chemistry WebBook
def turned(p):
    a, b = math.radians(TURN), math.radians(TILT)
    x, z = p[0] * math.cos(a) + p[2] * math.sin(a), p[2] * math.cos(a) - p[0] * math.sin(a)
    return np.array([x * math.cos(b) - p[1] * math.sin(b), x * math.sin(b) + p[1] * math.cos(b), z])
def touch(p):
    """How far from the middle of ozone the nitrogen is when it touches the atom at p, on its way along x."""
    return math.sqrt(TOUCH ** 2 - p[1] ** 2 - p[2] ** 2) - p[0]


@figure("p4-07-turn-the-partner", size=(FULL, H), kind="molecule-3d",
        alt="On the left a molecule of nitrogen monoxide flies with its nitrogen side in front toward the middle of a turned molecule of ozone. On the "
            "right the same ozone as the nitrogen sees it, with a cross on the middle of the way. An end atom of ozone comes first.")
def turn_the_partner(c):
    page(c, FULL, H)
    ozone = mo.structure("structures/ozone.yaml")
    xyz = np.array(ozone.record["space"]["xyz"], float)
    xyz = np.array([turned(p) for p in xyz - xyz.mean(axis=0)])
    far = [touch(p) for p in xyz]
    assert int(np.argmax(far)) != 1 and [round(100 * d) for d in far] == [206, 282, 397]
    c.arrow((0.4, 3.2), (6.55, 3.2), color=INK, width=0.8, dash="dashed")
    models.molecule(c, ozone, scale=0.95, at=(5.3, 3.2), xyz=xyz)
    c.segment((1.9 - 0.95 * NO, 3.14), (1.9, 3.14), width=1.1)
    c.segment((1.9 - 0.95 * NO, 3.26), (1.9, 3.26), width=1.1)
    elements.atom(c, (1.9 - 0.95 * NO, 3.2), "O", 0.34, "symbol")
    elements.atom(c, (1.9, 3.2), "N", 0.34, "symbol")
    label(c, 3.5, 6.05, "from the side", INK, "center", size="")
    label(c, 1.85, 1.75, "NO, nitrogen in front", INK, "center")
    label(c, 5.3, 1.75, "ozone", INK, "center")
    c.segment((7.55, 0.9), (7.55, 6.1), color="muted", width=0.5)
    c.circle((10.4, 3.2), 1.9, n=60, color="muted", width=0.7, dash="dashed")
    models.molecule(c, ozone, scale=1.1, at=(10.4, 3.2), xyz=np.stack([xyz[:, 2], xyz[:, 1], -xyz[:, 0]], axis=1))
    for u, v in ((0.16, 0), (0, 0.16)):
        c.segment((10.4 - u, 3.2 - v), (10.4 + u, 3.2 + v), color=SHAPE, width=1.6)
    label(c, 10.4, 6.05, "as the nitrogen sees it", INK, "center", size="")
    label(c, 6.7, 0.4, "An end atom comes first. This is a good side.", SHAPE, "center")
