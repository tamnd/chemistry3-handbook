"""I2, Chapter 11, Section 3: the second hand is near. fig:che-tied-arm, fig:che-where-hand, fig:che-let-go, fig:che-tie-longer,
fig:che-ring-size, fig:che-check-ring, fig:che-trap-unit."""

import math

from _i2 import STRUT, page
from _i2_02 import discs, molecule, put
from _i2_10 import Frame
from _i2_11 import AMM, BAD, ENN, FREE_HUE, HEAT_HUE, NICKEL, POWER, WATER, arm, beta
from _i2_11_draw import EDGE, SHORE, arrow, bow, dot, en, panel, seat

from chb.figlib import FULL, figure, tint

REACH = {n: arm(n) for n in range(2, 9)}
# The mean of two runs with 600,000 chains each: arm(n, 600000, seed=1) and arm(n, 600000, seed=2). The short run above checks it.
PRINTED = {2: 7.78, 3: 3.69, 4: 1.49, 5: 0.66, 6: 0.32, 7: 0.17, 8: 0.175}
assert all(abs(REACH[n][0] / PRINTED[n] - 1) < 0.15 for n in PRINTED)


def corner(c, x, y, r=0.55, first=None, second=None):
    """The metal with two places, right above and right below. The other places are left out."""
    a, b = seat(x, y, 2.3 * r, 1, 6), seat(x, y, 2.3 * r, 2, 6)
    for p, hue in ((a, first), (b, second)):
        d = math.dist(p, (x, y))
        q = (x + (p[0] - x) * r / d, y + (p[1] - y) * r / d)
        c.segment(q, p, color=hue or SHORE, width=1.4, dash="solid" if hue else "dotted")
    c.circle((x, y), r, fill="#CBD5E1", color=EDGE, width=1.0)
    c.label((x, y), r"\mathrm{Ni}", pos="center", gap=0, tick=True)
    for p, hue in ((a, first), (b, second)):
        if hue:
            dot(c, p, hue, 0.22)
        else:
            c.circle(p, 0.26, fill="white", color=SHORE, width=1.1, dash="dashed")
    return a, b


@figure("i2-11-tied-arm", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="Left: nickel with one ammonia and an empty place, and one free ammonia far away in the box. Right: nickel with one hand of en, and the "
            "second hand hangs on a chain close to the empty place, inside a shaded round space.")
def tied(c):
    page(c, FULL, 2.1)
    panel(c, 0.15, 0.85, 6.55, 5.15)
    panel(c, 6.9, 0.85, 13.3, 5.15)
    corner(c, 1.3, 3.0, first=AMM)
    dot(c, (5.8, 4.55), AMM, 0.22)
    c.path([(5.5, 4.4), (4.9, 4.55), (4.6, 4.0), (5.2, 3.5), (4.5, 3.0), (5.0, 2.2), (4.2, 1.9)], color=AMM, width=0.9, dash="dashed", smooth=True, arrow="->")
    a, b = seat(8.05, 3.0, 1.265, 1, 6), seat(8.05, 3.0, 1.265, 2, 6)
    c.circle(a, 1.35, fill=tint(ENN, 0.88), color=None)
    corner(c, 8.05, 3.0, first=ENN)
    end = (a[0] + 0.95, a[1] - 0.75)
    c.path([a, (a[0] + 0.55, a[1] + 0.42), (a[0] + 1.02, a[1] - 0.05), end], color=ENN, width=1.9, smooth=True)
    dot(c, end, ENN, 0.22)
    c.arrow((end[0] - 0.25, end[1] - 0.18), (b[0] + 0.3, b[1] + 0.2), color=ENN, width=1.1)
    c.text((3.35, 0.42), STRUT + "the second hand can be anywhere", gap=0)
    c.text((10.1, 0.42), STRUT + "the second hand must be near", gap=0)
    c.text((11.95, 3.65), STRUT + "the space of", gap=0, color=ENN)
    c.text((11.95, 3.15), STRUT + "the chain", gap=0, color=ENN)


