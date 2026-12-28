"""M2, Chapter 13: the shift of titanium in barium titanate, the energy curve, the loop, the four forms and the mixing of the levels.
Distances from data/M2/frames/extract/distances.csv (record 2100858), edges from barium-titanate.csv."""

import csv
import math
from pathlib import Path

from _m2_13 import *  # noqa: F403
from _m2_13 import FULL, GREY, LARGE, NIGHT, ONE, PALE, RED, W, WRONG, Solid, even, lines, np, oxide, page, panels, shade, side, small, words
from chb.figlib import figure
from chb.figlib import physics as pl

DATA = Path(__file__).resolve().parents[2] / "data/M2/frames/extract"
SIX = ((0, 0, 1), (0, 0, -1), (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0))


def six():
    for r in csv.DictReader((DATA / "distances.csv").open()):
        if r["record"] == "2100858" and r["from"] == "Ti":
            return [float(v) for v in r["distances_pm"].split()]


@figure("m2-13-shift-of-titanium", size=(FULL, 3.0), kind="structure",
        alt="Two octahedra of red oxide ions with a small titanium ion. Left, hot: titanium in the middle, six distances of 200.5 picometres. Right, near room temperature: titanium has moved up, 187.2 to the upper oxide ion, 214.6 to the lower one and four times 200.4 to the sides.")
def shift(c):
    page(c, FULL, 3.0)
    d = six()
    x = panels(c, even(2), 0.1, 6.85, ("hot", "near room temperature"))
    k = 2.05
    up = 4 * (d[5] - d[0]) / 2 / 200.5
    for i, m in enumerate(x):
        s = Solid(c, (m - 0.5, 3.45), k, 24, 14, middle=(0, 0, 0))
        s.octa((0, 0, 0), 1.0, LARGE, opacity=0.3)
        for p in SIX:
            oxide(s, p, 0.17, up=0.1)
        ti = (0, 0, up * i)
        s.line(ti, (0, 0, 1), WRONG, 1.8)
        s.line(ti, (0, 0, -1), ONE, 1.8)
        small(s, ti, 0.13, up=3)
        if i:
            s.hole((0, 0, 0), GREY, 0.13, width=0.8, up=2)
        s.paint()
        a, b = s.on((0, 0, 1)), s.on((0, 0, -1))
        for t, y, col in (((f"{d[0]:.1f}" if i else "200.5"), a[1] - 0.45, WRONG), ((f"{d[5]:.1f}" if i else "200.5"), b[1] + 0.5, ONE)):
            words(c, m + 1.15, y, t + " pm", col, pos="right")
        words(c, m + 1.75, 3.45, rf"4 $\times$ {d[2]:.1f}" if i else r"4 $\times$ 200.5", pos="right")
    assert d == [187.2, 200.4, 200.4, 200.4, 200.4, 214.6]


@figure("m2-13-well-with-two-bottoms", size=(FULL, 2.6), kind="graph",
        alt="Two curves of the energy against the shift of titanium. Left, hot: one bottom at zero with a ball in it. Right, cool: two bottoms of the same depth, one to the left and one to the right, with a hill at zero. A ball lies in the right bottom.")
def well(c):
    page(c, FULL, 2.6)
    x = panels(c, even(2), 0.1, 5.85, ("hot", "cool"))
    for i, m in enumerate(x):
        f = pl.Frame(c, (-1.7, 1.7), (-1.3, 2.6), box=(m - 2.7, 1.2, m + 2.7, 5.0))
        c.arrow(f(-1.7, -1.3), f(1.75, -1.3), color=NIGHT, width=0.9)
        c.segment(f(0, -1.3), f(0, 2.6), color=GREY, width=0.7, dash="dashed")
        def e(q, i=i):
            return 0.42 * q ** 4 + 0.35 * q * q - 0.4 if not i else q ** 4 - 2 * q * q
        q = [v for v in np.linspace(-1.7, 1.7, 160) if e(v) < 2.45]
        c.path([f(v, e(v)) for v in q], color=WRONG if not i else ONE, width=2.0)
        b = f(i * 1.0, e(i * 1.0))
        c.circle((b[0], b[1] + 0.19), 0.17, fill=PALE, color=NIGHT, width=0.9)
        words(c, m, 0.62, "shift of titanium")
        words(c, f(0, 0)[0], 0.98, "0")
        words(c, m - 2.75, 5.45, "energy", pos="right")


