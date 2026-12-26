"""Shared by the figures of M1, Chapter 11: the hands of a chain as a word of u and d, the two laws of the pattern, the measured samples, and
polypropylene in space. Run the file to check the numbers that the chapter prints.

    hands("site", 20, lots)            # "uuuuuuduuu...", one hand for each methyl group
    dyads("uudu")                      # "mrr"
    pentad(sigma(0.870))               # 0.793
    comb(c, 1, 2, "uudu")              # the chain seen from its edge
    flat(c, 1, 2, "uudu")              # the zigzag with wedges
    ball_chain(c, atoms, at, turn, tilt)
"""

import csv
import math
from pathlib import Path

import numpy as np
from _m1 import CRYSTAL, GREY, LOOSE, ONE, RIGHT, STRUT, THREE, TWO, WRONG, box, cross, hook, link, page, says, tint, unit, walk
from chb.figlib import physics as ph
from chb.figlib.tikz import FILL, MARK

DATA = Path(__file__).resolve().parents[2] / "data/M1/polypropylene-hands/extract"
UP, DOWN = ONE, TWO                                     # a methyl group toward you, and one away from you


def rows(name):
    with open(DATA / name, newline="") as f:
        return [{k: (float(v) if v and k not in ("sample", "family", "paper", "catalyst") else v) for k, v in r.items()} for r in csv.DictReader(f)]


TRIADS, OTHERS = rows("triads.csv"), rows("others.csv")

# ---------------------------------------------------------------------------------------------- the two laws
# Twenty lots, the same in the moving figure coin-or-pattern. An error of the site or of the end comes when the lot is below 0.1.
LOTS = [0.7, 0.44, 0.12, 0.02, 0.85, 0.21, 0.93, 0.65, 0.98, 0.8, 0.39, 0.09, 0.35, 0.69, 0.45, 0.66, 0.71, 0.25, 0.69, 0.93]


def hands(rule, n, lots=LOTS, error=0.1):
    """n hands by one of three rules. coin: each hand is thrown. site: each one is u but for an error. end: each one is as the one before
    but for an error."""
    out = "u"
    for x in lots[: n - 1]:
        if rule == "coin":
            out += "u" if x < 0.5 else "d"
        elif rule == "site":
            out += "d" if x < error else "u"
        elif rule == "end":
            out += {"u": "d", "d": "u"}[out[-1]] if x < error else out[-1]
        else:
            raise ValueError(rule)
    return out


def dyads(word):
    return "".join("m" if a == b else "r" for a, b in zip(word, word[1:], strict=False))


def triads(word):
    """How many mm, mr (with rm) and rr stand in a word of hands."""
    d = dyads(word)
    two = [d[k:k + 2] for k in range(len(d) - 1)]
    return two.count("mm"), two.count("mr") + two.count("rm"), two.count("rr")


def site_test(mm, mr, rr):
    return 2 * rr / mr


def end_test(mm, mr, rr):
    return 4 * mm * rr / mr**2


def sigma(mm):
    """The share of the right hand at a site that gives this share of mm."""
    return (1 + math.sqrt(1 - 4 * (1 - mm) / 3)) / 2


def pentad(s):
    return s**5 + (1 - s)**5


# ---------------------------------------------------------------------------------------------- words, boxes, axes
def words(c, x, y, text, colour="ink", pos="center", **kw):
    kw.setdefault("gap", 0)
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, **kw)


def lines(c, x, y, rows_, colour="ink", pos="center", leading=0.42):
    for k, t in enumerate(rows_):
        words(c, x, y - k * leading, t, colour, pos)


def panel(c, x0, y0, x1, y1, colour="muted", k=0.94, width=0.8):
    c.rounded_rect(x0, y0, x1, y1, 0.12, fill=tint(colour, k), color=colour, width=width, layer=FILL)


