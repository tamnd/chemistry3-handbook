"""E1, Chapter 4, fig:sun-three-views. Zinc oxide by eye, as ions in a layer, and as a formula."""

import math

from _e1_04 import tint

from chb.figlib import BACK, FULL, MAIN, figure
from chb.figlib import chem as ch

ZINC, OXYGEN = "#475569", "#BE123C"


@figure("e1-04-grain-in-three-views", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of zinc oxide. What you see: a white powder in a dish. What the particles do: grey zinc ions and red oxide ions take turns in a net of six-sided rings. "
            "What the symbols say: ZnO, from Zn2+ and O2-.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9)
    see.path([(1.2, 3.6), (2.0, 2.2), (8.0, 2.2), (8.8, 3.6)], color="ink", width=1.6)
    heap = [(1.7, 3.55)] + [(5 + 3.3 * math.sin(math.radians(a)), 3.55 + 2.6 * math.cos(math.radians(a)) ** 1.4) for a in range(-88, 89, 8)] + [(8.3, 3.55)]
    see.path(heap, closed=True, color="muted", width=0.9, fill="#FBFBF7")
    see.path([(1.2, 3.6), (8.8, 3.6)], color="ink", width=1.0)
    see.text((5, 7.6), "a white powder")
    s, seen = 1.25, {}
    for i in range(-1, 5):
        for j in range(-1, 5):
            ox, oy = 1.1 + s * math.sqrt(3) * (i + 0.5 * (j % 2)), 1.0 + 1.5 * s * j
            seen[(round(ox, 3), round(oy, 3))] = "Zn"
            seen[(round(ox, 3), round(oy + s, 3))] = "O"
    pts = [(p, e) for p, e in seen.items() if 0.6 < p[0] < 9.4 and 0.6 < p[1] < 8.4]
    for p, e in pts:
        for q, g in pts:
            if e != g and math.dist(p, q) < 1.05 * s:
                do.segment(p, q, color="muted", width=1.0, layer=BACK)
    for p, e in pts:
        do.circle(p, 0.36 if e == "Zn" else 0.5, color=ZINC if e == "Zn" else OXYGEN, width=0.9, fill=tint(ZINC if e == "Zn" else OXYGEN, 0.45 if e == "Zn" else 0.7), layer=MAIN)
    symbols.label((5, 6.6), r"\mathrm{ZnO}", pos="center", size="large")
    symbols.text((5, 5.5), "zinc oxide", size="footnotesize")
    symbols.label((5, 3.9), r"\mathrm{Zn^{2+}\;\;O^{2-}}", pos="center")
    symbols.text((5, 2.6), "one for one,", size="footnotesize")
    symbols.text((5, 1.8), "in the whole grain", size="footnotesize")
