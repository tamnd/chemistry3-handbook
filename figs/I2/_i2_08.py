"""Shared by the figures of I2, Chapter 8: clouds with a sign on the metal and on the ligands, how well they fit, and the ladder of levels.

    scene(c, (3.0, 2.0), 1.1, "x2-y2", sums()["x2-y2"], turn=-90, tilt=90)      # the clover leaf and four ligand clouds that fit it
    scene(c, (3.0, 2.0), 1.1, "xy", {}, pis=beside("xy"))                       # the same with p clouds of the ligands beside the bond
    ladder(c, 6.0, 0.6, electrons=15)                                           # the levels of a complex with its electrons

Plus is dark with a plus sign, minus is pale with a minus sign. The fits are worked out from the angular parts of the functions: along the
bond the cloud of the metal in the direction of the ligand, beside the bond its slope there. Nothing is measured here. The heights in the
ladder show the order and are not to scale. Run the file to check it.
"""

import math

import numpy as np
from _i2 import (
    AIMS,
    BETWEEN,
    DISC,
    INSIDE,
    METAL,
    OUTSIDE,
    RIGHT,
    WRONG,
    cross,
    fill,
    hook,
    page,
    tint,
)
from _i2_04 import (
    AMPLITUDE,
    FIVE,
    FOUR,
    GREY,
    RING,
    SIX,
    TEX,
    _lobe,
    _ring,
    d,
    formula,
    panel,
    seen,
)
from _i2_04 import LOBES as D_LOBES
from _i2_complex import centre
from _i2_symmetry import SIGMA, fall
from chb.figlib import boxes
from chb.figlib.tikz import FILL

KINDS = {"donor": "#C2410C", "none": "#475569", "acceptor": "#0F6868"}          # what a ligand does beside the bond; always with a word
FLOOR = "#1D4ED8"                                                                # the six low levels that hold the electrons of the ligands
WAVES = {**AMPLITUDE, "s": lambda x, y, z: 1.0, "px": lambda x, y, z: x, "py": lambda x, y, z: y, "pz": lambda x, y, z: z}
LOBES = {**D_LOBES, "px": ((1, 0, 0), (-1, 0, 0)), "py": ((0, 1, 0), (0, -1, 0)), "pz": ((0, 0, 1), (0, 0, -1))}
NAME = {"s": "s", "px": r"p_{x}", "py": r"p_{y}", "pz": r"p_{z}", **{k: rf"d_{{{v}}}" for k, v in TEX.items()}}
CM = {"CN-": (7530, -930), "py": (6150, -330), "en": (7260, 0), "NH3": (7180, 0), "OH-": (8600, 2150), "H2O": (7550, 1850), "F-": (8200, 2000),
      "Cl-": (5700, 980), "Br-": (5380, 950), "I-": (4100, 670)}
# e_sigma and e_pi of chromium(III) in cm^-1: Schaller, LibreTexts, after Figgis and Hitchman 2000. Zero of en and ammonia is an assumption there


# --- how well clouds fit

def unit(p):
    n = math.sqrt(sum(u * u for u in p))
    return tuple(u / n for u in p)


def along(name, p):
    """The fit of one cloud of the metal with a round cloud of a ligand in the direction p, in units of the best one, z2 with a ligand on z.
    The amplitudes of _i2_04 have the largest size 1; the clover leaves are smaller than z2 by the root of 3/4."""
    size = 1.0 if name == "z2" else math.sqrt(3) / 2
    return size * AMPLITUDE[name](*unit(p))


def slope(name, p, way, e=1e-5):
    """The fit with a p cloud of the ligand at p that lies beside the bond in the direction way, in units of the best one: xz with a
    ligand on z whose p cloud lies along x."""
    p, way = unit(p), unit(way)
    size = 1.0 if name == "z2" else math.sqrt(3) / 2
    at = lambda s: size * AMPLITUDE[name](*unit([u + s * w for u, w in zip(p, way, strict=True)]))
    return (at(e) - at(-e)) / (2 * e) / math.sqrt(3)


def two_ways(p):
    """Two directions upright to p and to each other; for a ligand on an axis these are the two other axes."""
    p = np.array(unit(p))
    first = np.array((0.0, 0.0, 1.0)) if abs(p[2]) < 0.9 else np.array((1.0, 0.0, 0.0))
    a = first - p * float(first @ p)
    a /= np.linalg.norm(a)
    return a, np.cross(p, a)


def shift(name, places):
    """How far one level moves with ligands at these places: the number of e_sigma and the number of e_pi."""
    return (sum(along(name, p) ** 2 for p in places), sum(slope(name, p, w) ** 2 for p in places for w in two_ways(p)))


