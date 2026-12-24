"""O2, Chapter 4, fig:gri-three-views. Methylmagnesium bromide: the flask, one molecule with two ether molecules, the formula.

The places of the atoms are calculated (data/O2/calculated-gri, extract/ether.csv): the molecule with two molecules of dimethyl ether, GFN2-xTB.
"""

import csv
import math
import os

import numpy as np
from _o2 import tint
from _o2_04 import STRUT

from chb.figlib import FULL, elements, figure, models
from chb.figlib import chem as ch

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data/O2/calculated-gri/extract/ether.csv")
SIZE = {"Mg": 0.95, "Br": 1.05, "C": 0.62, "O": 0.62, "H": 0.36}


@figure("o2-04-three-views-grignard", size=(FULL, 2.5), panels=3, kind="three-views",
        alt="Three views of a carbon-magnesium reagent. What you see: a closed flask with a grey, cloudy liquid. What the particles do: a magnesium atom in the middle with four neighbours, a CH3 group, "
            "bromine, and the oxygen atoms of two ether molecules. What the symbols say: CH3MgBr.")
def three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=10.0)
    r = 2.3
    a = math.asin(0.75 / r)
    ball = [(5 + r * math.sin(t), 3.5 - r * math.cos(t)) for t in np.linspace(-(math.pi - a), math.pi - a, 90)]
    low = [(5 + r * math.sin(t), 3.5 - r * math.cos(t)) for t in np.linspace(-1.68, 1.68, 60)]
    see.path(low, closed=True, color=None, fill="#C9CDD2")
    for k in range(46):
        t, d = 2.399963 * k, (r - 0.25) * math.sqrt((k + 0.5) / 46)
        if d * math.sin(t) < 0.0:
            see.circle((5 + d * math.cos(t), 3.5 + d * math.sin(t)), 0.09, color=None, fill="#9AA1AA")
    see.path([(4.25, 7.6), *ball, (5.75, 7.6)], color="ink", width=1.2)
    see.polygon([(4.15, 7.35), (5.85, 7.35), (5.65, 8.35), (4.35, 8.35)], color="ink", width=1.0, fill=tint("#8B5E34", 0.45))
    with open(PATH, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    kind = [w["symbol"] for w in rows]
    p = np.array([[float(w[k]) for k in "xyz"] for w in rows])
    p = p - p[0]
    near = {n: np.linalg.norm(p[n]) for n in range(1, len(p)) if kind[n] in "O Br C" and np.linalg.norm(p[n]) < 2.7}
    if sorted(kind[n] for n in near) != ["Br", "C", "O", "O"]:
        raise ValueError("magnesium must have four neighbours: C, Br and two O")
    v = models.view(p, 35, 15)
    v = v - (v.max(axis=0) + v.min(axis=0)) / 2
    s = 8.2 / max(np.ptp(v[:, 0]) + 1.2, np.ptp(v[:, 1]) + 1.2)
    at = [(5 + s * q[0], 5 + s * q[1]) for q in v]
    parts = [(v[k][2] + 0.01, "ball", k) for k in range(len(v))]
    for i in range(len(p)):
        for j in range(i):
            d = np.linalg.norm(p[i] - p[j])
            kinds = {kind[i], kind[j]}
            if d < 1.2 and "H" in kinds and kinds != {"H"} or "H" not in kinds and (d < 1.6 or "Mg" in kinds and d < 2.7 and (i in near or j in near)):
                parts.append((min(v[i][2], v[j][2]), "stick", (i, j)))
    for _, what, k in sorted(parts, key=lambda q: q[0]):
        if what == "stick":
            i, j = k
            do.segment(at[i], at[j], color="muted", width=1.5, dash="dashed" if {kind[i], kind[j]} == {"Mg", "O"} else "solid")
        else:
            do.circle(at[k], s * SIZE[kind[k]] * 0.62, color="ink", width=0.6, fill="white" if kind[k] == "H" else elements.colour(kind[k]))
            if kind[k] in ("Mg", "Br", "O"):
                do.label(at[k], rf"\mathrm{{{kind[k]}}}", pos="center", color=elements.ink(kind[k]))
    symbols.label((5, 5.6), r"\mathrm{CH_3{-}Mg{-}Br}", pos="center")
    symbols.text((5, 3.9), STRUT + "or short", color="mutedtext")
    symbols.label((5, 2.7), r"\mathrm{CH_3MgBr}", pos="center")
