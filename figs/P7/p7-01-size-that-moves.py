"""P7, Chapter 1, fig:mob-size-that-moves. The radius in a crystal and the radius from the drag."""

import math

from _p7 import STRUT, page, tint
from _p7_01 import names
from _p7_numbers import MOLAR, F, E_CHARGE

from chb.figlib import figure
from chb.figlib import physics as ph

CRYSTAL = {"Li": 76, "Na": 102, "K": 138}            # pm, refs/wikipediaionicradius2026
LAMBDA = {"Li": 38.6, "Na": MOLAR["Na+"], "K": MOLAR["K+"]}
DRAG = {k: 1e12 * E_CHARGE / (6 * math.pi * 0.890e-3 * v * 1e-4 / F) for k, v in LAMBDA.items()}
assert round(DRAG["Na"]) == 181 and round(DRAG["K"]) == 124 and abs(DRAG["Li"] - 239) < 1


@figure("p7-01-size-that-moves", size=(5.05, 2.4), kind="graph",
        alt="Pairs of bars for lithium, sodium and potassium. The radius in a crystal grows: 76, 102 and 138 picometres. The "
            "radius from the drag in water falls: 239, 181 and 124 picometres.")
def sizes(c):
    page(c, 5.05, 2.4)
    f = ph.Frame(c, (0, 3), (0, 275), box=(1.3, 0.9, 8.4, 5.2))
    f.axes("", "", "", "", xticks=(), yticks=(0, 50, 100, 150, 200, 250), over=0.15)
    names(c, f, "", "radius in pm", up=0.2)
    blue, brown = "#1D4ED8", "#B45309"
    for j, name in enumerate(CRYSTAL):
        for dx, v, col, k in ((0.2, CRYSTAL[name], blue, 0.8), (0.5, DRAG[name], brown, 0.55)):
            p, q = f(j + dx, 0), f(j + dx + 0.28, v)
            c.path([(p[0], p[1]), (q[0], p[1]), (q[0], q[1]), (p[0], q[1])], closed=True, color=col, width=0.9, fill=tint(col, k))
            c.text(((p[0] + q[0]) / 2, q[1]), STRUT + f"{v:.0f}", pos="above", gap=0)
        c.label(f(j + 0.49, 0), r"\mathrm{" + name + "^+}", pos="below", gap=5)
    for y, col, k, words in ((3.9, blue, 0.8, "in a crystal"), (3.2, brown, 0.55, "by the drag")):
        c.path([(9.0, y - 0.15), (9.35, y - 0.15), (9.35, y + 0.15), (9.0, y + 0.15)], closed=True, color=col, width=0.9, fill=tint(col, k))
        c.text((9.5, y), STRUT + words, pos="right", gap=0)
