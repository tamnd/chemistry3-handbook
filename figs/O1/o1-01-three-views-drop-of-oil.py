"""O1, Chapter 1, fig:car-drop. A drop of olive oil on a plate, the crowd of chains in it, and the skeleton of one molecule."""

import numpy as np
from _o1_01 import STRUT, page, read

from chb.figlib import FULL, figure, style

COLOURS = "real"
MOL = read("triolein")
assert MOL.formula == "C57H104O6" and sum(a.symbol == "C" for a in MOL.atoms) == 57
RED = "#C1121F"


def strand(c, p, turn, colour, seed, k=0.068, width=3.4):
    """One molecule as three soft threads that hang together: a chain can bend at every bond."""
    rng = np.random.default_rng(seed)
    for arm in range(3):
        a, q, pts = turn + (0, 150, 215)[arm], np.array(p, float), [tuple(p)]
        for n in range(18):
            a += rng.normal(0, 17) + (34 if n == 8 else 0)
            q = q + k * np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
            pts.append(tuple(q))
        c.path(pts, color="#1E293B", width=width + 1.0)
        c.path(pts, color=colour, width=width)
    c.circle(p, 0.11, n=30, fill=RED, color="#1E293B", width=0.5)


@figure("o1-01-three-views-drop-of-oil", size=(FULL, 2.45), aspect="auto", kind="three-views",
        alt="Three views of a drop of olive oil. What you see: a yellow drop on a white plate. What the particles do: soft threads lie "
            "across each other, three threads on each molecule. What the symbols say: the skeleton of triolein, C57H104O6, three zigzags with "
            "18 carbon atoms each that meet in a short piece in the middle. Red dots are its six oxygen atoms.")
def drop(c):
    page(c, FULL, 2.45)
    y0, y1 = 0.72, 5.5
    for a, b, head, foot in ((0.1, 3.3, "What you see", "a drop on a plate"), (3.5, 6.7, "What the particles do", "threads in a crowd"),
                             (6.9, 13.36, "What the symbols say", r"$\mathrm{C_{57}H_{104}O_6}$, red: oxygen")):
        c.path([(a, y0), (b, y0), (b, y1), (a, y1)], color="light", width=style.AXIS, closed=True, layer=0)
        c.text(((a + b) / 2, 5.85), STRUT + head)
        c.text(((a + b) / 2, 0.35), STRUT + foot, color="mutedtext")
    t = np.linspace(0, 2 * np.pi, 100)
    x, y = 1.7, 2.6
    for r, h, fill in ((1.5, 0.75, "#F8FAFC"), (1.08, 0.5, "#FFFFFF")):
        c.polygon([(x + r * np.cos(s), y + h * np.sin(s)) for s in t], fill=fill, color="muted", width=0.8)
    blob = [(x + 0.62 * np.cos(s) * (1 + 0.08 * np.sin(2 * s)), y + 0.05 + 0.29 * np.sin(s) + 0.03 * np.cos(3 * s)) for s in t]
    c.polygon(blob, fill="#D8B52C", color="#9A7B12", width=0.8)
    c.polygon([(x - 0.2 + 0.16 * np.cos(s), y + 0.17 + 0.06 * np.sin(s)) for s in t], fill="#F7EBB5", color=None)
    c.polygon([(x + 0.02 + 0.13 * np.cos(s) * (1 - 0.45 * np.sin(s)), y + 1.55 + 0.17 * np.sin(s)) for s in t], fill="#D8B52C", color="#9A7B12", width=0.7)
    c.segment((x + 0.02, y + 1.3), (x + 0.02, y + 0.85), color="muted", width=0.6, dash="dashed")
    for px, py, turn, colour, seed in ((4.75, 4.75, 0, "#E9D8A6", 3), (5.5, 2.2, 90, "#CBD5E1", 5), (4.9, 1.75, 60, "#E9D8A6", 8),
                                       (5.45, 3.95, 200, "#CBD5E1", 11), (5.05, 3.2, 20, "#D8B52C", 21)):
        strand(c, (px, py), turn, colour, seed)
    xy = np.array(MOL.xy, float)
    a = np.radians(-12)
    xy = xy @ np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]])
    lo, hi = xy.min(axis=0), xy.max(axis=0)
    k = min(6.0 / (hi - lo)[0], 4.3 / (hi - lo)[1])
    at = (xy - (lo + hi) / 2) * k + np.array([10.13, 3.1])
    for b in MOL.bonds:
        p, q = at[b.a], at[b.b]
        if b.order == 2:
            u = (q - p) / np.hypot(*(q - p))
            v = 0.035 * np.array([-u[1], u[0]])
            c.segment(p + v, q + v, width=0.9)
            c.segment(p - v, q - v, width=0.9)
        else:
            c.segment(p, q, width=0.9)
    for p, s in zip(at, MOL.atoms, strict=True):
        if s.symbol == "O":
            c.circle(p, 0.085, n=24, fill=RED, color="white", width=0.4)
