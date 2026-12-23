"""I1, Chapter 9, the opening and section 9.1: the cage and the pair, the two bills, and what opens nitrogen."""

import math

import numpy as np
from _i1_09 import (
    DOWN,
    FINE,
    FOURTEEN,
    HEAT,
    MARK,
    NUMBER,
    STICK,
    UP,
    WATER,
    N,
    ball_cage,
    bar,
    box,
    ce,
    cross,
    leaf,
    model,
    page,
    pair,
    say,
    side_by_side,
    step,
    tint,
)
from chb.figlib import FULL, figure, photo, table
from chb.figlib import chem as ch
from chb.figlib import elements as el

COLOURS = "real"   # dark mode of the site keeps them

NINE = 0.9 * FULL
WAX = "#F3E9C6"


@figure("i1-09-opening-dark-room", size=(0.95 * FULL, 3.45), kind="photograph",
        alt="The lower part of an oil painting. In a dark hall an old man with a grey beard kneels before a large round flask that "
            "stands on a stove and shines with a white light. Behind him two younger helpers look on beside a candle.")
def opening(c):
    photo.show(c, photo.read("photos/wright-alchemist-lower"), 2.54 * 0.95 * FULL - 0.1, bar=False, credit=False)


@figure("i1-09-three-views-white-phosphorus", size=(FULL, 2.35), panels=3, kind="three-views",
        alt="Three views of white phosphorus. What you see: a pale, waxy piece under water in a closed jar. What the particles do: a "
            "molecule of four orange balls at the corners of a tetrahedron, with a stick along each of the six edges. What the symbols "
            "say: the formula P4 as four letters P, each with three lines and one pair of dots.")
def three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    see.rounded_rect(2.4, 0.9, 7.6, 7.2, 0.5, fill="#F8FBFD", color="ink", width=1.2)
    see.rounded_rect(2.52, 1.02, 7.48, 6.0, 0.42, fill=WATER, color=None)
    see.rounded_rect(2.7, 7.2, 7.3, 8.3, 0.15, fill="#9AA3AD", color="ink", width=1.0)
    see.polygon([(3.5, 1.15), (6.4, 1.1), (6.75, 2.0), (6.3, 3.0), (4.6, 3.35), (3.45, 2.6)], fill=WAX, color="#8A7336", width=1.0)
    see.path([(3.45, 2.6), (5.0, 2.45), (6.75, 2.0)], color="#C9B678", width=0.9)
    see.path([(5.0, 2.45), (4.9, 1.15)], color="#C9B678", width=0.9)
    see.text((5.0, 5.2), "water", pos="center", gap=0, size=FINE)
    ball_cage(do, (5.0, 4.7), 0.026, rp=1.05, turn=28, tilt=16, stick=3.4)
    at = {"a": (5.0, 7.0), "b": (2.3, 2.6), "c": (7.7, 2.6), "d": (5.0, 4.35)}
    for a, b in ("ab", "ac", "bc", "ad", "bd", "cd"):
        p, q = np.array(at[a]), np.array(at[b])
        u = (q - p) / np.linalg.norm(q - p)
        symbols.segment(p + 0.62 * u, q - 0.62 * u, width=1.2)
    for x, y in at.values():
        symbols.label((x, y), r"\mathrm{P}", pos="center", gap=0, size="Large")
    for (x, y), w in (((5.0, 8.05), (0.22, 0)), ((1.45, 1.95), (0.14, -0.17)), ((8.55, 1.95), (0.14, 0.17)), ((5.62, 4.98), (0.13, -0.17))):
        for q in (-1, 1):
            symbols.circle((x + q * w[0], y + q * w[1]), 0.11, fill="ink", color=None)
    symbols.label((5.0, 1.0), r"\mathrm{P_4}", pos="center", gap=0, size="Large")


@figure("i1-09-p4-tetrahedron-3d", size=(NINE, 2.4), kind="molecule-3d",
        alt="The molecule P4 as balls and sticks from two sides. Left, seen from the side: a pyramid of four orange balls, one edge marked "
            "219.9 pm. Right, seen from above: three balls in an equal triangle and the fourth in front of its middle, one corner marked 60 "
            "degrees.")