def graph(c, xr, yr, box_, xt, yt, x="", y="", xl=None, yl=None, down=0.8, up=0.3, grid=True, **kw):
    f = ph.Frame(c, xr, yr, box=box_, **kw)
    f.axes("", "", "", "", xticks=xt, yticks=yt, xticklabels=xl, yticklabels=yl, over=0.15, grid=grid)
    x0, y0, x1, y1 = box_
    if x:
        words(c, (x0 + x1) / 2, y0 - down, x)
    if y:
        words(c, x0 - 0.1, y1 + up, y, pos="above right")
    return f


def mark(c, p, kind="circle", colour=ONE, r=0.12):
    """A measured point: circle, open, square or triangle."""
    x, y = p
    if kind == "circle":
        c.circle(p, r, fill=colour, color=colour, width=0.6, layer=MARK)
    elif kind == "open":
        c.circle(p, r, fill="white", color=colour, width=1.4, layer=MARK)
    elif kind == "square":
        c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill=colour, color=colour, width=0.6, layer=MARK)
    else:
        c.polygon([(x - 1.15 * r, y - 0.8 * r), (x + 1.15 * r, y - 0.8 * r), (x, y + 1.2 * r)], fill="white", color=colour, width=1.4, layer=MARK)


# ---------------------------------------------------------------------------------------------- chains on paper
def tip(c, p, hand, r=0.1):
    """A methyl group: a full bead for u, an open one with a dot for d."""
    if hand == "u":
        c.circle(p, r, fill=UP, color=UP, width=0.6)
    else:
        c.circle(p, r, fill="white", color=DOWN, width=1.1)
        c.circle(p, 0.3 * r, fill=DOWN, color=DOWN, width=0.4)


def comb(c, x, y, word, step=0.42, high=0.4, r=0.1, colour="ink", tails=True):
    """The flat chain seen from its edge: a line, and a methyl group up or down at each unit. Gives the x of the units."""
    xs = [x + k * step for k in range(len(word))]
    c.segment((xs[0] - (0.5 * step if tails else 0), y), (xs[-1] + (0.5 * step if tails else 0), y), color=colour, width=1.6)
    for q, h in zip(xs, word, strict=True):
        s = 1 if h == "u" else -1
        c.segment((q, y), (q, y + s * high), color=colour, width=1.0)
        tip(c, (q, y + s * high), h, r)
    return xs


def letters(c, xs, y, word):
    """m or r between two neighbours."""
    for a, b, d in zip(xs, xs[1:], dyads(word), strict=False):
        words(c, (a + b) / 2, y, f"${d}$", colour=UP if d == "m" else WRONG)


def flat(c, x, y, word, bond=0.5, group="", colour="ink", wrong=()):
    """The zigzag of the chain in the plane of the page. Each upper corner has a methyl group: a full wedge comes toward you, a bond of
    dashes goes away. wrong are the places that get a ring. Gives the upper corners."""
    dx, dy = bond * math.cos(math.pi / 6), bond / 2
    way, tops = [(x - dx, y)], []
    for k in range(len(word)):
        tops.append((x + 2 * k * dx, y + dy))
        way += [tops[-1], (x + (2 * k + 1) * dx, y)]
    c.path(way, color=colour, width=1.0)
    for k, ((a, b), h) in enumerate(zip(tops, word, strict=True)):
        top = b + 0.95 * bond
        if h == "u":
            c.polygon([(a, b), (a - 0.13 * bond, top), (a + 0.13 * bond, top)], fill=UP, color=UP, width=0.4)
        else:
            for j in range(1, 7):
                w = 0.13 * bond * j / 6
                c.segment((a - w, b + 0.95 * bond * j / 6), (a + w, b + 0.95 * bond * j / 6), color=DOWN, width=0.9)
        if group:
            words(c, a, top + 0.2, group)
        if k in wrong:
            c.circle((a, b + 0.5 * bond), 0.55 * bond, color=WRONG, width=1.5)
    return tops


