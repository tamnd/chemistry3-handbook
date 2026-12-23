"""P3, Chapter 9, fig:ice-three-maps. Water, carbon dioxide and sulfur on the same axes."""

import csv
import math

from _p3_09 import GAS, ICE, LINES, LIQUID, SOLID, STEAM, WATER, WORK, dot, draw, fluid, ice_vapour, melting, page, physics, words

from chb.figlib import FULL, figure

with open("data/P3/vapour-lines/extract/formulas.csv", encoding="utf-8") as _f:
    A, B, C = next(tuple(float(r[k]) for k in "ABC") for r in csv.DictReader(_f) if (r["substance"], r["phase"]) == ("carbon-dioxide", "solid"))
LO, HI = -2.6, 3.0


@figure("p3-09-three-maps-one-scale", size=(FULL, 3.1), aspect="auto", kind="phase-map",
        alt="Three maps side by side, each from 150 to 480 kelvin and from 0.0025 to 1000 bar. In the map of water the dashed line of 1 bar passes solid, liquid and gas. In that of carbon dioxide it passes only solid and gas. In that of sulfur it passes two solids and the liquid.")
def maps(c):
    page(c, FULL, 3.1)
    lg = math.log10
    y1 = lg(1.0)
    for k, name in enumerate(("water", "carbon dioxide", "sulfur")):
        x0 = 1.25 + 4.12 * k
        f = physics.Frame(c, (150, 480), (LO, HI), box=(x0, 1.15, x0 + 3.75, 6.9))
        P = lambda pts, f=f: [tuple(f(*q)) for q in pts]
        lines, thin = [], []
        if name == "water":
            sub = [(T, lg(ice_vapour(T) / 1e5)) for T in [263.0 + 10.16 * j / 20 for j in range(21)]]
            sub = [q for q in sub if q[1] >= LO]
            fus = [(273.16, sub[-1][1])] + [(273.16 - 0.002 - 9 * (j / 40) ** 3, lg(melting(273.16 - 0.002 - 9 * (j / 40) ** 3) / 1e5)) for j in range(1, 41)]
            fus = [q for q in fus if q[1] <= HI]
            vap = [(r[0], lg(r[1])) for r in LINES["water"] if r[0] <= 480]
            c.path(P([(150, LO), (sub[0][0], LO), *sub, *fus, (fus[-1][0], HI), (150, HI)]), closed=True, fill=SOLID, color=None)
            c.path(P([*vap, (480, vap[-1][1]), (480, HI), (fus[-1][0], HI), *fus[::-1]]), closed=True, fill=LIQUID, color=None)
            c.path(P([(sub[0][0], LO), *sub, *vap, (480, vap[-1][1]), (480, LO)]), closed=True, fill=GAS, color=None)
            lines, thin = [sub, vap], [(fus, "solid")]
            dot(c, f(*sub[-1]), "ink", 0.1)
            names = (("solid", 205, 1.8, ICE), ("liquid", 365, 1.8, WATER), ("gas", 385, -1.4, STEAM))
        elif name == "carbon dioxide":
            t = (216.58, lg(5.185))
            sub = [(T, A - B / (T + C)) for T in range(150, 212, 2) if A - B / (T + C) >= LO] + [t]
            vap = [t] + [(r[0], lg(r[1])) for r in LINES["carbon-dioxide"]] + [(304.13, lg(73.77))]
            c.path(P([(150, LO), (sub[0][0], LO), *sub, (220, HI), (150, HI)]), closed=True, fill=SOLID, color=None)
            c.path(P([*vap, (304.13, HI), (220, HI)]), closed=True, fill=LIQUID, color=None)
            c.path(P([(sub[0][0], LO), *sub, *vap, (304.13, HI), (480, HI), (480, LO)]), closed=True, fill=GAS, color=None)
            fluid(c, f, 270, 350, vap, HI, vap[-1][1])
            lines, thin = [sub, vap], [([t, (220, HI)], "dashed")]
            dot(c, f(*t), "ink", 0.1)
            dot(c, f(304.13, lg(73.77)), "ink", 0.08, True)
            names = (("solid", 183, 1.8, ICE), ("liquid", 262, 2.45, WATER), ("gas", 360, -1.4, STEAM))
        else:
            def up(T, s): return [(T + s * 10 ** (LO + (HI - LO) * j / 60) / 1.01325, LO + (HI - LO) * j / 60) for j in range(61)]
            a, b = up(368.65, 55.5 / 1288), up(393.15, 31 / 1288)
            meet = next((j for j in range(61) if a[j][0] > b[j][0]), 61)
            assert meet == 61
            c.path(P([(150, LO), *a, (150, HI)]), closed=True, fill=SOLID, color=None)
            c.path(P([*a, *b[::-1]]), closed=True, fill="#B9CDF6", color=None)
            c.path(P([*b, (480, HI), (480, LO)]), closed=True, fill=LIQUID, color=None)
            thin = [(a, "solid"), (b, "solid")]
            names = (("solid", 250, 1.8, ICE), ("liquid", 437, -1.4, WATER))
            c.segment(tuple(f(381, -1.4)), tuple(f(330, -1.4)), color=ICE, width=0.8)
            words(c, *f(326, -1.4), "second solid", ICE, pos="left", size="footnotesize")
        f.axes("", "", "", "", xticks=(200, 300, 400), yticks=(-2, 0, 2), yticklabels=("0.01", "1", "100") if k == 0 else ("", "", ""), over=0.12)
        draw(c, f, [(150, y1), (480, y1)], WORK, 1.2, "dashed")
        for q in lines:
            draw(c, f, q, "ink", 2.2)
        for q, d in thin:
            draw(c, f, q, "ink", 1.3, d)
        words(c, x0 + 1.87, 7.3, name)
        for w, T, y, col in names:
            words(c, *f(T, y), w, col, size="small")
    words(c, 7.2, 0.3, "temperature in K", "mutedtext")
    words(c, 0.0, 7.3, "bar", "mutedtext", pos="right")