def sums():
    """The six sums of ligand clouds, each with the cloud of the metal that it fits: {cloud: {place number: weight}}, squares add to 1."""
    out = {"s": [1] * 6}
    for k, name in enumerate(("px", "py", "pz")):
        out[name] = [p[k] for p in SIX]
    for name in ("x2-y2", "z2"):
        out[name] = [along(name, p) for p in SIX]
    return {k: [u / math.sqrt(sum(w * w for w in v)) for u in v] for k, v in out.items()}


def beside(name, places=RING):
    """The p clouds of the ligands that fit a cloud of the metal beside the bond: (place, way, sign and size)."""
    out = []
    for p in places:
        for w in two_ways(p):
            f = slope(name, p, w)
            if abs(f) > 1e-6:
                out.append((p, tuple(w), f))
    return out


# --- drawing clouds

def sign(c, p, plus, hue="ink", r=0.1, width=1.5):
    c.segment((p[0] - r, p[1]), (p[0] + r, p[1]), color=hue, width=width)
    if plus:
        c.segment((p[0], p[1] - r), (p[0], p[1] + r), color=hue, width=width)


def shade(hue, plus):
    return tint(hue, 0.38 if plus else 0.86)


def ball(c, p, r, plus, hue=INSIDE, marks=True):
    c.circle(p, r, fill=shade(hue, plus), color=hue, width=1.0)
    if marks:
        sign(c, p, plus, r=min(0.1, 0.5 * r))


def egg(c, a, way, size, plus, hue, marks=True, fat=0.62):
    """One lobe of a p cloud on the page: from the point a in the direction way, size long."""
    n = math.hypot(*way)
    u = (way[0] / n, way[1] / n)
    pts = []
    for k in range(49):
        t = -math.pi / 2 + math.pi * k / 48
        r = size * math.cos(t) ** 0.8 if math.cos(t) > 1e-9 else 0.0
        x, y = r * math.cos(t), fat * 1.25 * r * math.sin(t)
        pts.append((a[0] + x * u[0] - y * u[1], a[1] + x * u[1] + y * u[0]))
    c.polygon(pts, fill=shade(hue, plus), color=hue, width=1.0)
    if marks:
        sign(c, (a[0] + 0.62 * size * u[0], a[1] + 0.62 * size * u[1]), plus, r=min(0.09, 0.22 * size))