@figure("i2-11-where-can-the-hand-be", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Three curves of how often the second nitrogen is at a distance from the metal, for chains of two, four and six carbon atoms. A grey band "
            "marks 183 to 243 pm. The longer the chain, the wider the curve, and the smaller the part of it in the band.")
def where(c):
    page(c, FULL, 2.75)
    f = Frame(c, 0.5, 1.15, 12.9, 6.4, (100, 1000), (0, 3))
    c.rounded_rect(f.x(183), f.low, f.x(243), f.high, 0.01, fill="#E2E8F0", color=None)
    parts = []
    for row, (n, hue) in enumerate(((2, ENN), (4, "#0E7490"), (6, "#7C3AED"))):
        d = REACH[n][2]
        assert 95 < d.min() and d.max() < 1100
        step, base = 20, 2 - row
        share = [float(((d >= v) & (d < v + step)).mean()) for v in range(100, 1000, step)]
        top = max(share)
        pts = [(f.x(110 + step * k), f.y(base + 0.78 * s / top)) for k, s in enumerate(share)]
        c.polygon([(pts[0][0], f.y(base)), *pts, (pts[-1][0], f.y(base))], fill=tint(hue, 0.7), color=None)
        c.path(pts, color=hue, width=1.5)
        c.segment((f.left, f.y(base)), (f.right, f.y(base)), color="ink" if row == 2 else "light", width=1.0 if row == 2 else 0.7)
        parts.append(float(((d > 183) & (d < 243)).mean()))
        c.text((f.right, f.y(base + 0.6)), STRUT + f"{n} carbon atoms", pos="left", gap=0, color=hue)
    assert parts[1] < parts[0] and parts[2] < parts[1]
    for v in range(200, 1001, 200):
        c.segment((f.x(v), f.low), (f.x(v), f.low - 0.1), color="ink", width=0.8)
        c.label((f.x(v), f.low - 0.16), str(v), pos="below", gap=1, size="footnotesize", tick=True)
    c.text((f.x(213), 6.7), STRUT + "here it holds", gap=0, color="mutedtext")
    c.text((f.right, 0.25), STRUT + "second nitrogen to nickel, pm", pos="left", gap=0)


@figure("i2-11-let-go-and-hold-again", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Two rows of three frames. Above: two ammonia hold, one lets go, it is gone and the place is empty. Below: en holds with two hands, one hand "
            "lets go and stays near, it holds again.")
def let_go(c):
    page(c, FULL, 2.7)
    for y, hue in ((5.15, AMM), (1.7, ENN)):
        for k in range(3):
            x0 = 0.15 + 4.6 * k
            panel(c, x0, y - 1.5, x0 + 3.95, y + 1.55)
            if k < 2:
                arrow(c, x0 + 4.02, x0 + 4.53, y)
            open_ = k == 1 or (k == 2 and hue == AMM)
            a, b = corner(c, x0 + 0.95, y, 0.46, first=hue, second=None if open_ else hue)
            if hue == ENN:
                if k == 1:
                    end = (a[0] + 1.05, a[1] - 0.55)
                    c.path([a, (a[0] + 0.55, a[1] + 0.3), (a[0] + 1.02, a[1] + 0.05), end], color=ENN, width=1.8, smooth=True)
                    dot(c, end, ENN, 0.22)
                else:
                    c.path(bow(a, b, (x0 + 0.95, y), 0.85), color=ENN, width=1.8)
            elif k == 1:
                p = (b[0] + 0.85, b[1] - 0.1)
                dot(c, p, AMM, 0.22)
                c.arrow((p[0] + 0.3, p[1]), (p[0] + 0.85, p[1]), color=AMM, width=1.1)
        words = ("both hold", "one lets go", "it is gone") if hue == AMM else ("both hold", "one lets go", "it holds again")
        for k, w in enumerate(words):
            c.text((0.15 + 4.6 * k + 3.8, y - 1.18 if hue == ENN or k != 1 else y + 1.22), STRUT + w, pos="left", gap=0, color="mutedtext")


@figure("i2-11-tie-it-longer", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Seven dots on a scale in powers of ten. Two carbon atoms: 7.8 mol/L, three: 3.7, four: 1.5, five: 0.7, six: 0.3, seven and eight: 0.2. "
            "A dashed line marks a free ligand at 1 mol/L.")