# ---------------------------------------------------------------------------------------------- the chain in space, in units of 1 angstrom
STEP, RISE = 1.277, 0.861                               # one bond of the flat zigzag along the chain, and its height
OUT, SIDE = 1.54 * math.cos(math.radians(54.75)), 1.54 * math.sin(math.radians(54.75))


def flat_atoms(word):
    """The flat chain in space, as (kind, place): c for a carbon atom of the chain, u and d for a methyl group. The chain runs along x,
    its zigzag stands in the plane of x and y, and the methyl groups are in front of it or behind it. Hydrogen is left out."""
    n = 2 * len(word) + 1
    line = [np.array([(k - (n - 1) / 2) * STEP, RISE * ((k % 2) - 0.5), 0.0]) for k in range(n)]
    out = [("c", p) for p in line]
    out += [(h, line[2 * k + 1] + np.array([0, OUT, SIDE if h == "u" else -SIDE])) for k, h in enumerate(word)]
    return out, [(k, k + 1) for k in range(n - 1)] + [(2 * k + 1, n + k) for k in range(len(word))]


def next_atom(a, b, c_, length, angle, torsion):
    """The place of an atom from the three before it."""
    t, w = math.radians(angle), math.radians(torsion)
    bc = (c_ - b) / np.linalg.norm(c_ - b)
    n = np.cross(b - a, bc)
    n /= np.linalg.norm(n)
    m = np.cross(n, bc)
    return c_ + length * (-math.cos(t) * bc + math.sin(t) * math.cos(w) * m + math.sin(t) * math.sin(w) * n)


