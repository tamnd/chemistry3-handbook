"""O1, Chapter 10, fig:alk-e-gives-meso. The two but-2-enes and their dibromides, turned so that both bromine atoms stand up."""

import numpy as np

from _o1_10 import GREY, HIGH, LOW, mid, page, way, words

from chb.figlib import FULL, figure

H = 3.1


def hand(near, side):
    """R or S of one carbon atom of the drawing. side is -1 for the left one and 1 for the right one. near is the group that comes to
    the reader: "CH3" or "H". Bromine stands up. The rank is Br, the other carbon atom (it has Br), CH3, H."""
    group = np.array([side * 0.5, -0.5, 0.8 if near == "CH3" else -0.8])
    br, other = np.array([0, 1.0, 0]), np.array([-side * 1.0, 0, 0])
    return "R" if np.dot(np.cross(br, other), group) < 0 else "S"


def drawing(c, x, y, left, right, unit=0.85):
    """Br up on both carbon atoms, and CH3 and H on a wedge (near) and on dashes (far)."""
    a, b = np.array([x - unit / 2, y]), np.array([x + unit / 2, y])
    c.segment(a, b, width=0.9)
    for p, s, near in ((a, -1, left), (b, 1, right)):
        c.segment(p, p + [0, 0.62], width=0.9)
        words(c, p[0], p[1] + 0.85, "Br", "#7F1D1D")
        far = "H" if near == "CH3" else "CH3"
        q = p + np.array([s * 0.36, -0.55])
        n = np.array([0.55, s * 0.36]) / np.hypot(0.55, 0.36) * 0.075
        c.path([p, q + n, q - n], width=0.3, closed=True, fill="ink")
        words(c, q[0] + s * 0.1, q[1] - 0.24, r"$\mathrm{CH_3}$" if near == "CH3" else "H")
        r = p + np.array([s * 0.66, 0.02])
        for k in range(1, 6):
            u = p + (r - p) * k / 5.5
            c.segment(u + [0, 0.014 * k + 0.01], u - [0, 0.014 * k + 0.01], width=0.9)
        words(c, r[0] + s * (0.36 if far == "CH3" else 0.18), r[1], r"$\mathrm{CH_3}$" if far == "CH3" else "H")


@figure("o1-10-e-gives-meso", size=(FULL, H), kind="structure",
        alt="Above: (E)-but-2-ene gives one product. In the drawing both bromine atoms stand up, both groups CH3 come to the reader, and a dashed line in the middle is a mirror plane: "
            "the meso form. Below: (Z)-but-2-ene gives two products. In each of them one group CH3 comes to the reader and the other one goes away; the two "
            "drawings are mirror images.")
def meso(c):
    page(c, FULL, H)
    assert (hand("CH3", -1), hand("CH3", 1)) in (("R", "S"), ("S", "R"))
    assert hand("CH3", -1) == hand("H", 1) and hand("H", -1) == hand("CH3", 1) != hand("CH3", -1)
    for y, record, name in ((5.85, "2e-but-2-ene", r"(\textit{E})-but-2-ene"), (2.1, "2z-but-2-ene", r"(\textit{Z})-but-2-ene")):
        mid(c, record, 1.45, y, bond=0.68)
        words(c, 1.45, y - 1.05, name)
        x = way(c, 3.0, y, 1.0)
        words(c, x - 0.5, y + 0.33, r"$\mathrm{Br_2}$")
    drawing(c, 8.7, 5.75, "CH3", "CH3")
    c.segment((8.7, 4.75), (8.7, 7.2), color=LOW, width=0.9, dash="dashed")
    words(c, 9.0, 7.35, "mirror plane", LOW)
    words(c, 8.7, 4.4, r"\textit{meso}, (2\textit{R},3\textit{S})", GREY)
    for x, pair in ((6.65, ("CH3", "H")), (11.1, ("H", "CH3"))):
        drawing(c, x, 2.0, *pair)
        h = hand(pair[0], -1)
        words(c, x, 0.65, rf"(2\textit{{{h}}},3\textit{{{h}}})", GREY)
    c.segment((8.88, 0.9), (8.88, 3.1), color=HIGH, width=0.9, dash="dotted")
    words(c, 8.88, 0.22, "two mirror images, equal amounts", GREY)
