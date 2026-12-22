"""P1, Chapter 11, fig:sha-bond-arrow. The shifted electrons of hydrogen chloride, and the arrow that stands for them."""

import numpy as np
from _p1_11c import HCL, MU, full

from chb.figlib import WIDE, figure, tint

SHARE = MU["HCl"] / full(HCL)


def egg(p, q, r, s, n=40):
    """The outline round a circle of radius r at p and a smaller one of radius s at q, on the right of it."""
    a = np.arccos((r - s) / (q - p))
    big = [(p + r * np.cos(t), r * np.sin(t)) for t in np.linspace(a, 2 * np.pi - a, n)]
    small = [(q + s * np.cos(t), s * np.sin(t)) for t in np.linspace(-a, a, n)]
    return big + small


@figure("p1-11-bond-arrow", size=(WIDE, 1.95), panels=2, kind="particles",
        alt="On the left the nuclei of chlorine and hydrogen inside a cloud that is large round chlorine and small round "
            "hydrogen. Chlorine has the sign delta minus and hydrogen delta plus, and an arrow of 1.08 debye points from "
            "chlorine to hydrogen. On the right two charges, minus q and plus q, at the distance d, and an arrow q d from "
            "minus to plus.")
def bond_arrow(a, b):
    for c in (a, b):
        c.view(-1.35, 2.35, -1.75, 1.45)
    a.polygon(egg(0, 1.275, 1.05, 0.62), fill=tint("accent", 0.84), color="accent", width=0.8)
    a.polygon(egg(0, 1.0, 0.7, 0.3), fill=tint("accent", 0.66), color=None)
    for x, name, sign in ((0, "Cl", r"\delta^-"), (1.275, "H", r"\delta^+")):
        a.point((x, 0), r=2.2)
        a.text((x, 0), name, pos="below", gap=4)
        a.label((x, 1.05 if x == 0 else 0.62), sign, pos="above", gap=3)
    a.arrow((0.1, -1.3), (1.175, -1.3), color="accent", width=2.0)
    a.text((1.25, -1.3), "1.08 D", pos="right", color="accent", gap=3)
    a.caption = "hydrogen chloride"
    for x, sign, name in ((0, "-", "-q"), (1.275, "+", "+q")):
        b.circle((x, 0), 0.26, fill="white", width=1.0)
        b.label((x, 0), sign, pos="center")
        b.label((x, 0.26), name, pos="above", gap=3)
    b.path([(0.26, 0), (1.015, 0)], color="muted", width=0.8, dash="dotted")
    b.path([(0, -0.72), (1.275, -0.72)], color="ink", width=0.8, arrow="<->")
    b.label((0.64, -0.72), "d", pos="above", gap=2)
    b.arrow((0, -1.3), (1.275, -1.3), color="accent", width=2.0)
    b.label((1.33, -1.3), r"\mu = q\,d", pos="right", color="accent", gap=3)
    b.caption = "two charges in its place"
