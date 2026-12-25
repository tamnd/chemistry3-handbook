"""I2, Chapter 11, Section 5: a ring that was closed before. fig:che-chain-ring, fig:che-ring-ready, fig:che-two-rings, fig:che-crown,
fig:che-which-fits, fig:che-check-table, and fig:che-summary."""

import math

from _i2 import STRUT, page
from _i2_02 import molecule, put
from _i2_11 import AMM, ENN, POWER
from _i2_11_draw import ACID, EDGE, SHORE, WATER_HUE, bow, dot, en, flat, panel, seat, six

from chb.figlib import FULL, figure, tint

NITROGEN, OXYGEN = "#1D4ED8", "#BE123C"


def zigzag(c, x, y, b):
    """2,3,2-tet by hand: four nitrogen atoms, with two, three and two carbon atoms between them, as a loose half circle. Returns the middles of
    the three stretches of carbon."""
    names = ["N", "", "", "N", "", "", "", "N", "", "", "N"]
    big = 2.05 * b
    first, last = 235, -55
    pts = []
    for k, n in enumerate(names):
        a = math.radians(first + (last - first) * k / (len(names) - 1))
        r = big + (0.2 if k % 2 else -0.2) * b
        pts.append((x + r * math.cos(a), y + r * math.sin(a)))
    for k in range(len(pts) - 1):
        p, q = pts[k], pts[k + 1]
        d = math.dist(p, q)
        cut = lambda u, v, on: (u[0] + (v[0] - u[0]) * 0.24 / d, u[1] + (v[1] - u[1]) * 0.24 / d) if on else u
        c.segment(cut(p, q, names[k]), cut(q, p, names[k + 1]), color="ink", width=1.3)
    for k, n in enumerate(names):
        if n:
            out = k in (0, 10)
            c.label(pts[k], r"\mathrm{NH_2}" if k == 10 else r"\mathrm{H_2N}" if out else r"\mathrm{N}", pos="center", gap=0, color=NITROGEN)
            if not out:
                a = math.atan2(pts[k][1] - y, pts[k][0] - x)
                c.label((pts[k][0] + 0.34 * math.cos(a), pts[k][1] + 0.34 * math.sin(a)), r"\mathrm{H}", pos="center", gap=0, color=NITROGEN)
    return pts


@figure("i2-11-open-chain-and-ring", size=(FULL, 2.7), aspect="auto", kind="structure",
        alt="Left: an open chain with four nitrogen atoms, and 2, 3 and 2 carbon atoms between them. Right: cyclam, a closed ring with four nitrogen "
            "atoms, and 2, 3, 2 and 3 carbon atoms between them.")
def chain_and_ring(c):
    page(c, FULL, 2.7)
    x, y, b = 3.3, 3.75, 1.02
    pts = zigzag(c, x, y, b)
    for i, j, n in ((0, 3, 2), (3, 7, 3), (7, 10, 2)):
        m = ((pts[i][0] + pts[j][0]) / 2, (pts[i][1] + pts[j][1]) / 2)
        d = math.dist(m, (x, y))
        k = 1.05 / d if d > 0.01 else 0
        c.label((x + (m[0] - x) * k, y + (m[1] - y) * k), rf"\mathbf{{{n}}}", pos="center", gap=0, color=ENN)
    mol = molecule("cyclam")
    d = put(c, mol, (10.1, 3.75), bond=0.82)
    n_at = [k + 1 for k, a in enumerate(mol.atoms) if a.symbol == "N"]
    assert len(n_at) == 4 and len(mol.atoms) == 14
    mid = [sum(d.atom(k)[u] for k in range(1, 15)) / 14 for u in (0, 1)]
    between = [n_at[(k + 1) % 4] - n_at[k] - 1 + (14 if k == 3 else 0) for k in range(4)]
    assert sorted(between) == [2, 2, 3, 3]
    for k, n in enumerate(between):
        p, q = d.atom(n_at[k]), d.atom(n_at[(k + 1) % 4])
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        f = 0.85
        c.label((mid[0] + (m[0] - mid[0]) * f, mid[1] + (m[1] - mid[1]) * f), rf"\mathbf{{{n}}}", pos="center", gap=0, color=ENN)
    c.text((3.3, 0.4), STRUT + "2,3,2-tet, open", gap=0, color="mutedtext")
    c.text((10.1, 0.4), STRUT + "cyclam, closed", gap=0, color="mutedtext")


@figure("i2-11-ring-is-ready", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Two rows with three steps. The open chain with four hands has water at each hand, must lose it, must fold, and then holds. The closed ring has "
            "less water inside, needs no folding, and holds.")