def tetrahedron(c):
    page(c, NINE, 2.4)
    k, r = 0.0162, 0.4
    top = np.array([0, 1, 0.0])
    base = [np.array([math.cos(math.radians(a)), 0, math.sin(math.radians(a))]) for a in (90, 210, 330)]
    e = 219.9
    high, rad = e * math.sqrt(2 / 3), e / math.sqrt(3)
    pts = [rad * b - np.array([0, high / 4, 0]) for b in base] + [top * high * 0.75]
    assert all(abs(np.linalg.norm(p - q) - e) < 1e-6 for i, p in enumerate(pts) for q in pts[:i])
    bonds = [(i, j) for i in range(4) for j in range(i)]
    at = np.array([3.0, 2.95])
    q = model(c, at, k, [(p, "P", r) for p in pts], bonds, turn=22, tilt=12, stick=3.0)
    lo, hi = at + k * q[3][:2], at + k * min((q[i] for i in range(3)), key=lambda v: v[0])[:2]
    c.label((lo + hi) / 2, r"219.9\,\mathrm{pm}", pos="above left", gap=7, size="small")
    at = np.array([9.0, 3.05])
    q = model(c, at, k, [(p, "P", r) for p in pts], bonds, turn=0, tilt=90, stick=3.0)
    ground = [at + k * q[i][:2] for i in range(3)]
    left, right = min(ground, key=lambda v: v[0]), max(ground, key=lambda v: v[0])
    tip = next(g for g in ground if g is not left and g is not right)
    d = 1.05
    a0 = math.degrees(math.atan2(*(left - right)[::-1]))
    a1 = math.degrees(math.atan2(*(tip - right)[::-1]))
    lo_a, hi_a = sorted((a0 % 360, a1 % 360))
    assert abs(hi_a - lo_a - 60) < 1e-6
    c.arc(right, d, lo_a, hi_a, color=MARK, width=1.6)
    c.label(right + (0.62, 0.35 if right[1] > at[1] else -0.05), r"60^\circ", pos="right", gap=0, color=MARK)
    c.text((3.0, 0.25), "from the side", pos="center", gap=0, size=FINE)
    c.text((9.0, 0.25), "from above", pos="center", gap=0, size=FINE)


@figure("i1-09-three-or-one", size=(FULL, 3.0), kind="energy-profile",
        alt="Two ladders on one scale. Left, four free nitrogen atoms at the top; two pairs lie 1891 kJ lower, and a tetrahedron, drawn "
            "dashed since it is an estimate, only 950 lower, so there is a gap of 941. Right, four free phosphorus atoms; two pairs lie 970 "
            "lower and a tetrahedron 1200, so there the tetrahedron is lower, by 230.")
