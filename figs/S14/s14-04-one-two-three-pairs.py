"""S14, Chapter 4, fig:shr-one-two-three-pairs. Ethane, ethene and ethyne at one scale, with the measured lengths."""

import chb.molecule as shapes
import numpy as np
from _s14_04 import MARK, SHARED, page, words
from chb.figlib import WIDE, elements, figure, molecules

COLOURS = "real"
K = 1.32                                           # cm in the drawing for 1 angstrom
THREE = [(molecules.structure("structures/ethane.yaml"), "ethane", "154 pm", 1, 7.2),
         (molecules.structure("structures/ethene.yaml"), "ethene", "134 pm", 2, 4.1),
         (molecules.structure("structures/ethyne.yaml"), "ethyne", "120 pm", 3, 1.35)]


def flat(mol):
    """The atoms with the first carbon at zero and the second one on the x axis, seen from the side."""
    full, places = shapes.solid(mol)
    q = np.array(places, float) - places[0]
    x = q[1] / np.linalg.norm(q[1])
    side = next((p for p in q[2:] if np.linalg.norm(np.cross(p, x)) > 0.1), np.array([0.3, 0.9, 0.2]))
    y = side - (side @ x) * x
    y /= np.linalg.norm(y)
    z, a = np.cross(x, y), np.radians(22) if len(q) == 8 else 0      # a small turn, so that no hydrogen of ethane hides another one
    return full, np.stack([q @ x, q @ (np.cos(a) * y + np.sin(a) * z), q @ (np.cos(a) * z - np.sin(a) * y)], axis=1)


@figure("s14-04-one-two-three-pairs", size=(WIDE, 3.5), kind="structure",
        alt="Three models under each other at one scale, with the left carbon balls on one vertical line. Ethane has one stick between the "
            "carbon balls and 154 pm, ethene two sticks and 134 pm, ethyne three sticks and 120 pm.")
def three(c):
    page(c, WIDE, 3.5)
    x0 = 5.2
    for mol, name, length, n, y in THREE:
        full, q = flat(mol)
        assert f"{100 * q[1][0]:.0f} pm" == length or abs(100 * q[1][0] - float(length[:3])) < 1.0, (name, q[1])
        p = [np.array([x0 + K * a[0], y + K * a[1]]) for a in q]
        order = sorted(range(len(p)), key=lambda i: q[i][2])
        for b in full.bonds:
            u, v = p[b.a], p[b.b]
            w = np.array([-(v - u)[1], (v - u)[0]]) / np.linalg.norm(v - u)
            for k in range(b.order):
                s = 0.17 * (k - (b.order - 1) / 2) * w
                c.segment(u + s, v + s, color=SHARED if {b.a, b.b} == {0, 1} else "ink", width=2.4 if {b.a, b.b} == {0, 1} else 1.6)
        for i in order:
            s = full.atoms[i].symbol
            elements.atom(c, p[i], s, 0.32 if s == "C" else 0.22)
        words(c, (1.35, y + 0.2), name)
        words(c, (1.35, y - 0.35), length, colour=MARK, size="footnotesize")
        low = y - 0.58
        for i in (0, 1):
            c.segment((p[i][0], low - 0.12), (p[i][0], low + 0.12), color=MARK, width=1.0)
        c.segment((p[0][0], low), (p[1][0], low), color=MARK, width=1.0)
    c.segment((x0, 0.35), (x0, 8.6), color="muted", width=0.5, dash="dashed")