def ready(c):
    page(c, FULL, 2.3)
    c.text((1.75, 5.5), STRUT + "in water", gap=0, color="mutedtext")
    c.text((6.7, 5.5), STRUT + "ready to hold", gap=0, color="mutedtext")
    c.text((11.65, 5.5), STRUT + "at the metal", gap=0, color="mutedtext")
    for y, ring in ((4.1, False), (1.35, True)):
        for x0 in (0.15, 5.1, 10.05):
            panel(c, x0, y - 1.25, x0 + 3.2, y + 1.1)
        x = 1.75
        if ring:
            four(c, x, y - 0.08, 0.72, True)
            for u in (-0.25, 0.25):
                dot(c, (x + u, y - 0.08), WATER_HUE, 0.12, True)
        else:
            pts = [(x - 1.2, y + 0.45), (x - 0.42, y - 0.3), (x + 0.42, y + 0.3), (x + 1.2, y - 0.4)]
            c.path([pts[0], (x - 0.85, y - 0.2), pts[1], (x, y - 0.25), (x + 0.05, y + 0.2), pts[2], (x + 0.95, y + 0.25), pts[3]], color=ENN, width=1.7, smooth=True)
            for k, p in enumerate(pts):
                dot(c, p, ENN, 0.17)
                s = 1 if k in (0, 2) else -1
                dot(c, (p[0] + 0.32, p[1] + 0.32 * s), WATER_HUE, 0.12, True)
                dot(c, (p[0] - 0.3, p[1] + 0.36 * s), WATER_HUE, 0.12, True)
        four(c, 6.7, y - 0.08, 0.72, ring)
        four(c, 11.65, y - 0.08, 0.72, ring, "Ni")
        for x0, words in ((3.4, "water off"), (8.35, "")):
            c.arrow((x0 + 0.05, y - 0.08), (x0 + 1.6, y - 0.08), color="ink", width=1.5)
        c.text((4.22, y + 0.3), STRUT + ("water off" if ring else "water off,"), gap=0, color=WATER_HUE)
        if not ring:
            c.text((4.22, y - 0.5), STRUT + "folding", gap=0, color=ACID)


def four(c, x, y, r, ring, word=None):
    """Four hands at the corners of a square, joined by three bows (a chain) or four (a ring)."""
    pts = [(x + r * u, y + r * v) for u, v in ((-0.8, -0.8), (-0.8, 0.8), (0.8, 0.8), (0.8, -0.8))]
    for k in range(4 if ring else 3):
        c.path(bow(pts[k], pts[(k + 1) % 4], (x, y), 0.42), color=ENN, width=1.7)
    if word:
        for p in pts:
            c.segment((x, y), p, color=ENN, width=1.0)
        c.circle((x, y), 0.34, fill="#CBD5E1", color=EDGE, width=0.9)
        c.label((x, y), rf"\mathrm{{{word}}}", pos="center", gap=0, size="scriptsize", tick=True)
    for p in pts:
        dot(c, p, ENN, 0.17)


RINGS = (("Ni", 16.4, 22.2), ("Cu", 23.3, 27.2), ("Zn", 16.2, 15.5), ("Cd", 14.3, 11.2), ("Pb", 15.9, 10.8))


@figure("i2-11-cyclam-against-cyclen", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="For five metals the logarithm of the constant with the ring of twelve and the ring of fourteen. Nickel climbs from 16.4 to 22.2, copper from "
            "23.3 to 27.2. Zinc falls from 16.2 to 15.5, cadmium from 14.3 to 11.2, lead from 15.9 to 10.8.")
def rings(c):
    page(c, FULL, 2.8)
    low, high, y = 1.35, 6.4, lambda v: 1.35 + (v - 8) * (6.4 - 1.35) / 22
    for v in (10, 15, 20, 25, 30):
        c.segment((1.1, y(v)), (13.2, y(v)), color="light", width=0.7)
        c.label((1.0, y(v)), str(v), pos="left", gap=0, size="footnotesize", tick=True)
    c.label((1.1, 6.75), r"\log K", pos="right", gap=0)
    for k, (metal, twelve, fourteen) in enumerate(RINGS):
        x = 1.95 + 2.4 * k
        hue = "#15803D" if fourteen > twelve else "#BE123C"
        c.arrow((x, y(twelve)), (x + 1.1, y(fourteen)), color=hue, width=1.8)
        c.circle((x, y(twelve)), 0.13, fill="white", color=hue, width=1.4)
        c.circle((x + 1.1, y(fourteen)), 0.13, fill=hue, color=hue)
        c.label((x + 0.55, 0.85), rf"\mathrm{{{metal}^{{2+}}}}", pos="center", gap=0)
        c.label((x - 0.05, y(twelve) + (-0.35 if fourteen > twelve else 0.35)), str(twelve), pos="center", gap=0, size="footnotesize", tick=True, halo=True)
        c.label((x + 1.1, y(fourteen) + (0.35 if fourteen > twelve else -0.35)), str(fourteen), pos="center", gap=0, size="footnotesize", tick=True, halo=True)
    c.arrow((1.6, 0.35), (12.9, 0.35), color="mutedtext", width=1.0)
    c.text((7.2, 0.35), STRUT + "larger ion", gap=0, color="mutedtext", halo=True)
    c.circle((8.2, 6.8), 0.13, fill="white", color=EDGE, width=1.4)
    c.text((8.45, 6.8), STRUT + "ring of 12", pos="right", gap=0)
    c.circle((10.9, 6.8), 0.13, fill=EDGE, color=EDGE)
    c.text((11.15, 6.8), STRUT + "ring of 14", pos="right", gap=0)
    assert low < high and AMM and SHORE