def three_or_one(c):
    page(c, FULL, 3.0)
    k, top = 0.00312, 7.0
    c.segment((6.65, 0.1), (6.65, 7.5), color="light", width=0.8)
    two_n, six_n, two_p, six_p = 2 * NUMBER["N#N"], 6 * NUMBER["N-N"], 2 * NUMBER["P#P"], 6 * NUMBER["P-P in P4"]
    for x, s, two, tp, six, sp, gap, gp in ((0.1, "N", two_n, 1891, six_n, 950, "four N, gap", 941),
                                             (6.95, "P", two_p, 970, six_p, 1200, "four P, gap", 230)):
        c.segment((x, top), (x + 6.2, top), width=1.6)
        for i in range(4):
            el.atom(c, (x + 1.6 + 1.0 * i, top + 0.33), s, r=0.2, show="none")
        y2, y6 = top - k * two, top - k * six
        ghost = s == "N"
        xa, xb = x + 0.1, x + 3.5
        c.segment((xa, y2), (xa + 2.5, y2), width=2.6 if ghost else 1.6)
        c.segment((xb, y6), (xb + 2.6, y6), width=1.6 if ghost else 2.6, dash="dashed" if ghost else "solid")
        step(c, xa + 0.45, top, y2, say(two, tp, 0, 0.6), width=2.6 if ghost else 1.6, pos="right", at=0.45, color=DOWN, size="small")
        step(c, xb + 0.45, top, y6, say(six, sp, 0, 0.8), width=1.6 if ghost else 2.6, pos="right", at=0.45, color=DOWN, size="small")
        for q in (-1, 1):
            pair(c, (xa + 1.35 + 0.42 * q, y2 - 0.5), s, r=0.17, d=0.44, turn=90, gap=0.075)
        if ghost:
            small_cage(c, (xb + 1.65, y6 - 0.52))
        else:
            ball_cage(c, (xb + 1.65, y6 - 0.52), 0.0036, rp=0.16, turn=28, tilt=16, stick=1.2)
        xg = x + 2.95 if s == "N" else x + 3.1
        c.arrow((xg, y2), (xg, y6), both=True, color=MARK, width=1.4)
        c.label((xg, (y2 + y6) / 2), say(NUMBER[gap], gp, 0, 0.6), pos="right" if s == "N" else "left", gap=5, color=MARK, size="small")
        c.path([(xa + 2.5, y2), (xg + 0.1, y2)], color="muted", width=0.6)
        c.path([(xg - 0.1, y6), (xb, y6)], color="muted", width=0.6)
    c.text((6.45, 0.25), "kJ/mol", pos="left", gap=0, size=FINE)
    c.text((13.35, 0.25), "kJ/mol", pos="left", gap=0, size=FINE)


def small_cage(c, at):
    """A cage of nitrogen, pale and dashed: nobody has it in a bottle."""
    at = np.array(at)
    pts = [at + (0, 0.42), at + (-0.42, -0.3), at + (0.42, -0.3), at + (0.08, -0.02)]
    for i in range(4):
        for j in range(i):
            c.segment(pts[i], pts[j], color=STICK, width=1.0, dash="dashed")
    for p in pts:
        c.circle(p, 0.15, fill=tint(N, 0.35), color="ink", width=0.5, dash="dashed")


@figure("i1-09-atoms-that-choose", size=(FULL, 2.0), kind="graph",
        alt="Three bars from one line in the middle. Nitrogen: a long bar to the left, 941, toward pairs. Phosphorus: a short bar to the "
            "right, 230, toward tetrahedra. Arsenic: a bar to the right, 300, toward tetrahedra. All in kJ for four moles of atoms.")
def choose(c):
    page(c, FULL, 2.0)
    zero, k = 8.75, 0.0072
    c.segment((zero, 0.55), (zero, 4.2), width=1.0)
    rows = (("N", "nitrogen", -NUMBER["four N, gap"], 941), ("P", "phosphorus", NUMBER["four P, gap"], 230), ("As", "arsenic", NUMBER["four As, gap"], 300))
    for i, (s, words, v, printed) in enumerate(rows):
        y = 3.6 - 1.15 * i
        bar(c, zero, y - 0.33, zero + k * v, y + 0.33, tint(el.colour(s), 0.7 if s == "N" else 0.85))
        c.label((zero + k * v / (2 if v < 0 else 1), y), say(abs(v), printed, 0, 0.6), pos="center" if v < 0 else "right", gap=0 if v < 0 else 5)
        c.text((0.05, y), words, pos="right", gap=0)
    c.arrow((zero - 0.35, 4.62), (zero - 1.9, 4.62), color=MARK, width=1.3)
    c.arrow((zero + 0.35, 4.62), (zero + 1.9, 4.62), color=MARK, width=1.3)
    c.text((zero - 2.0, 4.62), "pairs lie lower", pos="left", gap=0, size=FINE)
    c.text((zero + 2.0, 4.62), "tetrahedra lower", pos="right", gap=0, size=FINE)
    c.text((zero, 0.25), "kJ for four moles of atoms", pos="center", gap=0, size=FINE)


