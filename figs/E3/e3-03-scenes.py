"""E3, Chapter 3: the opening, the three views, six fats as bars and the first check."""

import csv
from pathlib import Path

from _e3_03 import (BACK, BAR, BAR_LIGHT, BENT, DULL, FAT, FAT_LIGHT, FULL, GREY, HOT, INK, STRAIGHT, TRANS, WATER, Plot, card, figure, fork, head, melt, np, page, rect, tint, words)

ROOT = Path(__file__).resolve().parents[2]


def piece(c, x, y, columns, rows, a=0.92, dull=False, edge=None):
    """A piece of a bar with its lower left corner at (x, y). edge gives the corners of a broken right side, from below."""
    ink, face, light = (tint(DULL, 0.0), DULL, "#CDBFB4") if dull else (BAR, BAR, BAR_LIGHT)
    w, h = columns * a, rows * a
    right = edge or [(x + w, y), (x + w, y + h)]
    c.polygon([(x, y), *right, (x, y + h)], fill=face, color=None)
    for i in range(columns):
        for j in range(rows):
            x0, y0 = x + i * a + 0.09, y + j * a + 0.09
            c.polygon([(x0, y0), (x0 + a - 0.18, y0), (x0 + a - 0.18, y0 + a - 0.18), (x0, y0 + a - 0.18)], fill=tint(face, 0.12), color=ink if not dull else "#8A776B", width=0.7)
            if not dull:
                c.segment((x0 + 0.12, y0 + 0.3), (x0 + 0.42, y0 + a - 0.32), color="#E7D3C4", width=2.4)
                c.segment((x0 + 0.34, y0 + 0.24), (x0 + 0.52, y0 + 0.5), color="#E7D3C4", width=1.2)


@figure("e3-03-opening-two-bars", size=(FULL, 2.2), kind="drawing",
        alt="Two bars of chocolate. The left one is dark brown and shines, and it is broken in two along a straight clean edge. The right one is grey and dull. Its broken edge is rough, and crumbs lie beside it.")
def opening(c):
    page(c, FULL, 2.2)
    piece(c, 0.4, 2.0, 3, 3)
    piece(c, 4.05, 1.75, 2, 3)
    words(c, 3.15, 1.2, "yesterday")
    words(c, 3.15, 0.6, "shines, and breaks with a snap", color=GREY)
    g = np.random.default_rng(5)
    piece(c, 7.5, 2.0, 2, 3, dull=True, edge=[(9.55, 2.0), (9.3, 2.35), (9.72, 2.7), (9.4, 3.15), (9.78, 3.5), (9.36, 3.9), (9.66, 4.3), (9.42, 4.76)])
    piece(c, 10.85, 1.9, 2, 3, dull=True)
    c.polygon([(10.85, 1.9), (10.6, 2.2), (10.8, 2.6), (10.45, 3.0), (10.75, 3.45), (10.5, 3.8), (10.72, 4.3), (10.85, 4.66)], fill=DULL, color=None)
    for _ in range(26):
        u, v, r = g.uniform(9.65, 10.7), g.uniform(1.72, 2.25), g.uniform(0.03, 0.1)
        c.polygon([(u - r, v), (u, v - 0.7 * r), (u + r, v + 0.1 * r), (u + 0.2 * r, v + r)], fill=DULL, color="#8A776B", width=0.4)
    for _ in range(40):                                                     # the pale film, in spots
        u, v = (g.uniform(7.6, 9.2), g.uniform(2.1, 4.65)) if g.random() < 0.5 else (g.uniform(10.95, 12.6), g.uniform(2.0, 4.55))
        c.circle((u, v), g.uniform(0.05, 0.16), color=None, fill=tint("#CDBFB4", 0.45))
    words(c, 10.15, 1.2, "after a hot afternoon and a cool night")
    words(c, 10.15, 0.6, "dull, and crumbles", color=GREY)


@figure("e3-03-three-views-chocolate", size=(FULL, 2.6), kind="three-views",
        alt="Chocolate in three views. Left, what you see: a finger with a melting piece. In the middle, what the particles do: fat molecules stand packed in rows like tuning forks, and some have come loose. "
            "Right, what you write: the solid share of the fat falls from 100 percent to zero between 28 and 36 degrees.")
