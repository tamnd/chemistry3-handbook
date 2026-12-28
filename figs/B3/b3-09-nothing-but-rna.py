"""B3, Chapter 9, fig:rbs-nothing-but-rna. Who stands near the new bond, counted in the entry 4Y4P."""

import math
import random

from _b3 import EDGE, PROTEIN, RNA, page, tint
from _b3_01 import lines, plot, words
from _b3_09 import SHELLS
from chb.figlib import FULL, figure


@figure("b3-09-nothing-but-rna", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Left a disc with rings around the place of the new bond. Near the middle all dots are RNA, and proteins come in only farther out. Right the share of protein atoms in shells of 5 ångström: about one percent near the bond, and a third far away.")
def near(c):
    page(c, FULL, 3.1)
    x, y, s = 3.35, 3.75, 0.098                                     # 1 ångström is 0.98 mm
    dice = random.Random(9)
    for r in (30, 20, 10):
        c.circle((x, y), r * s, fill=tint(EDGE, 0.94 if r > 20 else 0.97), color=tint(EDGE, 0.5), width=0.8, dash="dashed" if r == 20 else "solid")
    for a, rna, protein in SHELLS[:6]:
        for many, ink in ((rna, RNA), (protein, PROTEIN)):
            for _ in range(round(many / 8)):
                r, w = math.sqrt(dice.uniform(a * a, (a + 5) ** 2)), dice.uniform(0, 2 * math.pi)
                c.circle((x + r * s * math.cos(w), y + r * s * math.sin(w)), 0.055, fill=ink, color=None)
    c.circle((x, y), 0.17, fill="#FBBF24", color="#92400E", width=1.0)
    for r in (10, 20, 30):
        c.rounded_rect(x - 0.36, y - r * s - 0.42, x + 0.36, y - r * s - 0.02, 0.05, fill="white", color=None)
        words(c, x, y - r * s - 0.22, f"{r} \u00c5")
    lines(c, 0.1, 7.55, ["one dot for 8 atoms;", "yellow: the new bond"], "right", "mutedtext")
    at = plot(c, 8.1, 1.4, 5.1, 4.9, (0, 80), (0, 40), (0, 20, 40, 60, 80), (0, 10, 20, 30, 40), "distance from the bond (\u00c5)", "protein atoms, in \\% of all")
    for a, rna, protein in SHELLS:
        p, q = at(a, 0), at(a + 5, 100 * protein / (rna + protein))
        c.polygon([(p[0] + 0.03, p[1]), (q[0] - 0.03, p[1]), (q[0] - 0.03, q[1]), (p[0] + 0.03, q[1])], fill=tint(PROTEIN, 0.35), color=None)
    u = at(0, 32)
    c.segment(u, (u[0] + 5.1, u[1]), color=PROTEIN, width=1.0, dash="dashed")
    words(c, u[0] + 0.12, u[1] + 0.27, "32 \\% of the whole mass", "right", PROTEIN)
