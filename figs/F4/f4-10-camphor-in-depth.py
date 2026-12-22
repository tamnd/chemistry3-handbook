"""F4, Chapter 10, fig:rin-camphor. Camphor as a model without its hydrogens and as a drawing with numbers."""

import numpy as np
from chb.figlib import FULL, figure, models, molecules, tint
from chb.figlib.molecules import FILL

from _f4_hetero import beside
from _f4_ring import COUNT, MARK, MINUS, page, skeleton

COLOURS = "real"
MOL = molecules.structure("structures/camphor.yaml")
WAY = (7, 9, 11, 4, 5, 6, 2)                                       # the atoms of places 1 to 7
assert all(b - 1 in MOL._near(a - 1) for a, b in zip(WAY, (*WAY[1:6], 7, 4), strict=True) if b != 4 or a == 11) and MOL.formula == "C10H16O"
assert {m + 1 for m in MOL._near(1)} == {1, 3, 4, 7} and 8 - 1 in MOL._near(6) and 10 - 1 in MOL._near(8)
XYZ = np.asarray(models.mo.solid(MOL)[1], float)[: len(MOL.atoms)]


def view_like(drawn):
    """The turn and the tilt at which the model looks most like the flat drawing."""
    flat = np.asarray(drawn, float)
    flat = flat - flat.mean(axis=0)

    def miss(way):
        q = models.view(XYZ, *way)[:, :2]
        q = q - q.mean(axis=0)
        a = np.arctan2((q[:, 0] * flat[:, 1] - q[:, 1] * flat[:, 0]).sum(), (q * flat).sum())
        r = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
        t = q @ r.T
        s = (t * flat).sum() / (t * t).sum()
        return ((s * t - flat) ** 2).sum(), a

    best = min(((u, v) for u in range(-180, 180, 6) for v in range(-90, 91, 6)), key=lambda w: miss(w)[0])
    return best, miss(best)[1]


@figure("f4-10-camphor-in-depth", size=(FULL, 2.4), aspect="auto", kind="molecule-3d",
        alt="Camphor two times. On the left a model of balls and sticks without its hydrogens. Seven balls of the frame are orange, three methyl "
            "groups are grey, and the oxygen is red. On the right the flat drawing with the numbers 1 to 7 at the same seven atoms.")
def camphor(c):
    page(c, FULL, 2.4)
    (turn, tilt), a = view_like(MOL.xy)
    q = models.view(XYZ, turn, tilt)
    r = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
    at = q[:, :2] @ r.T
    s = 1.02
    at = np.array([3.5, 3.35]) + s * (at - (at.min(axis=0) + at.max(axis=0)) / 2)
    parts = [(q[[b.a, b.b], 2].mean(), b) for b in MOL.bonds] + [(q[i, 2], i) for i in range(len(at))]
    for z, part in sorted(parts, key=lambda p: p[0]):
        if isinstance(part, int):
            n = part + 1
            ink = COUNT if n in WAY else "#DC2626" if MOL.atoms[part].symbol == "O" else "#94A3B8"
            size = 0.25 * (1 + 0.09 * z)
            c.circle(tuple(at[part]), size, n=40, fill=tint(ink, 0.15), color="#1E293B", width=0.7)
            c.circle((at[part][0] - 0.3 * size, at[part][1] + 0.35 * size), 0.16 * size, n=16, fill="#FFFFFF", color=None)
        else:
            u, v = at[part.a], at[part.b]
            across = np.array([-(v - u)[1], (v - u)[0]]) / np.hypot(*(v - u)) * 0.06
            for k in range(part.order):
                e = (2 * k - part.order + 1) * across
                c.segment(tuple(u + e), tuple(v + e), color="#475569", width=2.4)
    d = skeleton(c, MOL, (9.9, 3.35), 1.12)
    where = {7: 130, 9: 200, 11: 320, 4: 0, 5: 65, 6: 115, 2: 270}
    for n in WAY:
        c.circle(d.atom(n), 0.13, n=24, fill=tint(COUNT, 0.55), color=None, layer=FILL)
    beside(c, d, {n: (str(k), where[n]) for k, n in enumerate(WAY, 1)}, {n: MINUS if n == 9 else COUNT for n in WAY}, d=0.33, size="small")
    c.text((3.5, 0.45), r"\strut seven atoms of the frame", color=COUNT)
    c.text((9.9, 0.45), r"\strut the same seven, with numbers", color=MARK)
