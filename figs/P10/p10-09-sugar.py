"""P10, Chapter 9, Page 9.3: the lollipop, the spots on paper, the first substance, five and one, and the question who is first."""

import random

from _p10_fol import BACK, BELL, FILL, FULL, GREEN, GREY, INK, MARK, PALE, SILENT, WARM, WATER, Plot, atom, card, figure, math, np, page, pools, tint, way, words


@figure("p10-09-lollipop-of-algae", size=(FULL, 2.6), aspect="auto", kind="drawing", alt="A flat round glass with green algae on a thin stem stands between two lamps. Bubbles of gas come in at the side. Below the stem stands a glass with alcohol into which the algae fall. Beside it runs a line of time from the mark on to the fall into alcohol.")
def lollipop(c):
    """P10, Chapter 9, fig:fol-lollipop."""
    page(c, FULL, 2.6)
    x, y = 3.4, 4.4
    for s in (-1, 1):
        c.circle((x + s * 2.6, y), 0.34, color="#D97706", fill="#FDE68A", width=1.2, layer=FILL)
        for a in (-18, 0, 18):
            u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
            c.segment((x + s * (2.6 - 0.46 * u), y + 0.46 * v), (x + s * (2.6 - 0.9 * u), y + 0.9 * v), color="#D97706", width=1.1)
    c.circle((x, y), 1.4, color=INK, fill=tint(GREEN, 0.75), width=1.6, layer=FILL)
    rng = random.Random(9)
    for _ in range(46):
        r, a = 1.2 * math.sqrt(rng.random()), 2 * math.pi * rng.random()
        c.circle((x + r * math.cos(a), y + r * math.sin(a)), 0.07, color=GREEN, fill=GREEN, width=0.4, layer=MARK)
    for u in (-0.1, 0.1):
        c.segment((x + u, y - 1.4), (x + u, 2.35), color=INK, width=1.2)
    c.segment((x - 0.28, 2.65), (x + 0.28, 2.65), color=INK, width=2.4)
    c.polygon([(x - 0.8, 0.5), (x + 0.8, 0.5), (x + 0.8, 1.5), (x - 0.8, 1.5)], fill=tint(WARM, 0.88), color=None, layer=BACK)
    c.path([(x - 0.8, 2.0), (x - 0.8, 0.5), (x + 0.8, 0.5), (x + 0.8, 2.0)], color=INK, width=1.5)
    way(c, (x, 2.25), (x, 1.65), color=GREEN)
    words(c, x, 1.0, "alcohol")
    words(c, x - 2.6, y - 0.72, "lamp")
    words(c, x + 2.6, y - 0.72, "lamp")
    words(c, x, 6.2, "algae in water")

    t0, t1, line = 8.5, 12.2, 3.6
    c.polygon([(t0, line - 0.13), (t1, line - 0.13), (t1, line + 0.13), (t0, line + 0.13)], fill=tint(BELL, 0.55), color=None, layer=FILL)
    c.polygon([(7.7, line - 0.13), (t0, line - 0.13), (t0, line + 0.13), (7.7, line + 0.13)], fill=PALE, color=None, layer=FILL)
    for u in (t0, t1):
        c.segment((u, line - 0.35), (u, line + 0.35), color=INK, width=1.4)
    words(c, t0, 4.75, "time zero:")
    words(c, t0, 4.3, "the mark comes in")
    words(c, t1, 4.75, "the end:")
    words(c, t1, 4.3, "into the alcohol")
    words(c, (t0 + t1) / 2, 2.9, "the time that you choose", color=BELL)
    words(c, 10.3, 1.6, "Light, water and algae are the same", color=GREY)
    words(c, 10.3, 1.15, "before and after time zero.", color=GREY)


@figure("p10-09-spots-on-paper", size=(FULL, 2.5), aspect="auto", kind="drawing", alt="Two square sheets with dark spots. After 30 seconds there are sixteen spots, some large and some small. After 5 seconds there are four, and one of them is much darker than the others.")
def spots(c):
    """P10, Chapter 9, fig:fol-spots."""
    page(c, FULL, 2.5)
    many = [(0.7, 0.8, 0.3, 0.25), (1.0, 1.6, 0.25, 0.3), (1.25, 2.4, 0.18, 0.55), (1.7, 1.1, 0.24, 0.35), (1.9, 1.85, 0.2, 0.45), (2.2, 2.9, 0.22, 0.4), (2.5, 0.8, 0.14, 0.65), (2.6, 2.2, 0.26, 0.3),
            (2.9, 1.5, 0.16, 0.6), (3.15, 3.2, 0.15, 0.6), (3.3, 2.5, 0.2, 0.45), (3.5, 0.95, 0.13, 0.7), (3.7, 1.8, 0.18, 0.5), (3.9, 3.0, 0.2, 0.4), (0.75, 3.1, 0.13, 0.7), (1.65, 3.4, 0.12, 0.7)]
    few = [(0.7, 0.8, 0.34, 0.0), (1.0, 1.6, 0.15, 0.7), (1.25, 2.4, 0.12, 0.75), (2.6, 2.2, 0.14, 0.72)]
    for x0, spot, title in ((1.4, many, "after 30 seconds"), (7.6, few, "after 5 seconds")):
        card(c, x0, 0.9, x0 + 4.4, 5.0, fill="#FBFAF5")
        for u, v, r, pale in spot:
            c.circle((x0 + u, 0.9 + v), r, color=None, fill=tint(INK, pale), layer=MARK)
        words(c, x0 + 2.2, 5.45, title)
        c.point((x0 + 0.22, 1.12), color=WARM, r=1.5)
    way(c, (1.62, 0.55), (3.4, 0.55), color=GREY)
    words(c, 3.6, 0.55, "first liquid", pos="right", color=GREY)
    way(c, (1.05, 1.12), (1.05, 2.9), color=GREY)
    words(c, 0.2, 3.5, "second", pos="right", color=GREY)
    words(c, 0.2, 3.1, "liquid", pos="right", color=GREY)
    c.segment((8.5, 1.5), (9.6, 0.62), color=GREY, width=0.7)
    words(c, 9.7, 0.55, "one is much darker", pos="right")


