"""A1, Chapter 3, fig:std-three-views. The phthalate as crystals, as layers of ions, and as symbols."""

import numpy as np
from _a1_03 import STRUT, page

from chb.figlib import FULL, figure, molecules, style

COLOURS = "real"
MOL = molecules.structure("structures/hydrogen-phthalate.yaml")
assert MOL.formula == "C8H5O4"


def crystal(c, x, y, k, turn):
    """A clear crystal, a flat block seen from above and from the side."""
    a = np.radians(turn)
    at = lambda p, q: (x + k * (p * np.cos(a) - q * np.sin(a)), y + k * (p * np.sin(a) + q * np.cos(a)))
    six = [(-1, -0.35), (-0.65, -0.62), (0.75, -0.62), (1, -0.3), (0.7, 0.35), (-0.75, 0.35)]
    c.polygon([at(p, q) for p, q in six], fill="#F3F8FA", color="#8AA2AE", width=0.8)
    c.path([at(-1, -0.35), at(0.72, -0.3), at(1, -0.3)], color="#8AA2AE", width=0.5)
    c.path([at(0.72, -0.3), at(0.75, -0.62)], color="#8AA2AE", width=0.5)
    c.path([at(-0.55, 0.15), at(0.1, 0.18)], color="#C9DAE2", width=1.4)


@figure("a1-03-three-views-phthalate", size=(FULL, 2.55), aspect="auto", kind="three-views",
        alt="Three views. What you see: clear and white crystals. What the particles do: flat layers of potassium ions, and between them double layers of flat hydrogen "
            "phthalate ions. What the symbols say: the skeleton of the ion with its acid group, and one hydroxide ion that takes the proton and gives water.")
def views(c):
    page(c, FULL, 2.55)
    y0, y1 = 0.72, 5.75
    for a, b, head, foot in ((0.1, 3.9, "What you see", "crystals without colour"), (4.1, 7.9, "What the particles do", "layers of ions"),
                             (8.1, 13.36, "What the symbols say", "one proton for one hydroxide")):
        c.path([(a, y0), (b, y0), (b, y1), (a, y1)], color="light", width=style.AXIS, closed=True, layer=0)
        c.text(((a + b) / 2, 6.1), STRUT + head)
        c.text(((a + b) / 2, 0.35), STRUT + foot, color="mutedtext")
    c.polygon([(0.13, 0.75), (3.87, 0.75), (3.87, 5.72), (0.13, 5.72)], fill="#5E7382", color=None)
    for x, y, k, t in ((1.05, 1.45, 0.62, 12), (2.6, 1.35, 0.7, -8), (1.75, 2.45, 0.75, 31), (3.15, 2.5, 0.5, -52), (0.95, 3.5, 0.6, -25), (2.45, 3.55, 0.8, 8),
                       (1.4, 4.75, 0.7, 18), (3.0, 4.85, 0.6, -33)):
        crystal(c, x, y, k, t)
    for j, y in enumerate((1.05, 3.24, 5.43)):
        for i in range(7):
            c.circle((4.5 + 0.5 * i, y), 0.19, n=26, fill="#B48AD6", color="#4C2A69", width=0.6)
            if i == 6 - 3 * (j % 2):
                c.text((4.5 + 0.5 * i, y), "$\\scriptstyle\\mathrm{K}$")
    for base in (1.05, 3.24):
        for row, lean in ((0.62, 1), (1.57, -1)):
            for i in range(6):
                x, y = 4.75 + 0.5 * i, base + row
                a = np.radians(90 - 14 * lean)
                u, v = 0.26 * np.cos(a), 0.26 * np.sin(a)
                c.segment((x - u, y - v), (x + u, y + v), color="#3F3F46", width=4.2)
                e = 1 if lean == -1 else -1
                c.circle((x + 1.35 * e * u, y + 1.35 * e * v), 0.085, n=16, fill="#D62828", color="#7F1D1D", width=0.4)
                c.circle((x + 1.35 * e * u + 0.13, y + 1.35 * e * v), 0.085, n=16, fill="#D62828", color="#7F1D1D", width=0.4)
    xy, bond = np.asarray(MOL.xy, float), 0.62
    middle = (xy.min(0) + xy.max(0)) / 2
    d = molecules.skeletal(c, MOL, at=np.array([10.73, 4.1]) - bond * (middle - xy[0]), bond=bond)
    p = d.at[0]
    c.circle((p[0] + 0.1, p[1]), 0.36, n=40, color="#1D4ED8", width=1.4)
    c.text((8.3, 2.05), "$\\mathrm{HC_8H_4O_4^{\\,-} + OH^-}$", pos="right")
    c.text((8.3, 1.3), "$\\longrightarrow\\ \\mathrm{C_8H_4O_4^{\\,2-} + H_2O}$", pos="right")