def level(n, z, share):
    """The height of the wave (in atomic units) whose line holds this share of the cloud."""
    r, ct = np.linspace(0.0005, 16, 4000), (np.arange(400) + 0.5) / 400
    norm = (2 * z) ** (n + 0.5) / math.sqrt(math.factorial(2 * n)) * math.sqrt(3 / (4 * math.pi))
    f = np.outer(norm * r ** (n - 1) * np.exp(-z * r), ct)
    part = f ** 2 * (r ** 2)[:, None] * 4 * math.pi * (r[1] - r[0]) / 400
    assert abs(part.sum() - 1) < 1e-4
    lo, hi = 0.0, f.max()
    for _ in range(40):
        lo, hi = ((lo + hi) / 2, hi) if part[f >= (lo + hi) / 2].sum() > share else (lo, (lo + hi) / 2)
    return lo


def cloud(n, z, level):
    """The edge of a cloud that points up, in pm: where its wave has the height `level` (in atomic units)."""
    norm = (2 * z) ** (n + 0.5) / math.sqrt(math.factorial(2 * n)) * math.sqrt(3 / (4 * math.pi))
    out = []
    for a in np.linspace(-89, 89, 90):
        ct = math.cos(math.radians(a))
        rs = np.linspace(0.02, 9, 4000)
        f = norm * rs ** (n - 1) * np.exp(-z * rs) * ct
        ok = np.where(f >= level)[0]
        if len(ok):
            out.append((a, rs[ok[0]] * 52.917721, rs[ok[-1]] * 52.917721))
    outer = [(r1 * math.sin(math.radians(a)), r1 * math.cos(math.radians(a))) for a, _, r1 in out]
    inner = [(r0 * math.sin(math.radians(a)), r0 * math.cos(math.radians(a))) for a, r0, _ in reversed(out)]
    return outer + inner


@figure("i1-09-side-overlap-fades", size=(FULL, 2.95), kind="orbital",
        alt="Two pairs of clouds on one scale. Left, two nitrogen atoms 110 pm apart: the clouds above and below the line of the atoms lie "
            "far inside each other, S = 0.28. Right, two phosphorus atoms 189 pm apart: the clouds are larger and stand farther apart, S = "
            "0.25. Each line holds nine tenths of its cloud.")
def overlap(c):
    page(c, FULL, 2.95)
    k = 0.0125
    for x, s, n, z, pm, printed, colour in ((3.1, "N", 2, 1.95, 109.8, 0.28, "#2563EB"), (9.75, "P", 3, 1.6, 189.3, 0.25, "#C2620C")):
        y = 4.25
        edge = cloud(n, z, level(n, z, 0.9))
        for q in (-1, 1):
            at = np.array([x + q * k * pm / 2, y])
            for up in (-1, 1):
                pts = [at + (k * u, up * k * v) for u, v in edge]
                c.path(pts, closed=True, fill=tint(colour, 0.35 if up > 0 else 0.15), color=colour, width=1.2, opacity=0.75)
        c.segment((x - k * pm / 2, y), (x + k * pm / 2, y), color=STICK, width=2.0)
        for q in (-1, 1):
            el.atom(c, (x + q * k * pm / 2, y), s, r=0.16, show="none")
        c.label((x, 0.95), rf"{pm:.1f}\,\mathrm{{pm}}", pos="center", gap=0, size="small")
        c.label((x, 0.35), rf"S = {say(side_by_side(n, z, n, z, pm), printed, 2, 0.006)}", pos="center", gap=0, color=MARK)
        c.label((x - 2.65, 6.75), ce(s), pos="center", gap=0, size="Large")


@figure("i1-09-misconception-lazy-atom", size=(FULL, 2.2), kind="drawing",
        alt="Two pictures. Left, crossed out in red: two blue balls far apart with closed eyes, each asleep. Right: two blue balls pressed "
            "together with three strong lines between them.")
