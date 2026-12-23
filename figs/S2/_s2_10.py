"""Shared by the figures of S2, Chapter 10: fruit fresh and dry, slices on their line, bread, a balance, a plant, a rack."""

import math

import numpy as np
from _s2 import INK, WATER, WATER_EDGE, box, drop, oval, spline, tube

GRAPE, RAISIN, PLUM, PRUNE = ("#A9C95A", "#5F7A2A"), ("#96603A", "#4A2A16"), ("#7B4FA0", "#3E2456"), ("#4A2E3E", "#23141D")
GREEN, STALK = "#6DB868", "#2F6B38"


def mix(p, q, k):
    """The colour between p and q: k = 0 gives p, k = 1 gives q."""
    u, v = ([int(s[i:i + 2], 16) for i in (1, 3, 5)] for s in (p, q))
    return "#" + "".join(f"{round(a + k * (b - a)):02X}" for a, b in zip(u, v, strict=True))


def fruit(a, p, r, colours, dry=0.0, turn=0.0):
    """A round fruit with its middle at p. `dry` from 0 to 1: folds in the skin."""
    q = a.sub(p, r, turn)
    t = np.linspace(0, 2 * math.pi, 72, endpoint=False)
    k = 1 - 0.09 * dry * (1 + np.sin(9 * t)) / 2 - 0.05 * dry * (1 + np.sin(5 * t + 1)) / 2
    q.shape(np.stack([1.0 * k * np.cos(t), (0.9 - 0.12 * dry) * k * np.sin(t)], axis=1), colours[0], colours[1], 1.2)
    if dry < 0.5:
        q.stroke([(-0.55, 0.2), (-0.45, 0.45), (-0.2, 0.6)], "#FFFFFF", 2.0 * min(1.5, 1 + 0.3 * r))
    if dry:
        small = q.size < 0.45                                # a small fruit has fewer and thinner folds
        for x, y, w in ((-0.25, 0.3, 0.32), (0.2, -0.22, 0.38)) if small else ((-0.4, 0.3, 0.3), (0.3, 0.38, 0.3), (0.05, -0.02, 0.4), (-0.45, -0.3, 0.25), (0.42, -0.3, 0.3)):
            q.stroke([(x - w, y - 0.05), (x - 0.2 * w, y + 0.09), (x + 0.4 * w, y - 0.03), (x + w, y + 0.07)], colours[1], (0.9 + 0.7 * dry) * (0.62 if small else 1.0))


def dish(a, colour="#8FB2DE", line="#3D66A8"):
    """The front of a bowl that nobody can look through, 2.6 units wide and 1.1 high, on the line y = 0. Draw first what lies in it."""
    side = spline([(1.3, 1.0), (1.18, 0.5), (0.75, 0.08), (0.0, 0.0), (-0.75, 0.08), (-1.18, 0.5), (-1.3, 1.0)], closed=False)
    front = [(x, 1.0 - 0.2 * math.sqrt(max(0.0, 1 - (x / 1.3) ** 2))) for x in np.linspace(-1.3, 1.3, 30)]
    a.shape([*side, *front], colour, line, 1.4)


def hollow(a, colour="#6F95C6", line="#3D66A8"):
    """The inside of the bowl of dish(). Draw it first of all."""
    a.shape(oval((0, 1.0), 1.3, 0.2), colour, line, 1.4)


def slice_of(a, dry=0.0):
    """A ring of apple from above, one unit from the middle to the edge when it is fresh. `dry` from 0 to 1: smaller, darker, with waves."""
    t = np.linspace(0, 2 * math.pi, 90, endpoint=False)
    r = (1 - 0.27 * dry) * (1 + 0.035 * dry * np.sin(7 * t) + 0.02 * dry * np.sin(4 * t + 1))
    ring = np.stack([r * np.cos(t), r * np.sin(t)], axis=1)
    a.shape(ring, mix("#D8392F", "#94342A", dry), INK, 1.1)
    a.shape(0.91 * ring, mix("#FBF1CE", "#DDB878", dry), None)
    k = 0.24 * (1 - 0.15 * dry)
    a.shape([(k * (1 + 0.18 * math.cos(5 * s)) * math.cos(s), k * (1 + 0.18 * math.cos(5 * s)) * math.sin(s)) for s in t], "#FFFFFF", mix("#C9A968", "#8A6A3A", dry), 1.1)
    if dry:
        for s in range(0, 360, 45):
            u = math.radians(s + 12)
            a.stroke([(0.42 * math.cos(u), 0.42 * math.sin(u)), ((0.5 + 0.1 * dry) * math.cos(u + 0.12), (0.5 + 0.1 * dry) * math.sin(u + 0.12))], "#A97F45", 1.1, soft=False)