@figure("m2-13-loop-of-a-switch", size=(3.6, 2.8), kind="graph",
        alt="A closed loop in a cross of two axes, the voltage to the right and the charge on the face upwards. The upper branch runs to the left and the lower branch to the right. At zero voltage the loop has two points, one with positive and one with negative charge.")
def loop(c):
    page(c, 3.6, 2.8)
    f = pl.Frame(c, (-1.6, 1.6), (-1.35, 1.35), box=(0.5, 0.6, 8.6, 6.5))
    c.arrow(f(-1.6, 0), f(1.65, 0), color=NIGHT, width=0.8)
    c.arrow(f(0, -1.35), f(0, 1.4), color=NIGHT, width=0.8)
    v = np.linspace(-1.4, 1.4, 120)
    top = [f(t, math.tanh(3.6 * (t + 0.55)) + 0.1 * t) for t in v]
    low = [f(t, math.tanh(3.6 * (t - 0.55)) + 0.1 * t) for t in v]
    c.path(top, color=WRONG, width=2.0)
    c.path(low, color=ONE, width=2.0)
    c.arrow(top[92], top[84], color=WRONG, width=2.0)
    c.arrow(low[27], low[35], color=ONE, width=2.0)
    c.arrow(top[36], top[33], color=WRONG, width=2.0)
    c.arrow(low[83], low[86], color=ONE, width=2.0)
    for y, t, dy in ((math.tanh(1.98), "plus", -0.32), (-math.tanh(1.98), "minus", 0.32)):
        c.point(f(0, y), color=NIGHT, r=3.4)
        words(c, f(0, y)[0] + 0.55 * (1 if dy < 0 else -1), f(0, y)[1] + dy, t)
    words(c, f(1.2, 0)[0], f(0, 0)[1] - 0.32, "voltage")
    words(c, f(0, 1.3)[0] - 0.2, f(0, 1.3)[1], "charge", pos="left")


@figure("m2-13-four-forms-in-a-row", size=(FULL, 3.5), kind="graph",
        alt="A graph with the temperature in degrees Celsius to the right and the edges of the small cell in picometres upwards. At minus 173 degrees all three edges are 400.4. At minus 43 they are 398.4, 401.8 and 401.8. At 25 degrees they are 399.3, 399.3 and 403.7. At 140 degrees all are 401.0. Broken lines stand at minus 90, 5 and 120 degrees. Above, small cubes show titanium toward a corner, an edge, a face and in the middle.")