def lazy(c):
    page(c, FULL, 2.2)
    box(c, 0.1, 0.1, 6.55, 5.48)
    box(c, 6.9, 0.1, 13.36, 5.48)
    for x, y in ((1.7, 1.9), (4.95, 1.9)):
        el.atom(c, (x, y), "N", r=0.85, show="none")
        for q in (-1, 1):
            c.arc((x + 0.32 * q, y + 0.18), 0.2, 200, 340, color="white", width=1.8)
        c.segment((x - 0.16, y - 0.35), (x + 0.16, y - 0.35), color="white", width=1.8)
        for i in range(3):
            a, b, h = x + 0.55 + 0.3 * i, y + 1.0 + 0.42 * i, 0.16 + 0.05 * i
            c.path([(a, b + h), (a + h, b + h), (a, b), (a + h, b)], width=1.1)
    cross(c, 0.4, 0.4, 6.25, 5.18)
    x, y = 10.13, 2.8
    for w in (-0.42, 0, 0.42):
        c.segment((x - 1.6, y + w), (x + 1.6, y + w), width=5.0, color=STICK)
    for q in (-1, 1):
        el.atom(c, (x + 1.45 * q, y), "N", r=0.98, show="symbol")
    c.label((x, 0.75), r"945\ \mathrm{kJ/mol}", pos="center", gap=0)
    assert round(NUMBER["N#N"]) == 945


@figure("i1-09-air-without-reaction", size=(NINE, 2.5), kind="graph",
        alt="Six bars for the energy of a bond in kJ/mol. Carbon monoxide 1076, nitrogen 945, one double bond of carbon dioxide 804, "
            "nitrogen monoxide 632, oxygen 498, the bond O-H in water 463.")
def air(c):
    page(c, NINE, 2.5)
    co = HEAT["C(g)"] + HEAT["O(g)"] - FOURTEEN["CO(g)"]
    no = HEAT["N(g)"] + HEAT["O(g)"] - HEAT["NO(g)"]
    rows = ((r"\mathrm{C{\equiv}O}", co, 1076), (r"\mathrm{N{\equiv}N}", NUMBER["N#N"], 945), (r"\mathrm{C{=}O}", NUMBER["C=O"], 804),
            (r"\mathrm{N{=}O}", no, 632), (r"\mathrm{O{=}O}", NUMBER["O=O"], 498), (r"\mathrm{O{-}H}", NUMBER["O-H"], 463))
    names = ("carbon monoxide", "nitrogen", "carbon dioxide", "nitrogen monoxide", "oxygen", "water")
    k, x0 = 0.0056, 5.0
    for i, ((tex, v, printed), words) in enumerate(zip(rows, names, strict=True)):
        y = 5.75 - 0.98 * i
        colour = N if printed == 945 else "#9CA3AF"
        bar(c, x0, y - 0.29, x0 + k * v, y + 0.29, tint(colour, 0.75))
        c.label((x0 + k * v, y), say(v, printed, 0, 1.0), pos="right", gap=4, size="small")
        c.label((x0 - 0.15, y), tex, pos="left", gap=0, size="small")
        c.text((0.05, y), words, pos="right", gap=0, size=FINE)
    c.segment((x0, 0.4), (x0, 6.2), width=1.0)
    c.text((12.05, 0.45), "kJ/mol", pos="left", gap=0, size=FINE)


@figure("i1-09-what-opens-nitrogen", size=(FULL, 2.5), kind="drawing",
        alt="Three pictures side by side. A dark cloud with a flash of lightning. A bean plant in the soil with small round knots on its "
            "roots. A grey surface of iron with single blue nitrogen atoms and small white hydrogen atoms on it.")
