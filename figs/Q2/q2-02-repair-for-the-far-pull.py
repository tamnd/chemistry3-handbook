"""Q2, Chapter 2, fig:lev-repair. Lines between all pairs of atoms of two water molecules, and the pull with and without its brake."""
from _q2_02 import BACK, FULL, GOOD, STRUT, figure, frame, lines, molecule, np, page, structure

from chb.figlib import models


@figure("q2-02-repair-for-the-far-pull", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Left, two water molecules with green lines from each atom of one to each atom of the other, thicker for the pairs that are near. Right, a graph of the pull of one pair against the distance: "
            "a dashed curve falls without end at short distances, and a solid curve follows it at long distances and becomes flat at short ones.")
def repair(c):
    page(c, FULL, 2.75)
    w, s = structure("structures/water.yaml"), 0.72
    here, there = np.array((1.5, 3.75)), np.array((4.75, 3.75))
    _, xyz = models.mo.solid(w)
    xyz = np.asarray(xyz, float)
    h = xyz[1] - xyz[0]                               # one bond of the first molecule points at the oxygen of the second

    def turned(angle):
        k = np.array([[np.cos(angle), -np.sin(angle), 0], [np.sin(angle), np.cos(angle), 0], [0, 0, 1]])
        return (xyz - xyz[0]) @ k.T

    bond, half = np.arctan2(h[1], h[0]), np.arctan2(*(xyz[1:].sum(axis=0) - 2 * xyz[0])[[1, 0]])
    one, two = turned(-bond), turned(-half)
    a = [here + s * models.view(p, 0, 0)[:2] for p in one]
    b = [there + s * models.view(p, 0, 0)[:2] for p in two]
    near = min(np.linalg.norm(p - q) for p in a for q in b)
    for p in a:
        for q in b:
            r = np.linalg.norm(p - q) / near
            c.segment(p, q, color=GOOD, width=0.35 + 2.2 / r ** 4, layer=BACK)
    for at, places in ((here, one), (there, two)):
        molecule(c, w, turn=0, tilt=0, scale=s, at=tuple(at), xyz=places)
    lines(c, 3.12, 1.7, "one line for each pair of atoms,", "thick where they are near")
    f = frame(c, (0, 3), (-2.2, 0.3), (7.9, 0.85, 13.1, 6.3))
    c.arrow(f(0, -2.2), f(0, 0.3), color="muted", width=0.9)
    c.arrow(f(0, 0), f(3.02, 0), color="muted", width=0.9)
    r = np.linspace(0.01, 2.95, 240)
    far = r[r > 0.8772]
    c.curve([f(x, -1 / x ** 6) for x in far], color=GOOD, width=1.2, dash="dashed")
    c.curve([f(x, -1 / (x ** 6 + 0.75)) for x in r], color=GOOD, width=1.8)
    c.text((7.75, 6.65), STRUT + "energy of one pair", pos="right", gap=0, color="muted")
    c.text((13.1, 6.05), STRUT + "distance", pos="left", gap=0, color="muted")
    lines(c, *f(1.18, -1.55), "without the brake", pos="right", color=GOOD)
    c.text(f(0.08, -0.95), STRUT + "with it", pos="right", gap=0, color=GOOD)