def longer(c):
    page(c, FULL, 2.75)
    f = Frame(c, 1.8, 1.3, 12.9, 6.6, (1.5, 8.5), (-1, 1.25))
    f.axes(range(2, 9), (), "carbon atoms in the chain", "", grid=False)
    for v, w in ((-1, "0.1"), (0, "1"), (1, "10")):
        c.segment((f.left, f.y(v)), (f.right, f.y(v)), color="light", width=0.7)
        c.label((f.left - 0.12, f.y(v)), w, pos="left", gap=0, size="footnotesize", tick=True)
    c.segment((f.left, f.y(0)), (f.right, f.y(0)), color=AMM, width=1.3, dash="dashed")
    c.text((f.right, f.y(0) + 0.28), STRUT + "a free ligand at 1 mol/L", pos="left", gap=0, color=AMM)
    pts = [f.at(n, math.log10(PRINTED[n])) for n in PRINTED]
    c.path(pts, color=ENN, width=1.0)
    for (n, v), p in zip(PRINTED.items(), pts):
        c.circle(p, 0.12, fill=ENN, color=ENN)
        c.label((p[0] + 0.12, p[1] + 0.3), f"{v:.1f}", pos="right", gap=0, size="footnotesize", tick=True, halo=True)
    c.text((0.1, 6.65), STRUT + "mol/L", pos="right", gap=0)


ACIDS = {"Ca": ((5, 3.19), (6, 2.43), (7, 2.34), (9, 2.19)), "Mg": ((5, 3.56), (6, 2.86), (7, 2.27)), "Ni": ((5, 5.19), (6, 4.39))}
ONE = {"Ca": 1.18, "Mg": 1.27, "Ni": 1.37}


@figure("i2-11-ring-size-and-strength", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Logarithm of the constant against the atoms in the ring. Nickel: 5.19 at five, 4.39 at six. Magnesium: 3.56, 2.86, 2.27 at five, six, seven. "
            "Calcium: 3.19, 2.43, 2.34 and 2.19 at five, six, seven and nine. Acetate without a ring lies between 1.18 and 1.37.")
def ring_size(c):
    page(c, FULL, 2.75)
    f = Frame(c, 1.2, 1.3, 11.9, 6.6, (3, 9.5), (0, 6))
    f.axes((5, 6, 7, 8, 9), (0, 2, 4, 6), "atoms in the ring", r"$\log K$")
    for metal, hue in (("Ni", "#15803D"), ("Mg", "#7C3AED"), ("Ca", "#B45309")):
        pts = [f.at(a, b) for a, b in ACIDS[metal]]
        c.path(pts, color=hue, width=1.4)
        for p in pts:
            c.circle(p, 0.12, fill=hue, color=hue)
        c.segment((f.x(3.25), f.y(ONE[metal])), (f.x(3.75), f.y(ONE[metal])), color=hue, width=1.8)
        p = pts[1] if metal == "Mg" else pts[-1]
        c.label((p[0] + 0.22, p[1] + {"Ca": 0.2, "Mg": 0.28, "Ni": 0}[metal]), rf"\mathrm{{{metal}^{{2+}}}}", pos="right", gap=0, color=hue)
    c.text((f.x(3.5), f.y(0.55)), STRUT + "acetate", gap=0, color="mutedtext")


@figure("i2-11-check-which-ring", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="Four molecules. A: ethane-1,2-diamine. B: propane-1,3-diamine. C: butane-1,4-diamine. D: 4,4'-bipyridine, two rings of six atoms joined by "
            "one bond, with the two nitrogen atoms at the far ends.")