def views(c):
    page(c, FULL, 2.6)
    for x, t in ((0.1, "what you see"), (4.6, "what the particles do"), (9.1, "what you write")):
        card(c, x, 0.1, x + 4.25, 5.75, "muted")
        words(c, x + 2.12, 6.15, t)
    piece(c, 1.0, 2.35, 2, 3, 0.82)
    c.polygon([(2.55, 2.1), (3.2, 1.9), (3.6, 2.2), (3.75, 3.0), (3.6, 4.0), (3.3, 4.75), (2.75, 4.8), (2.5, 4.4), (2.62, 3.6), (2.45, 2.8)], fill=BAR_LIGHT, color=None)
    c.polygon([(3.05, 2.2), (3.35, 1.6), (3.55, 2.3)], fill=BAR_LIGHT, color=None)
    c.circle((3.36, 1.55), 0.13, color=None, fill=BAR_LIGHT)
    words(c, 2.2, 0.55, "solid at 20 °C, soft at 34 °C", size="footnotesize")
    for k in range(4):
        fork(c, 5.05 + 0.52 * k, 3.35, 1 if k % 2 else -1, 1.2, 0.09, 0.0, 1.7, dot=True, kink=0.04)
    for x, y, up, lean in ((7.35, 3.9, 1, 0.45), (8.15, 2.55, -1, 0.4), (8.2, 4.35, 1, -0.35)):
        fork(c, x, y, up, 0.95, 0.1, lean, 1.7, kink=0.1)
    words(c, 6.72, 0.55, "chains stand in rows, or move", size="footnotesize")
    p = Plot(c, (10.35, 1.45, 13.05, 4.75), (15, 40), (0, 105))
    p.axes((20, 30, 40), (0, 50, 100), "", r"solid (\%)")
    t = np.linspace(15, 40, 200)
    p.points(t, 100 * melt(t, ((0.08, 28), (0.2, 31), (0.72, 33.6)), 2.0), FAT, 2.4)
    words(c, 11.6, 0.55, "temperature (°C)", size="footnotesize")


def shares():
    """Six fats with their shares of saturated acids, acids with one double bond and with more, in percent of the acids that the table counts."""
    out = {}
    with open(ROOT / "data/O1/fat-chains/extract/fats.csv", encoding="utf-8") as file:
        for r in csv.DictReader(line for line in file if not line.startswith("#")):
            v = np.array([float(r[k] or 0) for k in ("saturated", "one_double_bond", "more_double_bonds")])
            out[r["fat_name"]] = 100 * v / v.sum()
    return out


KINDS = (("no double bond", STRAIGHT), ("one", BENT), ("two or more", "#0F766E"))


@figure("e3-03-six-fats-as-bars", size=(FULL, 3.1), kind="graph",
        alt="Six bars of 100 percent for butter, beef tallow, lard, coconut fat, olive oil and sunflower oil, each split into fatty acids with no, one and more double bonds. "
            "Coconut fat has the most acids without a double bond, 91 percent. Olive oil has 75 percent with one, and sunflower oil 69 percent with more.")
def bars(c):
    page(c, FULL, 3.1)
    s = shares()
    for j, name in enumerate(("coconut", "butter", "tallow", "lard", "olive", "sunflower")):
        key = next(k for k in s if name in k.lower())
        y, x = 6.0 - 0.88 * j, 3.3
        words(c, 3.1, y + 0.3, {"coconut": "coconut fat", "butter": "butter", "tallow": "beef tallow", "lard": "lard", "olive": "olive oil", "sunflower": "sunflower oil"}[name], "left")
        for (label, ink), v in zip(KINDS, s[key]):
            w = 0.09 * v
            rect(c, x, y, x + w, y + 0.62, tint(ink, 0.55), ink, 0.9)
            if v > 6:
                words(c, x + w / 2, y + 0.3, f"{v:.0f}")
            x += w
        words(c, 12.45, y + 0.3, {"olive": "liquid", "sunflower": "liquid"}.get(name, "solid"), "right", GREY)
    for x, (label, ink) in zip((3.35, 6.6, 8.2), KINDS):
        rect(c, x, 0.55, x + 0.4, 0.9, tint(ink, 0.55), ink, 0.9)
        words(c, x + 0.55, 0.72, label, "right")
    words(c, 12.35, 7.05, "at 20 °C", color=GREY)
    words(c, 3.3, 7.05, r"fatty acids (\% of the mass)", "right")


@figure("e3-03-check-solid-or-liquid", size=(FULL, 1.7), kind="graph",
        alt="For the check question. Three bars of 100 percent for the fats A, B and C. A has 62 percent without a double bond, 34 with one and 4 with more. "
            "B has 8 percent without, 62 with one and 30 with more. C has 45 without, 46 with one and 9 with more.")
def check(c):
    page(c, FULL, 1.7)
    for j, (name, row) in enumerate((("A", (62, 34, 4)), ("B", (8, 62, 30)), ("C", (45, 46, 9)))):
        y, x = 3.15 - 0.95 * j, 2.2
        head(c, 1.8, y + 0.3, name)
        for (label, ink), v in zip(KINDS, row):
            w = 0.105 * v
            rect(c, x, y, x + w, y + 0.62, tint(ink, 0.55), ink, 0.9)
            if v > 5:
                words(c, x + w / 2, y + 0.3, str(v))
            x += w
    for x, (label, ink) in zip((2.3, 5.8, 7.6), KINDS):
        rect(c, x, 0.3, x + 0.4, 0.65, tint(ink, 0.55), ink, 0.9)
        words(c, x + 0.55, 0.47, label, "right")
