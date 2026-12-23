"""A1, Chapter 3, fig:std-heavy. The part of a weighing that is in doubt, against the mass that is needed for 2.5 mmol of protons or hydroxide."""

import numpy as np
from _a1_03 import SALT, STRUT, WRONG, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

DOUBT, N = 0.15, 2.5                     # mg and mmol
MASS = {"sodium hydroxide": N * 39.997, "sodium carbonate": N * 105.99 / 2, "TRIS": N * 121.14, "benzoic acid": N * 122.12, "borax": N * 381.37 / 2,
        "phthalate": N * 204.22, "potassium hydrogen iodate": N * 389.91}
assert [round(100 * DOUBT / MASS[k], 2) for k in ("sodium hydroxide", "sodium carbonate", "phthalate")] == [0.15, 0.11, 0.03]


@figure("a1-03-heavy-is-good", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="A curve that falls from left to right. For 2.5 mmol one needs 100 mg of sodium hydroxide with 0.15 percent of doubt, 133 mg of sodium carbonate with 0.11 percent, "
            "about 305 mg of TRIS or benzoic acid with 0.05 percent, 511 mg of phthalate with 0.03 percent and 975 mg of potassium hydrogen iodate with 0.015 percent.")
def heavy(c):
    page(c, FULL, 2.45)
    f = ph.Frame(c, (0, 1050), (0, 0.18), box=(1.35, 1.1, 12.9, 5.7))
    f.axes("", "", "", "", xticks=(0, 200, 400, 600, 800, 1000), yticks=(0, 0.05, 0.10, 0.15), grid=True)
    m = np.linspace(87, 1045, 200)
    c.curve(f.pts(m, 100 * DOUBT / m), color="muted", width=1.2)
    for name, x in MASS.items():
        p = f(x, 100 * DOUBT / x)
        ink = WRONG if name == "sodium hydroxide" else SALT if name == "phthalate" else "ink"
        if name != "TRIS":
            c.circle(p, 0.09, n=24, fill=ink, color=ink)
        if name == "borax":
            c.text((p[0] - 0.05, p[1] - 0.12), STRUT + name, pos="below left")
        elif name != "TRIS":
            c.text((p[0] + 0.1, p[1] + 0.08), STRUT + ("TRIS, benzoic acid" if name == "benzoic acid" else name),
                   pos="above" if name == "potassium hydrogen iodate" else "above right", color=ink)
    c.text((1.5, 5.98), STRUT + "doubt, \\%", pos="right", color="mutedtext")
    c.text((12.9, 0.3), STRUT + "mass for 2.5 mmol, mg", pos="left", color="mutedtext")