def forms(c):
    page(c, FULL, 3.5)
    f = pl.Frame(c, (-200, 170), (397.5, 404.5), box=(1.5, 1.15, W - 0.3, 5.6))
    f.axes(x="", y="", xticks=[-150, -100, -50, 0, 50, 100, 150], yticks=[398, 400, 402, 404])
    for t in (-90, 5, 120):
        c.segment(f(t, 397.5), (f(t, 0)[0], 8.6), color=GREY, width=0.9, dash="dashed")
        words(c, f(t, 0)[0] + 0.1, 5.75, str(t).replace("-", "$-$") + r" $^\circ$C", GREY, pos="right")
    rows = list(csv.DictReader((DATA / "barium-titanate.csv").open()))
    ways = {"cubic": (0, 0, 0), "tetragonal": (0, 0, 1), "orthorhombic": (1, 0, 1), "rhombohedral": (1, -1, 1)}
    for r in rows:
        a, b, d = (float(r[k]) for k in ("a_pm", "b_pm", "c_pm"))
        e = (a, b, d) if r["form"] != "orthorhombic" else (a, math.hypot(b, d) / 2, math.hypot(b, d) / 2)
        q = float(r["kelvin"]) - 273.15
        groups = {}
        for v in e:
            v = math.floor(10 * v + 0.5) / 10
            groups[v] = groups.get(v, 0) + 1
        for v, n in groups.items():
            c.point(f(q, v), color=WRONG if n == 1 else ONE if n == 2 else NIGHT, r=4)
            words(c, f(q, v)[0] + 0.2, f(q, v)[1] + (0.0 if n < 3 else 0.32), f"{v:.1f}" + (f" ({n})" if n > 1 else ""), pos="right")
        mid = f({"cubic": 146, "tetragonal": 32}.get(r["form"], q), 0)[0]
        s = Solid(c, (mid, 7.35), 1.05, 24, 16)
        s.box(width=0.7)
        w = np.array(ways[r["form"]], float)
        if w.any():
            s.arrow((0.5, 0.5, 0.5), tuple(np.array((0.5, 0.5, 0.5)) + 0.46 * w), WRONG, 1.8)
        small(s, (0.5, 0.5, 0.5), 0.09, up=-1)
        s.paint()
    words(c, W / 2 + 0.6, 0.3, r"temperature, $^\circ$C")
    words(c, 0.1, 5.95, "edge, pm", pos="right")


@figure("m2-13-electrons-help-the-shift", size=(FULL, 2.95), kind="energy-profile",
        alt="Two diagrams of levels with a row of oxygen, titanium, oxygen below. Left: titanium in the middle, an empty level of titanium above a filled level of oxygen, not joined. Right: titanium near the right oxygen, the empty level has gone up and the filled level with two electrons has gone down. Broken lines join the levels before and after.")
def electrons(c):
    page(c, FULL, 2.95)
    x = panels(c, even(2), 1.35, 6.75, ("in the middle", "near one oxide ion"))
    def level(a, y, w, col, n=0):
        c.segment((a - w, y), (a + w, y), color=col, width=2.4)
        for j in range(n):
            u = a + (j - 0.5) * 0.4
            c.arrow((u, y - 0.33) if j == 0 else (u, y + 0.33), (u, y + 0.33) if j == 0 else (u, y - 0.33), color=NIGHT, width=1.3)
    for i, m in enumerate(x):
        level(m - 2.0, 5.0, 0.75, GREY if i else LARGE)
        level(m + 2.0, 3.1, 0.75, GREY if i else RED, 0 if i else 2)
        if i:
            level(m, 5.6, 0.75, WRONG)
            level(m, 2.4, 0.75, ONE, 2)
            for y in (5.6, 2.4):
                c.segment((m - 1.25, 5.0), (m - 0.75, y), color=GREY, width=0.8, dash="dashed")
                c.segment((m + 1.25, 3.1), (m + 0.75, y), color=GREY, width=0.8, dash="dashed")
            words(c, m, 1.75, "lower than before", ONE)
        else:
            words(c, m, 4.05, "no mixing", GREY)
        words(c, m - 2.0, 5.4, "Ti, empty")
        words(c, m + 2.0, 3.72 if not i else 3.45, "O, filled")
        c.segment((m - 1.9, 0.62), (m + 1.9, 0.62), color=GREY, width=1.0)
        for u in (-1.9, 1.9):
            c.circle((m + u, 0.62), 0.42, fill=RED, color=shade(RED, -0.45), width=0.8)
        c.circle((m + 0.6 * i, 0.62), 0.26, fill=PALE, color=NIGHT, width=1.0)


@figure("m2-13-check-can-it-switch", size=(FULL, 2.3), kind="structure",
        alt="Three octahedra from the side with pale neighbours. 1: straight, the small ball in the middle. 2: straight, the small ball has moved up. 3: the octahedron leans, the small ball in the middle.")
def can(c):
    page(c, FULL, 2.3)
    x = panels(c, even(3), 0.1, 5.0, ("1", "2", "3"))
    for m, (a, s) in zip(x, ((0, 0), (0, 0.32), (14, 0)), strict=True):
        side(c, (m, 2.55), 1.25, a, s)


_ = lines
