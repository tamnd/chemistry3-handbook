"""O1, Chapter 3, fig:whe-close-in. The 2s and the 2p orbital near the nucleus, in a model like hydrogen, and three shares of s.

The orbitals are those of hydrogen for a nucleus with 3.25 charges, the pull that an outer electron of carbon feels by the rules of Slater."""

import numpy as np
from _o1_03 import page, tint, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

Z, BOHR = 3.25, 0.529177
R = np.linspace(0, 6, 60001)
X = Z * R
S = (Z ** 1.5 / (2 * 2 ** 0.5) * (2 - X) * np.exp(-X / 2) * R) ** 2 / BOHR          # chance for each angstrom
P = (Z ** 1.5 / (2 * 6 ** 0.5) * X * np.exp(-X / 2) * R) ** 2 / BOHR
STEP = (R[1] - R[0]) * BOHR
NEAR = R * BOHR <= 0.15
assert abs(P.sum() * STEP - 1) < 0.01 and abs(S.sum() * STEP - 1) < 0.02
assert abs(100 * S[NEAR].sum() * STEP - 3.1) < 0.1 and abs(100 * P[NEAR].sum() * STEP - 0.26) < 0.02
CS, CP = "accent", "#B45309"


@figure("o1-03-orbital-close-in", size=(FULL, 2.6), kind="orbital",
        alt="On the left two curves against the distance from a carbon nucleus. The curve of the s orbital has a small hill near 0.1 angstrom, falls to zero and has "
            "a large hill near 0.9. The curve of the p orbital starts flat and has one hill near 0.65. On the right three round charts: the share of s is one "
            "half for the pair of ethyne, one third for ethene and one quarter for methane.")
def close_in(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0, 2.0), (0, 1.7), box=(0.6, 1.2, 7.4, 6.0))
    f.axes(x="", y="", xticks=[0, 0.5, 1, 1.5, 2], yticks=[])
    k = R * BOHR <= 2.0
    c.polygon([f(0, 0), f(0.15, 0), f(0.15, 1.45), f(0, 1.45)], fill=tint("#0F6868", 0.88), color=None)
    for y, col in ((P, CP), (S, CS)):
        c.polyline([f(a, b) for a, b in zip((R * BOHR)[k][::120], y[k][::120], strict=True)], color=col, width=1.6)
    words(c, *f(0.72, 1.3), "p", CP)
    words(c, *f(1.3, 0.83), "s", CS)
    words(c, *f(0.03, 1.56), "s has a small hill here", CS, "right")
    c.path([f(0.12, 1.45), f(0.12, 0.45)], color=CS, width=0.8, arrow="->")
    words(c, 4.0, 0.35, "distance from the nucleus in Å", "mutedtext")
    words(c, 0.6, 6.3, "chance", "mutedtext", "right")
    for y, name, share, part in ((5.1, "ethyne", 1 / 2, "one half"), (3.3, "ethene", 1 / 3, "one third"), (1.5, "methane", 1 / 4, "one quarter")):
        m, r = np.array([9.0, y]), 0.62
        c.circle(m, r, n=60, fill=tint("#B45309", 0.7), color="ink", width=0.8)
        t = np.linspace(np.pi / 2, np.pi / 2 - 2 * np.pi * share, 40)
        c.polygon([m, *(m + r * np.stack([np.cos(t), np.sin(t)], axis=1))], fill=tint("#0F6868", 0.35), color="ink", width=0.6)
        words(c, 9.95, y + 0.24, name, "ink", "right")
        words(c, 9.95, y - 0.28, part + " is s", CS, "right")