@figure("i2-11-crown-and-cryptand", size=(FULL, 2.7), aspect="auto", kind="structure",
        alt="Left: a flat ring with six oxygen atoms and pairs of carbon atoms between them. Right: a cage with a nitrogen atom at each end, and "
            "three bridges between them, each with two oxygen atoms.")
def crown(c):
    page(c, FULL, 2.7)
    mol = molecule("18-crown-6")
    assert len(mol.atoms) == 18
    put(c, mol, (3.3, 3.75), bond=0.72)
    x, y = 10.0, 3.75
    ends = ((x - 2.45, y), (x + 2.45, y))
    for h, hue in ((1.75, "ink"), (0.0, "mutedtext"), (-1.75, "ink")):
        s = 1 if h >= 0 else -1
        if h:
            line = [ends[0], (x - 2.35, y + 0.75 * s), (x - 1.8, y + 1.2 * s), (x - 1.15, y + 1.0 * s), (x - 0.42, y + 1.55 * s),
                    (x + 0.42, y + 1.55 * s), (x + 1.15, y + 1.0 * s), (x + 1.8, y + 1.2 * s), (x + 2.35, y + 0.75 * s), ends[1]]
        else:
            line = [ends[0], (x - 1.95, y - 0.32), (x - 1.45, y + 0.22), (x - 0.85, y - 0.12), (x - 0.3, y + 0.28),
                    (x + 0.3, y - 0.28), (x + 0.85, y + 0.12), (x + 1.45, y - 0.22), (x + 1.95, y + 0.32), ends[1]]
        for k in range(9):
            p, q = line[k], line[k + 1]
            d = math.dist(p, q)
            cut = lambda u, v, on: (u[0] + (v[0] - u[0]) * 0.23 / d, u[1] + (v[1] - u[1]) * 0.23 / d) if on else u
            c.segment(cut(p, q, k in (0, 3, 6)), cut(q, p, k + 1 in (3, 6, 9)), color=hue, width=1.3)
        for k in (3, 6):
            c.label(line[k], r"\mathrm{O}", pos="center", gap=0, color=OXYGEN)
    for p in ends:
        c.label(p, r"\mathrm{N}", pos="center", gap=0, color=NITROGEN)
    c.text((3.3, 0.4), STRUT + "18-crown-6, a ring", gap=0, color="mutedtext")
    c.text((x, 0.4), STRUT + "[2.2.2], a cage", gap=0, color="mutedtext")


@figure("i2-11-which-ion-fits", size=(FULL, 1.75), aspect="auto", kind="graph",
        alt="Two bars for sodium in water, on a scale of the logarithm of the constant. The ring 15-crown-5: 0.58. The cage [2.2.1]: 5.40.")
def fits(c):
    page(c, FULL, 1.75)
    x0, s = 5.2, 1.25
    for v in range(0, 7):
        c.segment((x0 + s * v, 1.15), (x0 + s * v, 4.05), color="light", width=0.7)
        c.label((x0 + s * v, 1.0), str(v), pos="below", gap=1, size="footnotesize", tick=True)
    for y, name, words, v, hue in ((3.3, "a ring, 15-crown-5", "5 oxygen", 0.58, AMM), (1.85, "a cage, [2.2.1]", "5 oxygen, 2 nitrogen", 5.40, ENN)):
        c.text((0.2, y + 0.24), STRUT + name, pos="right", gap=0, color=hue)
        c.text((0.2, y - 0.28), STRUT + words, pos="right", gap=0, color="mutedtext")
        c.rounded_rect(x0, y - 0.3, x0 + s * v, y + 0.3, 0.02, fill=tint(hue, 0.6), color=hue, width=1.0)
        c.label((x0 + s * v + 0.15, y), f"{v:.2f}", pos="right", gap=0, color=hue, halo=True)
    c.label((x0 + s * 6, 0.3), r"\log K\ \mathrm{with\ Na^{+}}", pos="left", gap=0)
    assert abs(POWER * (5.40 - 0.58) - 27.5) < 0.05


@figure("i2-11-check-chelate-or-ring", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Four pairs. A: four single dots at a metal against two bows. B: a chain with four hands against a closed ring with four hands. C: two "
            "ligands with two hands against one ligand with the same four hands. D: chloride against water at one place.")