def which(c):
    page(c, FULL, 1.75)
    for k, (name, words) in enumerate((("ethane-1-2-diamine", "ethane-1,2-diamine"), ("propane-1-3-diamine", "propane-1,3-diamine"), ("butane-1-4-diamine", "butane-1,4-diamine"),
                                       (None, "4,4'-bipyridine"))):
        x = 0.15 + 3.32 * k
        panel(c, x, 0.15, x + 3.2, 4.25)
        c.text((x + 0.35, 3.9), STRUT + rf"\textbf{{{'ABCD'[k]}}}", gap=0)
        c.text((x + 1.6, 0.55), STRUT + words, gap=0, color="mutedtext", size="footnotesize")
        if name:
            put(c, molecule(name), (x + 1.6, 2.35), bond=0.45)
            continue
        r, y = 0.46, 2.35
        for s in (-1, 1):
            m = x + 1.6 + s * (0.5 * r + r + 0.02)
            ring = [(m + r * math.cos(math.radians(60 * j)), y + r * math.sin(math.radians(60 * j))) for j in range(6)]
            far = 0 if s > 0 else 3
            for j in range(6):
                p, q = ring[j], ring[(j + 1) % 6]
                cut = lambda a, b: (a[0] + 0.32 * (b[0] - a[0]), a[1] + 0.32 * (b[1] - a[1]))
                p2, q2 = (cut(p, q) if j == far else p), (cut(q, p) if (j + 1) % 6 == far else q)
                c.segment(p2, q2, color="ink", width=1.3)
                if j % 2 == 0:
                    inner = [(m + 0.8 * (a - m), y + 0.8 * (b - y)) for a, b in (p2, q2)]
                    c.segment(*inner, color="ink", width=1.1)
            c.label(ring[far], r"\mathrm{N}", pos="center", gap=0, color=AMM)
        c.segment((x + 1.6 - 0.25, y), (x + 1.6 + 0.25, y), color="ink", width=1.3)


@figure("i2-11-trap-of-the-unit", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The whole gain climbs in a straight line with the logarithm of the concentration that counts as 1: 50.6 kJ/mol below zero at 1 mol/L, 20.7 "
            "below zero at 55.5, zero at 902. The heat is a flat line at 29.2 below zero.")
def trap(c):
    page(c, FULL, 2.9)
    f = Frame(c, 1.6, 1.3, 12.9, 6.9, (-1, 3.4), (-70, 10))
    f.axes((), (-60, -40, -20, 0), "the concentration that counts as 1, in mol/L", "kJ/mol")
    whole = lambda v: NICKEL[1] + 3 * POWER * v
    same = -NICKEL[1] / (3 * POWER)
    assert abs(10 ** same - 902) < 3 and abs(whole(math.log10(WATER)) + 20.7) < 0.1
    for v, w in ((-1, "0.1"), (0, "1"), (1, "10"), (2, "100"), (3, "1000")):
        c.label((f.x(v), f.low - 0.14), w, pos="below", gap=1, size="footnotesize", tick=True)
    c.segment((f.left, f.y(NICKEL[2])), (f.right, f.y(NICKEL[2])), color=HEAT_HUE, width=1.6)
    c.segment(f.at(-1, whole(-1)), f.at(3.4, whole(3.4)), color="ink", width=1.8)
    c.text((f.left + 0.2, f.y(NICKEL[2]) + 0.3), STRUT + "heat", pos="right", gap=0, color=HEAT_HUE)
    c.label((f.left + 1.25, f.y(NICKEL[2]) + 0.3), r"-29.2", pos="right", gap=0, color=HEAT_HUE)
    for v, name, side in ((0, "-50.6", 1), (math.log10(WATER), "-20.7", 1), (same, "0", -1)):
        p = f.at(v, whole(v))
        c.circle(p, 0.12, fill="ink", color="ink")
        c.segment(p, (p[0], f.low), color="mutedtext", width=0.8, dash="dashed")
        if side > 0:
            c.label((p[0] - 0.2, p[1] + 0.25), name, pos="left", gap=0, halo=True)
    c.text((f.x(math.log10(WATER)) + 0.1, f.low + 0.35), STRUT + "55.5", pos="right", gap=0, color="mutedtext")
    c.text((f.x(same) - 0.1, f.low + 0.35), STRUT + "902", pos="left", gap=0, color="mutedtext")
    c.text((f.x(0.95), f.y(-58)), STRUT + "the whole gain", gap=0)
    assert FREE_HUE != BAD and beta("Ni2+", "en", 3) == 17.6 and en