def line_of(a):
    """The line of a pencil round a fresh slice."""
    a.shape(oval((0, 0), 1.05, 1.05, n=80), "#FFFFFF", None)
    a.stroke([*oval((0, 0), 1.05, 1.05, n=80), (1.05, 0.0)], "#3B4A6B", 1.9, soft=False)


def bread(a, dry=False):
    """A slice of bread that stands: 2 units wide and 1.9 high, on the line y = 0."""
    p = spline([(-0.78, 0.0), (0.78, 0.0), (0.82, 1.0), (1.02, 1.35), (0.8, 1.78), (0.0, 1.9), (-0.8, 1.78), (-1.02, 1.35), (-0.82, 1.0)])
    if dry:
        p = [(x * 0.95, 0.96 * y + 0.05 * x * x) for x, y in p]
    a.shape(p, "#B9773A" if not dry else "#A5713F", "#6B3F1A", 1.3)
    m = np.asarray(p).mean(axis=0)
    a.shape(m + 0.88 * (np.asarray(p) - m), "#F9E7BF" if not dry else "#E6CC98", None)
    for x, y, r in ((-0.4, 0.5, 0.07), (0.2, 0.35, 0.05), (0.45, 0.9, 0.08), (-0.15, 1.05, 0.06), (-0.5, 1.4, 0.06), (0.25, 1.45, 0.07), (0.0, 0.7, 0.04)):
        a.dot((x, y), r, "#E9CC94" if not dry else "#C9A562")
    if dry:
        for q in ([(-0.6, 1.2), (-0.3, 1.05), (-0.2, 0.75), (0.05, 0.55)], [(0.7, 1.3), (0.5, 1.12), (0.42, 0.8)], [(-0.5, 0.2), (-0.35, 0.35), (-0.4, 0.55)]):
            a.stroke(q, "#8A6230", 1.4, soft=False)


def balance(a, down=0.0, w=2.6):
    """A balance on the line y = 0, 4 units high. The left pan goes `down` units and the right pan goes up as much. Gives the two pans."""
    a.shape(box(-1.0, 0.0, 1.0, 0.25, 0.08), "#8C96A3", "#46505C", 1.2)
    a.shape(box(-0.1, 0.25, 0.1, 3.75, 0.04), "#BFC8D2", "#46505C", 1.2)
    out = []
    for x, d in ((-w, -down), (w, down)):
        for s in (-1, 1):
            a.stroke([(x, 3.7 + d), (x + 1.15 * s, 1.35 + d)], "#46505C", 1.3, soft=False)
        out.append(a.sub((x, 1.35 + d)))
    a.stroke([(-w, 3.7 - down), (w, 3.7 + down)], "#46505C", 6.0, soft=False)
    a.dot((0, 3.7), 0.17, "#F6C34C", "#46505C", 1.2)
    for q in out:
        q.shape([*[(x, 0.0) for x in (-1.3, 1.3)], *[(1.3 * math.cos(t), -0.32 * math.sin(t)) for t in np.linspace(0, math.pi, 24)]], "#DCE3EA", "#46505C", 1.3)
    return out


