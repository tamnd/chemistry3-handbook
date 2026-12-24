"""B1, Chapter 4, fig:pep-check-turns. A piece of a chain with five bonds that have a letter."""

import numpy as np
from _b1 import page
from _b1_04 import paper
from chb.figlib import WIDE, figure


@figure("b1-04-check-which-turns", size=(WIDE, 2.2), kind="structure",
        alt="A piece of a chain of two residues. Bond a goes from the first N to the alpha carbon, b from the alpha carbon to the C with the oxygen, c from this C "
            "to the next N, d from this N to the second alpha carbon, and e from the second alpha carbon to its side chain CH3.")
def draw(c):
    page(c, WIDE, 2.2)
    b = 1.35
    p = paper(c, ["", "Ala"], 1.9, 2.3, b=b, up=False, side=1.0, ends=False, colour="ink", thick=1.5)
    x, y = p[1, "A"]
    c.segment((x, y), (x, y + 0.75), color="ink", width=1.1)
    c.label((x, y + 0.92), r"\mathrm{H}", pos="center")
    for q, s in ((p[1, "N"], -1), (p[2, "C"], 1)):
        d = np.array([s * 0.62 * b * 0.866, (0.62 if s < 0 else -0.62) * b / 2 * (1 if s < 0 else -1)])
        a = np.array(q) + d * (0.2 if s < 0 else 0)
        c.segment(a, np.array(q) + d, color="muted", width=1.5, dash="dashed")
    side = (p[2, "A"][0], p[2, "A"][1] - 1.0)
    for k, (i, j) in {"a": (p[1, "N"], p[1, "A"]), "b": (p[1, "A"], p[1, "C"]), "c": (p[1, "C"], p[2, "N"]), "d": (p[2, "N"], p[2, "A"]),
                      "e": (p[2, "A"], side)}.items():
        i, j = np.array(i), np.array(j)
        u = (j - i) / np.linalg.norm(j - i)
        n = np.array([-u[1], u[0]]) * (1 if k != "e" else -1)
        m = (i + j) / 2 + 0.34 * n
        c.circle(m, 0.2, n=36, fill="#EDE9FE", color=None)
        c.label(m, rf"\mathit{{{k}}}", pos="center")