def pairs(c):
    page(c, FULL, 2.7)
    for k, name in enumerate("ABCD"):
        x0, y0 = 0.15 + 6.65 * (k % 2), 3.5 - 3.35 * (k // 2)
        panel(c, x0, y0, x0 + 6.5, y0 + 3.2)
        c.text((x0 + 0.35, y0 + 2.85), STRUT + rf"\textbf{{{name}}}", gap=0)
        l, r, y = x0 + 1.7, x0 + 4.8, y0 + 1.75
        c.text((x0 + 3.25, y), STRUT + "or", gap=0, color="mutedtext")
        if k == 0:
            flat(c, l, y, 0.95, [AMM] * 4, seats=4, turn=45, word="M", hub=0.36)
            flat(c, r, y, 0.95, [ENN] * 4, seats=4, turn=45, word="M", hub=0.36, chains=((0, 1, ENN), (2, 3, ENN)), bulge=0.45)
            words = ("4 ammonia", "2 en")
        elif k == 1:
            four(c, l, y, 0.95, False, "M")
            four(c, r, y, 0.95, True, "M")
            words = ("an open chain", "a closed ring")
        elif k == 2:
            hues = [ENN, ACID, ENN, ACID]
            flat(c, l, y, 0.95, hues, seats=4, turn=45, word="M", hub=0.36, chains=((0, 1, ENN), (2, 3, ENN)), bulge=0.45)
            flat(c, r, y, 0.95, hues, seats=4, turn=45, word="M", hub=0.36, chains=((0, 1, ENN), (1, 2, ENN), (2, 3, ENN)), bulge=0.45)
            words = ("2 glycinate", "one ligand, the same hands")
        else:
            for x, hue in ((l, "#15803D"), (r, WATER_HUE)):
                flat(c, x, y, 0.95, [hue] + [WATER_HUE] * 5, word="M", hub=0.36, size=0.19)
                p = seat(x, y, 0.95, 0)
                c.label((p[0] + 0.28, p[1] + 0.02), r"\mathrm{Cl^{-}}" if hue != WATER_HUE else r"\mathrm{H_2O}", pos="right", gap=0, color=hue)
            words = ("one chloride", "six water")
        for x, w in zip((l, r), words):
            c.text((x, y0 + 0.35), STRUT + w, gap=0, color="mutedtext")


@figure("i2-11-summary-three-effects", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="Three cards. Chelate effect: two hands on one chain; more particles go free; nickel gains 8.87 powers of ten. Macrocyclic effect: the ends are "
            "tied; the count stays the same; nickel gains 6.8. Cage: a lid on the ring; sodium gains 4.82, with two hands more.")
def three(c):
    page(c, FULL, 2.95)
    cards = (("two hands tied", "chelate effect", ("more particles", "go free"), ("6 ammonia, 3 en", "on nickel"), "8.87", ENN),
             ("the ends tied too", "macrocyclic effect", ("the count of particles", "stays the same"), ("chain, ring of 14", "on nickel"), "6.8", "#7C3AED"),
             ("a lid on the ring", "cage", ("no count: the cage", "has two hands more"), ("crown, cage", "on sodium"), "4.82", "#B45309"))
    assert abs(5.40 - 0.58 - 4.82) < 1e-9
    for k, (head, name, count, example, gain, hue) in enumerate(cards):
        x0 = 0.15 + 4.43 * k
        m = x0 + 2.14
        panel(c, x0, 0.15, x0 + 4.28, 7.3, fill=tint(hue, 0.95), hue=hue)
        c.text((m, 6.9), STRUT + rf"\textbf{{{name}}}", gap=0, color=hue)
        c.text((m, 6.35), STRUT + head, gap=0)
        if k == 0:
            en(c, m, 5.0, 0.6, 0, r=0.2)
        elif k == 1:
            four(c, m, 5.05, 0.8, True)
        else:
            four(c, m, 5.05, 0.8, True)
            c.path([(m - 0.64, 5.69), (m - 0.2, 5.25), (m + 0.2, 4.85), (m + 0.64, 4.41)], color=hue, width=2.2, smooth=True)
        c.segment((x0 + 0.3, 3.95), (x0 + 3.98, 3.95), color=hue, width=0.7)
        for j, w in enumerate(count):
            c.text((m, 3.5 - 0.5 * j), STRUT + w, gap=0)
        for j, w in enumerate(example):
            c.text((m, 2.15 - 0.5 * j), STRUT + w, gap=0, color="mutedtext")
        c.label((m, 0.75), rf"\Delta\log K = \mathbf{{{gain}}}" if k else rf"\Delta\log\beta = \mathbf{{{gain}}}", pos="center", gap=0, color=hue)
    assert six
