"""A1, Chapter 1, fig:qst-three-views. Maize with one bad kernel, the crowd inside it, and the molecule of aflatoxin B1."""

import numpy as np
from _a1_01 import EDGE, STRUT, page, places

from chb.figlib import FULL, figure, molecules, style

COLOURS = "real"
MOL = molecules.structure("structures/aflatoxin-b1.yaml")
assert MOL.formula == "C17H12O6"
STARCH, WATER, OIL, POISON = "#E9DDC0", "#A9CDE6", "#E3C04B", "#5B21B6"


def kernel(c, x, y, turn, k=0.36, fill="#F0C23C", spot=False):
    """A kernel of maize: a rounded wedge with its pale tip."""
    t = np.linspace(0, 2 * np.pi, 40)
    u, v = 0.8 * np.sin(t) * (1 + 0.28 * np.cos(t)), np.cos(t)
    a = np.radians(turn)

    def at(p, q):
        return x + k * (p * np.cos(a) - q * np.sin(a)), y + k * (p * np.sin(a) + q * np.cos(a))

    c.polygon([at(p, q) for p, q in zip(u, v, strict=True)], fill=fill, color=EDGE, width=0.7)
    c.polygon([at(0.3 * p, 0.3 * q - 0.45) for p, q in zip(u, v, strict=True)], fill="#FBF1CF", color=None)
    if spot:
        for p, q, r in ((0.1, 0.3, 0.33), (-0.3, 0.05, 0.22), (0.35, -0.05, 0.2)):
            c.circle(at(p, q), k * r, n=20, fill="#7C8A4A", color="#4B5320", width=0.4)


@figure("a1-01-three-views-one-kernel", size=(FULL, 2.55), aspect="auto", kind="three-views",
        alt="Three views. What you see: yellow kernels of maize, one with a grey-green spot of mould. What the particles do: a crowd of starch, water and "
            "oil, and among them two violet molecules of the poison. What the symbols say: the skeleton of aflatoxin B1, C17H12O6, with five rings in a row.")
def views(c):
    page(c, FULL, 2.55)
    y0, y1 = 0.72, 5.75
    for a, b, head, foot in ((0.1, 3.9, "What you see", "one bad kernel"), (4.1, 7.9, "What the particles do", "a poison in a crowd"),
                             (8.1, 13.36, "What the symbols say", r"aflatoxin B1, $\mathrm{C_{17}H_{12}O_6}$")):
        c.path([(a, y0), (b, y0), (b, y1), (a, y1)], color="light", width=style.AXIS, closed=True, layer=0)
        c.text(((a + b) / 2, 6.1), STRUT + head)
        c.text(((a + b) / 2, 0.35), STRUT + foot, color="mutedtext")
    rng = np.random.default_rng(5)
    spots = places(21, lambda x, y: True, (0.55, 1.2, 3.45, 5.3), 0.68, 11)
    bad = min(range(len(spots)), key=lambda i: np.hypot(spots[i][0] - 2.0, spots[i][1] - 3.3))
    for i, (x, y) in enumerate(spots):
        kernel(c, x, y, rng.uniform(0, 360), spot=i == bad)
    crowd = places(62, lambda x, y: True, (4.35, 0.98, 7.65, 5.5), 0.44, 3)
    kinds = [STARCH] * 41 + [WATER] * 12 + [OIL] * 7 + [POISON] * 2
    rng.shuffle(kinds)
    for (x, y), k in zip(crowd, kinds, strict=True):
        if k == STARCH:
            c.polygon([(x + 0.19 * np.cos(t), y + 0.19 * np.sin(t)) for t in np.radians(range(30, 390, 60))], fill=k, color="#8A7A4E", width=0.5)
        elif k == POISON:
            c.polygon([(x + 0.23 * np.cos(t), y + 0.23 * np.sin(t)) for t in np.radians((90, 210, 330))], fill=k, color="#2E1065", width=0.8)
        elif k == OIL:
            c.path([(x - 0.18, y - 0.08), (x - 0.06, y + 0.08), (x + 0.06, y - 0.08), (x + 0.18, y + 0.08)], color="#8A6A00", width=2.6)
        else:
            c.circle((x, y), 0.1, n=20, fill=k, color="#3B6E91", width=0.5)
    xy, bond = np.asarray(MOL.xy, float), 0.62
    middle = (xy.min(0) + xy.max(0)) / 2
    molecules.skeletal(c, MOL, at=np.array([10.73, 3.2]) - bond * (middle - xy[0]), bond=bond)