def plant(a, up=1.0):
    """A plant in a pot, 3.4 units high when it stands. up = 0: it hangs over the edge of the pot."""
    a.shape(oval((0, 1.12), 0.78, 0.13), "#6B4A2C" if up > 0.5 else "#A58A63", "#4A3420", 1.1)
    for s, h, w in ((-1, 2.5, 0.85), (1, 2.3, 0.95), (-1, 3.05, 0.3), (1, 3.0, 0.4)):
        if up > 0.5:
            p = [(0.1 * s, 1.12), (0.18 * s + 0.2 * w * s, 0.55 * h + 0.6), (w * s, h)]
            t = math.degrees(math.atan2(p[2][1] - p[1][1], p[2][0] - p[1][0])) - 90
        else:
            p = [(0.1 * s, 1.12), (0.35 * w * s + 0.2 * s, 0.35 * h + 0.95), (0.75 * w * s + 0.42 * s, 0.24 * h + 0.92), (w * s + 0.45 * s, 0.85 + 0.12 * (h - 2.5))]
            t = 180 + 12 * s
        a.stroke(p, STALK if up > 0.5 else "#7C8A3E", 2.8)
        b = a.sub(p[-1], 1.0, t)
        b.shape(spline([(0, -0.05), (0.26, 0.25), (0.22, 0.6), (0, 0.95), (-0.22, 0.6), (-0.26, 0.25)]), GREEN if up > 0.5 else "#A9B25A", STALK if up > 0.5 else "#6B7430", 1.2)
        b.stroke([(0, 0.0), (0, 0.75)], STALK if up > 0.5 else "#6B7430", 1.0, soft=False)
    a.shape([(-0.62, 0.0), (0.62, 0.0), (0.82, 0.95), (-0.82, 0.95)], "#CF7A4B", "#7A3E1E", 1.3)
    front = [(x, 1.12 - 0.13 * math.sqrt(max(0.0, 1 - (x / 0.9) ** 2))) for x in np.linspace(-0.9, 0.9, 20)]
    a.shape([(-0.9, 0.86), (0.9, 0.86), *front[::-1]], "#DB8A5C", "#7A3E1E", 1.3)


def can_of_water(a):
    """A watering can with its spout to the left, 2.2 units wide, its body on the line y = 0."""
    a.stroke([(0.75, 1.0), (1.35, 0.95), (1.3, 0.25), (0.72, 0.2)], "#2F6F8F", 4.4)
    a.shape(tube([(-0.55, 0.35), (-1.05, 0.85), (-1.45, 1.15)], 0.32, 0.22), "#5BA3C4", "#2F6F8F", 1.3)
    a.shape(box(-0.65, 0.0, 0.8, 1.15, 0.12), "#5BA3C4", "#2F6F8F", 1.4)
    a.shape(tube([(-1.4, 1.05), (-1.62, 1.38)], 0.5), "#8CC3DC", "#2F6F8F", 1.2)


def cucumber(a):
    """A cucumber that lies, 2.6 units wide, with a cut end on the right. Its middle is at (0, 0.4)."""
    a.shape(spline([(-1.25, 0.35), (-1.1, 0.72), (-0.3, 0.86), (0.6, 0.82), (1.1, 0.78), (1.1, 0.06), (0.5, 0.0), (-0.4, 0.02), (-1.1, 0.08)]), "#4F9A4A", "#22552A", 1.3)
    for y in (0.24, 0.46, 0.66):
        a.stroke([(-1.0, y), (-0.2, y + 0.03), (0.8, y)], "#7DBB6E", 1.6)
    a.shape(oval((1.08, 0.42), 0.2, 0.37), "#DDF0C2", "#22552A", 1.2)
    for y in (0.25, 0.42, 0.59):
        a.dot((1.08, y), 0.045, "#B6D491")


def pasta(a):
    """Five dry tubes of pasta in a heap, 2.4 units wide."""
    for x, y, t in ((-0.7, 0.16, 6), (0.6, 0.16, -8), (-0.05, 0.2, 38), (-0.3, 0.5, -12), (0.45, 0.52, 16)):
        q = a.sub((x, y), 1.0, t)
        q.shape([(-0.55, -0.14), (0.4, -0.14), (0.58, 0.14), (-0.37, 0.14)], "#F4D27A", "#9A6A1E", 1.2)
        for u in (-0.05, 0.05):
            q.stroke([(-0.42, u), (0.44, u)], "#D9A93F", 1.0, soft=False)


def wood(a):
    """A block of wood, 2.2 units wide."""
    a.made([(-1.0, 0.0), (1.0, 0.0), (1.0, 0.75), (-1.0, 0.75)], "wood", 0)
    a.shape([(-1.0, 0.75), (1.0, 0.75), (1.25, 1.05), (-0.75, 1.05)], "#EBC795", "#7A4B22", 1.2)
    a.shape([(1.0, 0.0), (1.25, 0.3), (1.25, 1.05), (1.0, 0.75)], "#C08F55", "#7A4B22", 1.2)


