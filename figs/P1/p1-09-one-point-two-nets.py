"""P1, Chapter 9, fig:bon-one-point-two-nets. Diamond and graphite: the same atoms, and another arrangement."""

import numpy as np

from chb.figlib import FULL, crystal, figure
from chb.figlib import elements as el

DIAMOND = crystal.diamond("C")
A, HIGH, BOND = 246.4, 671.1, 246.4 / 3 ** 0.5         # pm, graphite: handbookgraphite
assert round(BOND) == 142 and round(HIGH / 2) == 336 and crystal.neighbours(DIAMOND)[0] == 4




def layer(k, half=390.0):
    """The atoms of the layer k of graphite in pm, a square piece. Every second layer is moved by one bond."""
    e1, e2 = A * np.array([1, 0]), A * np.array([0.5, 3 ** 0.5 / 2])
    spots = (i * e1 + j * e2 + np.array([0, (s + k % 2) * BOND]) for i in range(-6, 7) for j in range(-6, 7) for s in (0, 1))
    return [np.array([*p, k * HIGH / 2]) for p in spots if abs(p[0]) < half and abs(p[1]) < half]


def net(c, atoms, bond, r):
    """Balls at the places of atoms, with a line between two that are one bond apart, from back to front."""
    near = [(p, q) for i, p in enumerate(atoms) for q in atoms[i + 1:] if abs(np.linalg.norm(p - q) / bond - 1) < 0.01]
    parts = []
    for p, q in near:
        cut = 0.9 * r / bond                           # the line starts at the skin of the ball
        for t in range(4):
            a, b = (p + (q - p) * (cut + (1 - 2 * cut) * k / 4) for k in (t, t + 1))
            parts.append((float(c.camera.depth((a + b) / 2)), 0, a, b))
    parts += [(float(c.camera.depth(p)), 1, p, None) for p in atoms if any(p is s for pair in near for s in pair)]
    for _, ball, p, q in sorted(parts, key=lambda t: t[:2]):
        if ball:
            el.atom(c, c.P(p), "C", r=r, show="none")
        else:
            c.segment(c.P(p), c.P(q), color="muted", width=1.6)


@figure("p1-09-one-point-two-nets", size=(FULL, 2.5), panels=2, share=False, view=(20, 13), kind="crystal",
        alt="Two pieces of crystal made of carbon atoms. Diamond: a net in space, in which each atom inside is joined to four "
            "others. Graphite: three flat layers one above the other. In a layer each atom is joined to three others, in "
            "rings of six, and no line goes from one layer to the next.")
def one_point_two_nets(a, b):
    a.caption, b.caption = "diamond", "graphite"
    net(a, [np.asarray(p) for _, p in crystal.sites(DIAMOND)], 3 ** 0.5 / 4, 0.06)
    layers = [layer(k) for k in range(3)]
    for atoms in layers:
        net(b, atoms, BOND, 27)