def scene(c, o, s, name, ligands=None, pis=(), turn=28.0, tilt=20.0, hue=None, flip=1, reach=1.5, r=0.26, axes=0.0, letters=False, metal=0.07,
          marks=True, other=INSIDE, empty=False):
    """A cloud of the metal at o with its signs, s cm long, and clouds of ligands at reach times s. ligands has a weight for each place of
    SIX, plus or minus; empty draws the places with the weight zero as rings. pis has (place, way, weight) for clouds beside the bond."""
    hue = hue or {"z2": AIMS, "x2-y2": AIMS, "s": GREY, "px": GREY, "py": GREY, "pz": GREY}.get(name, BETWEEN)
    parts = []

    def put(p):
        x, y, z = seen(p, turn, tilt)
        return (o[0] + s * x, o[1] + s * y), z
    if axes:
        for k, word in enumerate("xyz"):
            for way in (1, -1):
                p = [0.0, 0.0, 0.0]
                p[k] = way * axes
                at, z = put(p)
                if math.dist(at, o) > 0.05:
                    parts.append(((0.5 if z > 0 else 1.0) * z - 0.02, lambda at=at: c.path([o, at], color="muted", width=0.7, layer=FILL)))
                    if letters and way == 1:
                        n = math.dist(at, o)
                        q = (at[0] + 0.2 * (at[0] - o[0]) / n, at[1] + 0.2 * (at[1] - o[1]) / n)
                        parts.append((9, lambda q=q, word=word: c.label(q, word, pos="center", gap=0, color="muted", size="footnotesize")))
    if name == "s":
        parts.append((0, lambda: ball(c, o, 0.62 * s, flip > 0, hue, False)))
        parts.append((2, lambda: sign(c, (o[0] + 0.32 * s, o[1] + 0.32 * s), flip > 0, r=0.09)))
    elif name:
        for way in LOBES[name]:
            z, plus = seen(way, turn, tilt)[2], flip * WAVES[name](*way) > 0
            at = put(way)[0]
            if name[0] == "p":
                if math.dist(at, o) > 0.2 * s:
                    flat = (at[0] - o[0], at[1] - o[1])
                    parts.append((0.55 * z, lambda flat=flat, plus=plus: egg(c, o, flat, math.hypot(*flat), plus, hue, marks)))
                continue
            pts = [(o[0] + s * x, o[1] + s * y) for x, y in _lobe(name, way, turn, tilt)]
            parts.append((0.55 * z, lambda pts=pts, plus=plus: c.polygon(pts, fill=shade(hue, plus), color=hue, width=1.0)))
            if marks and math.dist(at, o) > 0.45 * s:
                q = (o[0] + 0.64 * (at[0] - o[0]), o[1] + 0.64 * (at[1] - o[1]))
                parts.append((0.55 * z + 0.01, lambda q=q, plus=plus: sign(c, q, plus, r=0.09)))
    if name == "z2":
        for near in (False, True):
            field, out, inn = ([(o[0] + s * x, o[1] + s * y) for x, y in line] for line in _ring(turn, tilt, near))

            def draw(field=field, out=out, inn=inn):
                c.polygon(field, fill=shade(hue, flip < 0), color=None, width=0)
                c.path(out, color=hue, width=1.0)
                if len(inn) > 1:
                    c.path(inn, color=hue, width=1.0)
            parts.append((0.05 if near else -0.05, draw))
        if marks:
            for side in (1, -1):
                parts.append((0.06, lambda side=side: sign(c, (o[0] + side * 0.36 * s, o[1] - 0.02 * s), flip < 0, r=0.07)))
    if metal:
        parts.append((0.0, lambda: c.circle(o, metal, fill="ink", color="ink", width=0.5)))
    for p, w in zip(SIX, ligands or (), strict=False):
        at, z = put([reach * u for u in p])
        size = r * math.sqrt(abs(w) / 0.41)
        if abs(w) > 1e-9:
            parts.append((z, lambda at=at, size=size, w=w: ball(c, at, size, w > 0, other, marks)))
        elif empty:
            parts.append((z, lambda at=at: c.circle(at, 0.09, fill="white", color=other, width=0.8)))
    for p, way, w in pis:
        at, z = put([reach * u for u in p])
        for end in (1, -1):
            q = seen([end * u for u in way], turn, tilt)
            if math.hypot(q[0], q[1]) > 0.25:
                size = 2.0 * r * math.hypot(q[0], q[1])
                parts.append((z + 0.2 * q[2], lambda at=at, q=q, size=size, plus=end * w > 0: egg(c, at, q[:2], size, plus, other, marks)))
        parts.append((z + 0.21, lambda at=at: c.circle(at, 0.05, fill=other, color=other, width=0.5)))
    for _, draw in sorted(parts, key=lambda q: q[0]):
        draw()


FLAT = {"turn": -90, "tilt": 90}                                                 # the view from above: x to the right, y up
SIDE = {"turn": 0, "tilt": 0}                                                    # from the front: y to the right, z up


# --- the ladder of levels

LEVELS = (("a_{1g}", 1, 0.0), ("t_{1u}", 3, 0.42), ("e_{g}", 2, 0.84), ("t_{2g}", 3, 2.1), ("e_{g}^{*}", 2, 3.1), ("a_{1g}^{*}", 1, 4.15),
          ("t_{1u}^{*}", 3, 4.6))
COLOURS = (FLOOR, FLOOR, FLOOR, BETWEEN, AIMS, GREY, GREY)


def put_in(n, spin="high"):
    """n electrons on the 15 levels of LEVELS from below: two in each of the six low ones, then the rest on the two shelves by the rule of
    Chapter 4. Gives a list for each floor, like ["ud", "ud", "ud"]."""
    low = min(n, 12)
    held, k = [], 0
    for _, count, _ in LEVELS[:3]:
        held.append(["ud" if low >= 2 * (k + i + 1) else "u" if low == 2 * (k + i) + 1 else "" for i in range(count)])
        k += count
    a, b = fill(max(0, n - 12), spin)
    return [*held, a, b, [""], ["", "", ""]]


def flight(c, x, y, count, hue, held=(), w=0.42, gap=0.12, width=2.2, side=0.36, dash=None):
    """Levels of one height as short lines with their middle at x, with the electrons in held. Gives the left and the right end."""
    wide = count * w + (count - 1) * gap
    left = x - wide / 2
    for k in range(count):
        a = left + k * (w + gap)
        c.segment((a, y), (a + w, y), color=hue, width=width, dash=dash)
        if k < len(held) and held[k]:
            boxes.spin(c, a + w / 2, y + 0.02, held[k], height=side)
    return left, left + wide