def paper(a):
    """Two sheets of paper that lie on each other, 2 units wide."""
    for x, y, t in ((0.1, 0.05, -7), (0.0, 0.1, 5)):
        a.sub((x, y), 1.0, t).shape([(-0.9, 0.0), (0.75, 0.0), (0.9, 1.15), (-0.7, 1.15)], "#FFFFFF", "#5B6472", 1.2)


def dry_leaf(a):
    """A brown leaf with a rolled edge, 2.4 units high."""
    a.shape(spline([(0, 0.35), (0.42, 0.72), (0.38, 1.05), (0.58, 1.45), (0.2, 1.8), (0.12, 2.3), (-0.22, 1.85), (-0.6, 1.6), (-0.36, 1.1), (-0.52, 0.75)]), "#B07A3C", "#5F3B17", 1.4)
    a.stroke([(0.05, 0.0), (0, 0.5), (0.04, 1.2), (0.08, 2.1)], "#5F3B17", 2.0)
    for y in (0.8, 1.2, 1.6):
        for x in (-1, 1):
            a.stroke([(0.02, y), (0.3 * x, y + 0.2)], "#5F3B17", 1.0, soft=False)


def rack(a, papers=True):
    """A wire rack seen a little from above, 4 units wide, with baking paper on it. Its middle is at (0, 0)."""
    p = [(-2.0, -0.85), (2.0, -0.85), (1.65, 0.85), (-1.65, 0.85)]
    for x in (-1.85, 1.85):
        a.stroke([(x, -0.85), (x, -1.1)], "#46505C", 3.0, soft=False)
    a.shape(p, "#F4F6F8", None, opacity=0.5)
    for k in np.linspace(-1, 1, 15):
        a.stroke([(2.0 * k, -0.85), (1.65 * k, 0.85)], "#7E8894", 1.3, soft=False)
    a.stroke([*p, p[0]], "#46505C", 2.6, soft=False)
    if papers:
        a.shape([(-1.75, -0.7), (1.75, -0.7), (1.47, 0.7), (-1.47, 0.7)], "#EAD2A6", "#A57F49", 1.1)


def lying(a, dry=0.0):
    """A slice that lies on a table and is seen a little from the side."""
    slice_of(a.sub(warp=lambda x, y: (x, 0.55 * y)), dry)


def forehead(a, n=3):
    """Drops of sweat on the face of a person."""
    for k in range(n):
        drop(a, ((-0.72, 5.32), (0.74, 5.28), (0.0, 5.5))[k], 0.11)


def running_legs(a, trousers="#7C8595", shoe="#E4483C"):
    """The legs of a child that runs to the right. Draw them before the person."""
    for q, foot in (([(-0.25, 1.9), (-0.75, 1.1), (-1.6, 0.95)], (-1.75, 0.95, 60)), ([(0.3, 1.9), (0.95, 1.2), (0.85, 0.35)], (0.95, 0.12, 0))):
        a.shape(tube(q, 0.66, 0.5), trousers)
        a.sub(foot[:2], 1.0, -foot[2]).shape(spline([(-0.3, -0.1), (-0.28, 0.2), (0.05, 0.3), (0.42, 0.1), (0.42, -0.1)]), shoe)


def cup(a):
    """A yellow plastic cup, 1 unit high, with its middle at (0, 0)."""
    a.shape([(-0.36, -0.5), (0.36, -0.5), (0.46, 0.5), (-0.46, 0.5)], "#F6D465", "#8A6A1E", 1.3)
    a.shape(oval((0, 0.5), 0.46, 0.12), WATER, WATER_EDGE, 1.1)


def filled(a, p, rx, ry, k, colour=WATER, line=WATER_EDGE):
    """An oval that is full up to the part k of its height, with a flat top."""
    y = p[1] - ry + 2 * ry * k
    if k >= 1:
        a.shape(oval(p, rx, ry), colour, line, 1.0)
    elif k > 0:
        q = [(u, min(v, y)) for u, v in oval(p, rx, ry, n=80)]
        a.shape(q, colour, line, 1.0)
