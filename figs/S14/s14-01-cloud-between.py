"""S14, Chapter 1, fig:tie-cloud-between. Where the molecule H2 has more electron than two single atoms, and where less."""

import numpy as np
from _s14_01 import MARK, PLUS, PUSH, page, read, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

HALF = 74.144 / 2
_rows = read("P1/h2-cloud/extract/h2-cloud.csv")
Z, X = sorted({r["z_pm"] for r in _rows}), sorted({r["x_pm"] for r in _rows})
MORE = np.array([r["change_e_per_nm3"] for r in _rows]).reshape(len(X), len(Z))
# All that moved from the pale places to the dark ones: about one quarter of an electron, of the two.
_edge = np.concatenate([[0], (np.array(X[1:]) + np.array(X[:-1])) / 2, [X[-1]]])
MOVED = float((np.pi * np.diff(_edge ** 2)[:, None] * np.clip(MORE, 0, None)).sum() * (Z[1] - Z[0]) * 1e-9)
assert round(MOVED, 2) == 0.25


def change(z, x):
    z, x = np.clip(z, Z[0], Z[-1] - 1e-9), min(abs(x), X[-1] - 1e-9)
    i, j = int((x - X[0]) // (X[1] - X[0])), int((z - Z[0]) // (Z[1] - Z[0]))
    p, q = (x - X[i]) / (X[1] - X[0]), (z - Z[j]) / (Z[1] - Z[0])
    return float((1 - p) * ((1 - q) * MORE[i, j] + q * MORE[i, j + 1]) + p * ((1 - q) * MORE[i + 1, j] + q * MORE[i + 1, j + 1]))


@figure("s14-01-cloud-between", size=(WIDE, 2.5), kind="orbital",
        alt="A cut through the two nuclei of a hydrogen molecule. Around and between the nuclei the cloud is denser than in two single atoms, and "
            "the shade gets darker to the middle. Behind each nucleus, on the outer side, the cloud is thinner.")
def cloud_between(c):
    page(c, WIDE, 2.5)
    x0, y0, k = 5.4, 3.6, 0.0205

    def at(line):
        return [(x0 + k * z, y0 + k * x) for z, x in line]

    for level, colour, shade, dash in ((-10, PUSH, 0.9, "dashed"), (-40, PUSH, 0.78, "dashed"), (20, MARK, 0.86, "solid"), (80, MARK, 0.72, "solid"),
                                       (240, MARK, 0.56, "solid"), (600, MARK, 0.36, "solid")):
        for line in ph.contour(change, (-215, 215, -125, 125), level, 150):
            c.polygon(at(line), fill=tint(colour, shade), color="none", width=0)
            c.path(at(line), color=colour, width=0.7, dash=dash)
    for s in (-1, 1):
        p = (x0 + s * k * HALF, y0)
        c.circle(p, 0.13, color="white", fill=PLUS, width=0.6)
        c.text((x0 + s * 4.1, y0 + 1.6), "less", color=PUSH, pos="center")
    c.text((x0, 0.45), "more cloud between the nuclei", color=MARK, pos="center")
    c.segment((x0, 0.7), (x0, y0 - 0.35), color=MARK, width=0.6)
    c.segment((0.3, 1.3), (0.3 + 100 * k, 1.3), color="ink", width=1.8)
    c.label((0.3 + 50 * k, 1.3), r"100\ \mathrm{pm}", pos="below")
