"""M2, Chapter 13: distances round calcium, and the tolerance factor of 576 solids. Data: data/M2/frames and data/M2/tolerance."""

import csv
import math
from pathlib import Path

from _m2_13 import *  # noqa: F403
from _m2_13 import AMBER, FULL, GREY, LARGE, NIGHT, ONE, RIGHT, SMALL, W, WRONG, lines, np, page, shade, tint, words
from chb.figlib import figure
from chb.figlib import physics as pl

HERE = Path(__file__).resolve().parents[2] / "data/M2"


def twelve():
    for r in csv.DictReader((HERE / "frames/extract/distances.csv").open()):
        if r["record"] == "1567488" and r["from"] == "Ca":
            return [float(v) for v in r["distances_pm"].split()]


@figure("m2-13-distances-of-calcium", size=(FULL, 2.3), kind="graph",
        alt="Two number lines from 225 to 335 picometres. Above, the straight cube: one tall mark at 276.5 with the number 12. Below, the measured crystal: marks at 235.3, 237.2, 247.0, 261.1 and 266.8 for eight near oxide ions, a gap, and marks at 303.7, 305.7 and 323.9 for four far ones.")
def calcium(c):
    page(c, FULL, 2.3)
    f = pl.Frame(c, (225, 335), (0, 1), box=(1.0, 0.9, W - 0.4, 5.6))
    d = twelve()
    groups = {}
    for v in d:
        groups[v] = groups.get(v, 0) + 1
    assert sum(groups.values()) == 12
    for y, name, marks in ((3.75, "a straight cube", {276.5: 12}), (1.35, "measured", groups)):
        c.segment((1.0, y), (W - 0.4, y), color=NIGHT, width=0.9)
        words(c, 1.0, y + 1.5, name, pos="right")
        for v, n in marks.items():
            px = f(v, 0)[0]
            col = LARGE if v == 276.5 else ONE if v < 280 else WRONG
            c.segment((px, y), (px, y + 0.55 + 0.35 * min(n, 3)), color=col, width=3.0)
            words(c, px + (-0.1 if v == 235.3 else 0.12 if v == 237.2 else -0.1 if v == 303.7 else 0.1 if v == 305.7 else 0), y - 0.3, str(n), col)
    words(c, f(251, 0)[0], 3.05, "eight near", ONE)
    words(c, f(312, 0)[0], 3.05, "four far", WRONG)
    f2 = pl.Frame(c, (225, 335), (0, 1), box=(1.0, 0.75, W - 0.4, 0.76))
    for t in range(240, 331, 20):
        px = f2(t, 0)[0]
        c.segment((px, 0.62), (px, 0.74), color=GREY, width=0.8)
        words(c, px, 0.33, str(t), GREY)
    c.segment((1.0, 0.74), (W - 0.4, 0.74), color=GREY, width=0.8)
    words(c, 0.1, 0.33, "pm", GREY, pos="right")


def table():
    out = []
    for r in csv.DictReader((HERE / "tolerance/extract/solids.csv").open()):
        a, b, x = (float(r[k]) for k in ("r_A_pm", "r_B_pm", "r_X_pm"))
        out.append((r["X"], (a + x) / (math.sqrt(2) * (b + x)), float(r["tau"]), r["perovskite"] == "yes"))
    return out


ROWS = (("O", "oxides"), ("F", "fluorides"), ("Cl", "chlorides"), ("Br", "bromides"), ("I", "iodides"))


@figure("m2-13-factor-of-many", size=(FULL, 3.5), kind="graph",
        alt="Five rows for oxides, fluorides, chlorides, bromides and iodides on a scale of the tolerance factor from 0.55 to 1.25. In each row short strokes above the line stand for perovskites and strokes below for other solids. Between the dotted limits 0.825 and 1.059 most oxides are above the line, but many chlorides, bromides and iodides below.")
