"""P1, Chapter 9, fig:bon-where-the-cloud-goes. The cloud of a hydrogen molecule less the clouds of two single atoms."""

import numpy as np
from _p1_09 import PULL, PUSH, table, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

HALF = 74.14 / 2                                # pm
_rows = table("h2-cloud", "h2-cloud")
Z = sorted({r["z_pm"] for r in _rows})
X = sorted({r["x_pm"] for r in _rows})
CHANGE = np.array([r["change_e_per_nm3"] for r in _rows]).reshape(len(X), len(Z))
LEVELS = ((20, 80, 240, 600), (-10, -20, -40))     # electrons in a cubic nanometre


def change(z, x):
    """The change at a point of the cut, between the points of the grid on straight lines."""
    z, x = np.clip(z, Z[0], Z[-1] - 1e-9), min(abs(x), X[-1] - 1e-9)
    i, j = int((x - X[0]) // (X[1] - X[0])), int((z - Z[0]) // (Z[1] - Z[0]))
    p, q = (x - X[i]) / (X[1] - X[0]), (z - Z[j]) / (Z[1] - Z[0])
    return float((1 - p) * ((1 - q) * CHANGE[i, j] + q * CHANGE[i, j + 1])
                 + p * ((1 - q) * CHANGE[i + 1, j] + q * CHANGE[i + 1, j + 1]))


@figure("p1-09-where-the-cloud-goes", size=(FULL, 2.7), panels=2, share=False, kind="orbital",
        alt="Left, a cut through the two nuclei of a hydrogen molecule. Solid lines around the middle show where the "
            "molecule has more electron than two single atoms, and dashed lines behind the two nuclei show where it has "
            "less. Right, the change along the line through the nuclei: it is above zero from one nucleus to the "
            "other, about 750 electrons in a cubic nanometre, and below zero behind them.")
def where_the_cloud_goes(a, b):
    for levels, colour, dash in ((LEVELS[0], PULL, "solid"), (LEVELS[1], PUSH, "dashed")):
        for level in levels:
            for line in ph.contour(change, (-215, 215, -150, 150), level, 150):
                if level == levels[0]:
                    a.polygon(line, fill=tint(colour, 0.9), color="none", width=0)
                a.path(line, color=colour, width=0.9, dash=dash)
    for s in (-1, 1):
        a.point((s * HALF, 0), r=2.0)
    a.text((0, 95), "more", color=PULL)
    for s in (-1, 1):
        a.text((s * 165, 112), "less", color=PUSH)
    a.caption = "a cut through both nuclei"
    b.aspect = "auto"
    f = ph.Frame(b, (-200, 200), (-200, 800))
    f.axes("z", "", "pm", "", xticks=(-200, -100, 0, 100, 200), yticks=(-200, 0, 200, 400, 600, 800), grid=False, over=(15, 40))
    zs = [z for z in Z if -200 <= z <= 200]
    ys = [change(z, 0) for z in zs]
    b.path([(-200, 0), (200, 0)], color="muted", width=0.6)
    f.curve((zs, ys))
    for s in (-1, 1):
        b.point(f(s * HALF, 0), r=2.0)
    b.text(f(-200, 800) + (0, 40), "electrons in 1 cubic nm", pos="above", gap=1)
    b.caption = "along the line through the nuclei"