def doors(c):
    page(c, FULL, 2.5)
    w = 4.32
    for i, words in enumerate(("lightning", "bean root", "iron")):
        x = 0.1 + (w + 0.15) * i
        box(c, x, 0.75, x + w, 6.25, fill=("#DCE3EC", "#EAF4F8", "#F7F4EE")[i])
        c.text((x + w / 2, 0.35), words, pos="center", gap=0, size="small")
    # a cloud and a flash
    for px, py, r in ((1.2, 5.1, 0.55), (1.9, 5.4, 0.65), (2.75, 5.3, 0.62), (3.35, 5.0, 0.5), (2.2, 4.95, 0.6)):
        c.circle((px, py), r, fill="#6B7687", color=None)
    c.path([(2.35, 4.75), (1.75, 3.35), (2.3, 3.45), (1.7, 1.75), (3.05, 3.8), (2.45, 3.7), (2.95, 4.75)], closed=True, fill="#FACC15", color="#A16207", width=0.9)
    c.path([(0.1 + 0.02, 1.4), (1.3, 1.6), (2.6, 1.35), (0.08 + w, 1.55)], color="#4D7C0F", width=2.2)
    # a bean plant
    x0 = 0.1 + w + 0.15
    c.polygon([(x0 + 0.03, 0.8), (x0 + w - 0.03, 0.8), (x0 + w - 0.03, 3.5), (x0 + 0.03, 3.5)], fill="#C9A77C", color=None)
    xm = x0 + w / 2
    leaf(c, xm, 3.5, 2.3)
    rng = np.random.default_rng(4)
    for ang, length in ((-90, 2.3), (-125, 1.9), (-55, 1.9), (-150, 1.6), (-30, 1.6)):
        pts = [np.array([xm, 3.45])]
        a = ang
        for _ in range(8):
            a += rng.uniform(-14, 14) + (-90 - a) * 0.1
            pts.append(pts[-1] + length / 8 * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]))
        c.path(pts, color="#7A5230", width=1.5)
        for j in (3, 5, 7):
            c.circle(pts[j] + rng.uniform(-0.06, 0.06, 2), 0.13, fill="#F1C6B0", color="#8A4B2F", width=0.7)
    # a surface of iron
    x0 = 0.1 + 2 * (w + 0.15)
    for row in range(3):
        for j in range(8 if row % 2 == 0 else 7):
            c.circle((x0 + 0.42 + 0.5 * j + (0.25 if row % 2 else 0), 1.15 + 0.43 * row), 0.25, fill=tint("#7C8794", 0.75), color="ink", width=0.5)
    y = 1.15 + 0.43 * 2 + 0.36
    pair(c, (x0 + 0.95, 5.0), "N", r=0.24, d=0.56, turn=25)
    pair(c, (x0 + 1.17, y + 0.18), "N", r=0.24, d=0.62, turn=0, bonds=1)
    for px, s, r in ((2.17, "N", 0.24), (2.62, "H", 0.14), (3.1, "H", 0.14), (3.62, "H", 0.14)):
        el.atom(c, (x0 + px, y + (0.18 if s == "N" else 0.07)), s, r=r, show="none")
    ax, ay = x0 + 3.0, 4.6
    for a in (210, 270, 330):
        q = (ax + 0.38 * math.cos(math.radians(a)), ay + 0.38 * math.sin(math.radians(a)))
        c.segment((ax, ay), q, color=STICK, width=1.4)
        el.atom(c, q, "H", r=0.14, show="none")
    el.atom(c, (ax, ay), "N", r=0.24, show="none")
    c.arrow((x0 + 0.95, 4.55), (x0 + 1.05, 3.35), color=UP, width=1.1)
    c.arrow((x0 + 2.6, 3.0), (x0 + 2.9, 3.95), color=DOWN, width=1.1)


@figure("i1-09-check-foretell-form", size=(NINE, 1.45), kind="drawing",
        alt="A table of four invented elements with the energy of the triple and of the single bond in kJ/mol. A: 900 and 170. B: 480 and "
            "210. C: 560 and 190. D: 750 and 180. Under it: each price may be wrong by 15.")
def foretell(c):
    prices = {"A": (900, 170), "B": (480, 210), "C": (560, 190), "D": (750, 180)}
    unsure = [s for s, (t, one) in prices.items() if abs(2 * t - 6 * one) <= 8 * 15]
    assert unsure == ["C"] and 6 * 210 > 2 * 480 and 2 * 750 > 6 * 180
    table.Table(c, [[str(p[i]) for p in prices.values()] for i in (0, 1)], at=(0, 0), head=[rf"$\mathrm{{{s}}}$" for s in prices],
                left=[r"$\mathrm{E}{\equiv}\mathrm{E}$", r"$\mathrm{E}{-}\mathrm{E}$"], widths=[1.8] * 4)
    c.text((0, -2.3), "each price may be wrong by 15", pos="right", gap=0, size=FINE)