def ladder(c, x, y, electrons=0, spin="high", k=1.0, floors=range(7), names=True, move=0.0, side=0.34, w=0.42, name_side="right"):
    """The levels of a complex with six ligands, from below: LEVELS times k above y. move shifts t2g. Gives the heights."""
    held, out = put_in(electrons, spin), []
    for i, ((name, count, h), hue) in enumerate(zip(LEVELS, COLOURS, strict=True)):
        at = y + k * h + (move if i == 3 else 0)
        out.append(at)
        if i not in floors:
            continue
        a, b = flight(c, x, at, count, hue, held[i], w=w, side=side)
        if names:
            right = name_side == "right"
            c.label((b + 0.12 if right else a - 0.12, at), rf"\mathrm{{{name}}}", pos="right" if right else "left", gap=0, color=hue, size="footnotesize")
    return out


def tie(c, p, q, hue="muted"):
    c.segment(p, q, color=hue, width=0.7, dash="dashed")


def span(c, x, a, b, words="", side="right", hue="ink", math=True):
    """An arrow with two ends between two heights, with its words."""
    m = (a + b) / 2
    c.arrow((x, m), (x, b), color=hue, width=0.9)
    c.arrow((x, m), (x, a), color=hue, width=0.9)
    if words:
        c.label((x + (0.1 if side == "right" else -0.1), m), words, pos=side, gap=0, color=hue, math=math)


def check():
    near = lambda a, b, e=1e-6: abs(a - b) < e
    want = {"z2": (3, 0), "x2-y2": (3, 0), "xy": (0, 4), "xz": (0, 4), "yz": (0, 4)}
    assert all(near(u, v) for n in FIVE for u, v in zip(shift(n, SIX), want[n], strict=True))
    square = {"z2": (1, 0), "x2-y2": (3, 0), "xy": (0, 4), "xz": (0, 2), "yz": (0, 2)}
    assert all(near(u, v) for n in FIVE for u, v in zip(shift(n, RING), square[n], strict=True))
    tetra = {"z2": (0, 8 / 3), "x2-y2": (0, 8 / 3), "xy": (4 / 3, 8 / 9), "xz": (4 / 3, 8 / 9), "yz": (4 / 3, 8 / 9)}
    assert all(near(u, v) for n in FIVE for u, v in zip(shift(n, FOUR), tetra[n], strict=True))
    six = sums()
    rows = list(six.values())
    assert all(near(sum(a * b for a, b in zip(u, v, strict=True)), float(i == j)) for i, u in enumerate(rows) for j, v in enumerate(rows))
    assert [round(u / six["z2"][0], 6) for u in six["z2"]] == [1, 1, 1, 1, -2, -2]
    assert near(sum(a * along("z2", p) for a, p in zip(six["z2"], SIX, strict=True)), math.sqrt(3))
    assert near(sum(a * along("x2-y2", p) for a, p in zip(six["x2-y2"], SIX, strict=True)), math.sqrt(3))
    assert all(near(sum(a * along(n, p) for a, p in zip(v, SIX, strict=True)), 0) for n in ("xy", "xz", "yz") for v in rows)
    assert fall("Oh", SIGMA()) == {"a1g": 1, "eg": 1, "t1u": 1}
    assert sum(n for _, n, _ in LEVELS) == 15 == 9 + 6
    for n in range(27 - 4):
        assert sum(len(x) for f in put_in(n) for x in f) == n, n
    printed = {"CN-": 26310, "py": 19770, "en": 21780, "NH3": 21540, "OH-": 17200, "H2O": 15250, "F-": 16600, "Cl-": 13180, "Br-": 12430, "I-": 9620}
    odd = {k: (3 * a - 4 * b, printed[k]) for k, (a, b) in CM.items() if 3 * a - 4 * b != printed[k]}
    assert odd == {"Br-": (12340, 12430)}, odd                                  # two digits of the page have changed places
    print("Chapter 8 of I2: checked")


__all__ = ["AIMS", "BETWEEN", "CM", "COLOURS", "DISC", "FIVE", "FLAT", "FLOOR", "FOUR", "GREY", "INSIDE", "KINDS", "LEVELS", "METAL", "NAME", "OUTSIDE",
           "RIGHT", "RING", "SIDE", "SIX", "WRONG", "along", "ball", "beside", "centre", "check", "cross", "d", "egg", "flight", "formula", "hook",
           "ladder", "page", "panel", "put_in", "scene", "seen", "shade", "shift", "sign", "slope", "span", "sums", "tie", "tint"]

if __name__ == "__main__":
    check()