@figure("p10-09-first-substance", size=(FULL, 2.6), aspect="auto", kind="graph", alt="Three curves for the shares of the mark over 60 seconds. The first substance starts at 100 percent and falls to 20. The second starts at zero, has its top of 44 percent near 30 seconds and falls to 39. The third starts flat at zero and rises to 41 percent.")
def first(c):
    """P10, Chapter 9, fig:fol-first-substance."""
    page(c, FULL, 2.6)
    p = Plot(c, (1.2, 1.05, 11.4, 5.75), (0, 60), (0, 100))
    p.axes(range(0, 61, 10), (0, 25, 50, 75, 100), "time after the mark, s", "share of the whole mark, percent")
    t = np.linspace(0, 60, 241)
    y = 100 * np.array([pools.three(u) for u in t])
    for k, (col, name) in enumerate(((BELL, "first"), (WARM, "second"), (SILENT, "third"))):
        p.points(t, y[:, k], color=col, width=1.9)
        u = np.array([5, 10, 30, 60])
        p.dots(u, [100 * pools.three(v)[k] for v in u], r=2.0, color=col, hollow=True)
        words(c, 11.6, p.at(0, y[-1, k] + (0, -3.0, 3.0)[k])[1], name, pos="right", color=col)
    p.text(58, 90, "model", color=GREY, pos="left")


def chain(c, x, y, n, step=0.72, marked=(), left_p=False, right_p=False):
    """A row of carbon atoms, with a phosphate at an end."""
    c.segment((x - (0.72 if left_p else 0), y), (x + step * (n - 1) + (0.72 if right_p else 0), y), color=INK, width=1.5, layer=FILL)
    for k in range(n):
        ball(c, x + step * k, y, "C", k in marked)
    for on, u in ((left_p, x - 0.72), (right_p, x + step * (n - 1) + 0.72)):
        if on:
            c.circle((u, y), 0.25, color="#D97706", fill="#FDE68A", width=1.1, layer=MARK)
            words(c, u, y, "P")


def ball(c, x, y, letter, marked=False):
    if marked:
        c.circle((x, y), 0.34, color=BELL, fill=tint(BELL, 0.8), width=1.1, layer=MARK)
    c.circle((x, y), 0.23, color=BELL if marked else GREY, fill=tint(BELL, 0.6) if marked else "#E5E7EB", width=1.0, layer=MARK)
    words(c, x, y, letter)


@figure("p10-09-three-carbons-from-five-and-one", size=(FULL, 2.35), aspect="auto", kind="structure", alt="On the left a chain of five carbon atoms with a phosphate at each end, and one marked carbon atom of carbon dioxide above the second carbon atom. An arrow leads to two equal chains of three carbon atoms on the right, each with one phosphate. The end atom of the upper chain is marked.")
def five_and_one(c):
    """P10, Chapter 9, fig:fol-five-and-one."""
    page(c, FULL, 2.35)
    chain(c, 1.15, 2.7, 5, left_p=True, right_p=True)
    ball(c, 1.87, 4.4, "C", True)
    words(c, 2.4, 4.4, "marked carbon dioxide", pos="right", color=BELL)
    way(c, (1.87, 3.95), (1.87, 3.15), color=BELL)
    c.segment((2.23, 3.3), (2.23, 2.1), color="#B91C1C", width=1.2, dash="dashed")
    words(c, 2.23, 1.75, "breaks here", color="#B91C1C")
    words(c, 2.6, 0.9, "ribulose bisphosphate")
    way(c, (5.7, 2.9), (7.1, 2.9))
    chain(c, 8.9, 4.4, 3, left_p=True, marked=(2,))
    chain(c, 8.9, 2.3, 3, left_p=True)
    for y in (4.4, 2.3):
        words(c, 11.0, y, "acid end", pos="right", color=GREY)
    words(c, 9.9, 3.45, "with the mark", color=BELL)
    words(c, 9.9, 1.55, "without it", color=GREY)
    words(c, 9.9, 0.9, "two of phosphoglyceric acid")
    words(c, 6.4, 5.5, "5 + 1 = 6 = 3 + 3")


@figure("p10-09-check-who-is-first", size=(FULL, 2.5), aspect="auto", kind="graph", alt="Three curves for the shares of the mark in K, L and M over 60 seconds. K starts at 100 percent and falls. L starts at zero with a slope, has a top near 16 seconds and falls. M starts flat at zero and is the largest after 40 seconds.")
def who(c):
    """P10, Chapter 9, fig:fol-check-first."""
    page(c, FULL, 2.5)
    p = Plot(c, (1.2, 1.05, 11.8, 5.45), (0, 60), (0, 100))
    for x in range(10, 61, 10):
        p.upright(x, color=PALE, width=0.6, dash="solid")
    p.axes(range(0, 61, 10), (0, 25, 50, 75, 100), "time after the mark, s", "share of the whole mark, percent")
    t = np.linspace(0, 60, 241)
    y = 100 * np.array([pools.three(u, 6.0, 14.0) for u in t])
    for k, (name, dash, col) in enumerate((("K", "solid", BELL), ("L", "dashed", WARM), ("M", "solid", SILENT))):
        p.points(t, y[:, k], color=col, width=1.9, dash=dash)
        words(c, 12.0, p.at(0, y[-1, k])[1], "\\textit{" + name + "}", pos="right", color=col)
