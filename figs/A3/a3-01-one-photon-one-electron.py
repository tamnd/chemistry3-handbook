"""A3, Chapter 1, fig:ins-photon-electron. A photodiode in three moments. The electron is a full dot and the hole an open ring."""

import math

from _a3 import ANALYTE, STRUT, page
from _a3_01 import BODY, panel
from chb.figlib import FULL, figure

INK = "#A16207"


def crystal(c, x0, y0, skip=None):
    """Four rows of six atoms with their bonds."""
    s = 0.62
    for i in range(6):
        for j in range(4):
            x, y = x0 + s * i, y0 + s * j
            if i < 5:
                c.segment((x, y), (x + s, y), color="#9CA3AF", width=1.0)
            if j < 3:
                c.segment((x, y), (x, y + s), color="#9CA3AF", width=1.0)
    for i in range(6):
        for j in range(4):
            c.circle((x0 + s * i, y0 + s * j), 0.12, n=20, fill="#E5E7EB", color=BODY, width=0.7)


def wave(c, x0, y0, x1, y1):
    """A photon: a short wave with a head."""
    d = math.hypot(x1 - x0, y1 - y0)
    u, n = ((x1 - x0) / d, (y1 - y0) / d), (-(y1 - y0) / d, (x1 - x0) / d)
    m = d - 0.3
    pts = [(x0 + s * u[0] + 0.1 * math.sin(2 * math.pi * s / 0.3) * n[0], y0 + s * u[1] + 0.1 * math.sin(2 * math.pi * s / 0.3) * n[1])
           for s in (m * k / 80 for k in range(81))]
    c.path(pts, color=INK, width=1.3)
    c.arrow((x0 + (m - 0.02) * u[0], y0 + (m - 0.02) * u[1]), (x1, y1), color=INK, width=1.3)


@figure("a3-01-one-photon-one-electron", size=(FULL, 2.45), kind="particles",
        alt="Three pictures of a crystal with four rows of atoms, joined by a wire outside. One: a photon arrives at a bond. Two: the bond has an open ring, a "
            "hole, and beside it a full blue dot, an electron. Three: the electron is at the right side, the hole at the left side, and an arrow in the wire shows a charge that goes round.")
def moments(c):
    page(c, FULL, 2.45)
    heads = (("1", "a photon arrives"), ("2", "an electron and a hole"), ("3", "the field parts them"))
    for k, (number, words) in enumerate(heads):
        a = 0.1 + 4.5 * k
        panel(c, a, a + 4.26, 0.8, 5.55, number, words)
        x0, y0 = a + 0.58, 2.95
        c.rounded_rect(a + 0.28, y0 - 0.32, a + 3.98, y0 + 2.18, 0.12, fill="#F7F8FA", color=BODY, width=1.0)
        crystal(c, x0, y0)
        c.path([(a + 0.28, 3.3), (a + 0.14, 3.3), (a + 0.14, 1.45), (a + 1.75, 1.45)], color=BODY, width=1.2)
        c.path([(a + 3.98, 3.3), (a + 4.12, 3.3), (a + 4.12, 1.45), (a + 2.51, 1.45)], color=BODY, width=1.2)
        c.circle((a + 2.13, 1.45), 0.38, fill="white", color=BODY, width=1.2)
        c.text((a + 2.13, 1.45), STRUT + "A")
        bond = (x0 + 2.5 * 0.62, y0 + 2 * 0.62)
        if k == 0:
            wave(c, a + 1.0, 5.35, bond[0] - 0.05, bond[1] + 0.08)
        if k == 1:
            c.circle(bond, 0.12, n=20, fill="white", color="#BE123C", width=1.4)
            c.circle((bond[0] + 0.33, bond[1] + 0.33), 0.12, n=20, fill=ANALYTE, color=ANALYTE, width=0.6)
        if k == 2:
            c.circle((x0 + 0.31, bond[1]), 0.12, n=20, fill="white", color="#BE123C", width=1.4)
            c.arrow((x0 + 1.3, bond[1] + 0.31), (x0 + 0.5, bond[1] + 0.31), color="#BE123C", width=1.1)
            c.circle((x0 + 4.5 * 0.62, bond[1]), 0.12, n=20, fill=ANALYTE, color=ANALYTE, width=0.6)
            c.arrow((x0 + 1.8, bond[1] + 0.31), (x0 + 2.6, bond[1] + 0.31), color=ANALYTE, width=1.1)
            c.arrow((a + 3.7, 1.15), (a + 2.75, 1.15), color=ANALYTE, width=1.2)
