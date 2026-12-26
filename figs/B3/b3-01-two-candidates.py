"""B3, Chapter 1, fig:tfp-two-candidates. A piece of protein and a piece of DNA, each with a backbone that repeats and parts that differ."""

import itertools

from _b3 import DNA, EDGE, GREY, PROTEIN, page, tint
from _b3_01 import panel, words
from _b3_strand import strand
from chb.figlib import FULL, figure


@figure("b3-01-two-candidates", size=(FULL, 3.0), aspect="auto", kind="structure",
        alt="Above a piece of protein: nitrogen, carbon and a carbon with a double bond to oxygen again and again, and on every third atom a side chain in another colour. Below a piece of DNA: sugar and phosphate again and again, and on every sugar one of four bases.")
def two_candidates(c):
    page(c, FULL, 3.0)
    panel(c, 0.1, 4.0, 13.4, 7.5, PROTEIN, 0.96)
    panel(c, 0.1, 0.15, 13.4, 3.8, DNA, 0.96)
    words(c, 0.4, 7.1, "protein: one of twenty side chains on each unit", "right")
    words(c, 0.4, 3.4, "DNA: one of four bases on each unit", "right")
    atoms, step = [], 0.72
    for k in range(5):
        atoms += [("N", k), ("C", k), ("CO", k)]
    place = [(1.35 + step * j, 5.05 + (0.36 if j % 2 else 0)) for j in range(len(atoms))]
    ends = [(place[0][0] - step, place[0][1] + 0.36), *place, (place[-1][0] + step, place[-1][1] + 0.36)]
    for p, q in itertools.pairwise(ends):
        c.segment(p, q, color=EDGE, width=1.3)
    inks = ("#B45309", "#1D4ED8", "#4D7C0F", "#86198F", "#BE123C")
    for j, (name, k) in enumerate(atoms):
        x, y = place[j]
        up = 1 if j % 2 else -1
        if name == "C":
            c.segment((x, y), (x, y + 0.62 * up), color=EDGE, width=1.3)
            c.circle((x, y + 0.88 * up if up > 0 else y - 0.75), 0.27, fill=tint(inks[k], 0.45), color=inks[k], width=1.0)
            words(c, x, y + 0.88 * up if up > 0 else y - 0.75, f"$R_{k + 1}$")
        elif name == "CO":
            for d in (-0.05, 0.05):
                c.segment((x + d, y), (x + d, y + 0.5 * up), color=EDGE, width=1.0)
            c.circle((x, y + 0.62 * up), 0.17, fill="white", color=None)
            words(c, x, y + 0.64 * up, "O")
        else:
            c.circle((x, y), 0.19, fill="white", color=None)
            words(c, x, y, "N")
    xs = strand(c, 1.6, 1.4, "GATTACAGCTCAG"[:14], pitch=0.82)
    words(c, xs[0] - 0.5, 0.75, "sugar and phosphate, always the same", "right", GREY)
    words(c, 13.1, 7.1, "backbone, always the same", "left", GREY)