def helix_atoms(units, angle=114.0, side=1):
    """The isotactic chain as a helix: the bonds turn by 180 and 60 degrees in turn. The axis is x. Methyl groups are all of one hand."""
    line = [np.array([0.0, 0, 0]), np.array([1.54, 0, 0]), np.array([1.54 - 1.54 * math.cos(math.radians(angle)), 1.54 * math.sin(math.radians(angle)), 0])]
    for k in range(2 * units - 2):
        line.append(next_atom(*line[-3:], 1.54, angle, 180 if k % 2 else 60))
    line = np.array(line)
    ax = line[-1 - 6 * ((len(line) - 1 - 1) // 6)], line[-1]
    ax = (ax[1] - ax[0]) / np.linalg.norm(ax[1] - ax[0])
    best = None
    for start in (0, 1):                                # the methyl groups stand on the odd or on the even corners, on one of two sides
        for s in (1, -1):
            groups = []
            for k in range(1 + start, len(line) - 1, 2):
                u, v = line[k] - line[k - 1], line[k] - line[k + 1]
                out = u / np.linalg.norm(u) + v / np.linalg.norm(v)
                out /= np.linalg.norm(out)
                across = np.cross(line[k + 1] - line[k], line[k - 1] - line[k])
                across /= np.linalg.norm(across)
                groups.append((k, line[k] + OUT * out + s * SIDE * across))
            near = min(np.linalg.norm(p - q) for k, p in groups for j, q in enumerate(line) if abs(j - k) > 2)
            near = min([near] + [np.linalg.norm(p - q) for i, (k, p) in enumerate(groups) for _, q in groups[i + 1:]])
            if best is None or near > best[0]:
                best = (near, groups)
    groups = best[1]
    z = ax                                              # turn the axis to x
    x = np.cross(z, [0, 0, 1.0])
    x /= np.linalg.norm(x)
    frame = np.array([z, x, np.cross(z, x)])
    allp = np.vstack([line, [p for _, p in groups]]) @ frame.T
    core = line[: 6 * (len(line) // 6)] @ frame.T
    allp -= [allp[:, 0].mean(), core[:, 1].mean(), core[:, 2].mean()]
    n = len(line)
    atoms = [("c", p) for p in allp[:n]] + [("u", p) for p in allp[n:]]
    return atoms, [(k, k + 1) for k in range(n - 1)] + [(k, n + i) for i, (k, _) in enumerate(groups)], best[0]


def turned(p, turn, tilt):
    """A place after a turn about the axis x and a tilt about the axis up, both in degrees. x is to the right, y up, z toward you."""
    a, b = math.radians(turn), math.radians(tilt)
    x, y, z = p
    y, z = y * math.cos(a) - z * math.sin(a), y * math.sin(a) + z * math.cos(a)
    return np.array([x * math.cos(b) + z * math.sin(b), y, -x * math.sin(b) + z * math.cos(b)])


LOOK = {"c": ("#4B5563", 0.36), "u": (UP, 0.62), "d": (DOWN, 0.62)}


def ball_chain(c, atoms, bonds, at, turn=0.0, tilt=0.0, scale=0.3, look=LOOK):
    """Balls and sticks, the far ones first. A group d is an open ball with a dot, so that it reads in grey."""
    pts = [turned(p, turn, tilt) for _, p in atoms]
    todo = [(p[2], "atom", k) for k, p in enumerate(pts)] + [((pts[a][2] + pts[b][2]) / 2 - 0.05, "bond", (a, b)) for a, b in bonds]

    def place(p):
        return at[0] + scale * p[0], at[1] + scale * p[1]

    far, close = min(p[2] for p in pts), max(p[2] for p in pts)
    for z, what, k in sorted(todo, key=lambda t: t[0]):
        pale = 0.0 if close - far < 0.5 else 0.45 * (close - z) / (close - far)
        if what == "bond":
            a, b = place(pts[k[0]]), place(pts[k[1]])
            c.segment(a, b, color="white", width=3.6)
            c.segment(a, b, color=tint("#4B5563", pale), width=2.0)
        else:
            colour, r = look[atoms[k][0]]
            p = place(pts[k])
            if atoms[k][0] == "d":
                c.circle(p, scale * r, fill="white", color=tint(colour, pale), width=1.6)
                c.circle(p, 0.35 * scale * r, fill=tint(colour, pale), color=tint(colour, pale), width=0.4)
            else:
                c.circle(p, scale * r, fill=tint(colour, pale), color="white", width=0.6)
    return [place(p) for p in pts]


# ---------------------------------------------------------------------------------------------- shares as bars
def shares(c, x, y, wide, high, three, names=True):
    """One bar of the shares of mm, mr and rr: full, half pale, hatched by a line of dots."""
    at = x
    for k, (v, colour, pale) in enumerate(zip(three, (UP, THREE, DOWN), (0.25, 0.6, 0.8), strict=True)):
        w = wide * v / sum(three)
        c.polygon([(at, y), (at + w, y), (at + w, y + high), (at, y + high)], fill=tint(colour, pale), color=colour, width=0.9)
        if names:
            words(c, at + w / 2, y + high / 2, names[k] if isinstance(names, (list, tuple)) else ("$mm$", "$mr$", "$rr$")[k], colour="white" if k == 0 else "ink")
        at += w


if __name__ == "__main__":
    for r in TRIADS:
        t = r["mm"], r["mr"], r["rr"]
        s = sigma(t[0] / 100)
        print(r["sample"], round(site_test(*t), 2), round(end_test(*t), 1), round(s, 4), round(pentad(s), 3), r["mmmm"], r["melting"])
    a, b, near = helix_atoms(9)
    P = np.array([p for k, p in a if k == "c"])
    print("three units along the axis", [round(float(P[k + 6][0] - P[k][0]), 2) for k in range(0, 9)], "closest", round(near, 2))
    print("round the axis", [round(math.degrees(math.atan2(p[2], p[1]))) for k, p in a if k == "u"])
    for rule in ("coin", "site", "end"):
        w = hands(rule, 21)
        print(rule, w, dyads(w), triads(w))