def many(c):
    page(c, FULL, 3.5)
    data = table()
    lo, hi = min(d[1] for d in data), max(d[1] for d in data)
    f = pl.Frame(c, (math.floor(lo * 20) / 20, math.ceil(hi * 20) / 20), (0, 5), box=(2.1, 1.2, W - 0.3, 8.2))
    for t in (0.825, 1.059):
        c.segment(f(t, 0), f(t, 5), color=NIGHT, width=1.1, dash="dotted")
        words(c, f(t, 0)[0], 8.5, f"{t}")
    for i, (x, name) in enumerate(ROWS):
        y = 4.45 - i
        c.segment((2.1, f(0, y)[1]), (W - 0.3, f(0, y)[1]), color=GREY, width=0.8)
        words(c, 0.1, f(0, y)[1], name, pos="right")
        for e, g, _t, yes in data:
            if e == x:
                p = f(g, y)
                c.segment((p[0], p[1] + (0.05 if yes else -0.05)), (p[0], p[1] + (0.6 if yes else -0.6)), color=RIGHT if yes else WRONG, width=0.8, opacity=0.75)
    ticks = [t / 10 for t in range(5, 15) if lo - 0.05 <= t / 10 <= hi + 0.05]
    c.segment((2.1, 1.05), (W - 0.3, 1.05), color=NIGHT, width=0.8)
    for t in ticks:
        c.segment((f(t, 0)[0], 1.05), (f(t, 0)[0], 0.93), color=NIGHT, width=0.8)
        words(c, f(t, 0)[0], 0.65, f"{t:.1f}")
    words(c, (2.1 + W) / 2, 0.22, "tolerance factor")
    assert len(data) == 576


@figure("m2-13-right-and-wrong", size=(FULL, 3.1), kind="graph",
        alt="Pairs of bars for five kinds of solids and for all. The factor of 1926 is right for 83 percent of oxides, 83 of fluorides, 51 of chlorides, 56 of bromides, 33 of iodides and 74 of all. The number tau is right for 92, 92, 90, 93, 91 and 91 percent.")
def right(c):
    page(c, FULL, 3.1)
    data = table()
    f = pl.Frame(c, (0, 6), (0, 100), box=(1.2, 1.35, W - 0.2, 6.9))
    f.axes(x="", y="", xticks=[], yticks=[0, 25, 50, 75, 100])
    c.segment(f(0, 50), f(6, 50), color=GREY, width=0.9, dash="dashed")
    got = []
    for i, (x, name) in enumerate((*ROWS, ("", "all"))):
        rows = [d for d in data if not x or d[0] == x]
        t = 100 * sum((0.825 < d[1] < 1.059) == d[3] for d in rows) / len(rows)
        u = 100 * sum((d[2] < 4.18) == d[3] for d in rows) / len(rows)
        got.append((round(t), round(u)))
        for j, (v, col) in enumerate(((t, SMALL), (u, LARGE))):
            a, b = f(i + 0.16 + 0.35 * j, 0), f(i + 0.49 + 0.35 * j, v)
            c.polygon([tuple(a), (b[0], a[1]), tuple(b), (a[0], b[1])], fill=tint(col, 0.35), color=col, width=0.8)
            words(c, (a[0] + b[0]) / 2, b[1] + 0.25, f"{v:.0f}")
        words(c, f(i + 0.5, 0)[0], 0.95, name)
    assert got == [(83, 92), (83, 92), (51, 90), (56, 93), (33, 91), (74, 91)], got
    for a, col, t in ((2.6, SMALL, "the factor of 1926"), (7.4, LARGE, r"the number $\tau$ of 2019")):
        c.circle((a, 0.35), 0.15, fill=tint(col, 0.35), color=col, width=0.8)
        words(c, a + 0.35, 0.35, t, pos="right")
    words(c, 0.1, 7.4, "right, percent", pos="right")


_ = (AMBER, lines, np, shade)
