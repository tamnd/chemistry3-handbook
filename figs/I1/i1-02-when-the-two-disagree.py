"""I1, Chapter 2, Section 6: silver, copper and thallium, the shared pair, and the way of the ions into water."""

import itertools
import math

import numpy as np
from _i1_02 import CELL, HEAT, ION, MARK, PULL, PUSH, SIZE, lattice, page, say, solid, tint

from chb.figlib import FULL, figure
from chb.figlib import elements as el
from chb.figlib import physics as ph

NARROW = 0.9 * FULL
# Three ladders that are not in the data set. The heats are single values of the edition of 1982, kJ/mol.
ONLY_1982 = {"AgBr": 1021.73 - 219.07 + 100.37, "CuBr": 1089.986 - 219.07 + 104.6, "CuI": 1089.986 - 197.0 + 67.8}


@figure("i1-02-silver-does-not-fit", size=(FULL, 2.3), kind="graph",
        alt="Bars for fourteen salts, ladder minus estimate. Seven salts of the alkali metals have low bars between 30 and 48 "
            "kJ/mol. TlCl has 83 and TlBr 87, AgCl 133, CuCl 132, AgBr 146, CuBr 149 and CuI 175.")
def silver_does_not_fit(c):
    page(c, FULL, 2.3)
    f = ph.Frame(c, (0, 15.2), (0, 200), box=(1.3, 0.75, 12.75, 5.25))
    f.axes("", r"\text{ladder} - \text{estimate}", "", "kJ/mol", xticks=(), yticks=(0, 50, 100, 150, 200))
    low = ("LiF", "NaF", "NaCl", "KCl", "RbCl", "CsCl", "CsBr")
    high = (("TlCl", 83), ("TlBr", 87), ("CuCl", 132), ("AgCl", 133), ("AgBr", 146), ("CuBr", 149), ("CuI", 175))
    for i, (s, want) in enumerate([(s, None) for s in low] + list(high)):
        gap = ONLY_1982.get(s) or lattice(s)
        gap -= CELL[s][2]
        assert 29 < gap < 48.5 if want is None else abs(gap - want) < 1.3, (s, gap)
        x = 0.75 + i + (0.6 if want else 0)
        a, b = f(x - 0.34, 0), f(x + 0.34, gap)
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(PUSH, 0.25) if want else tint(PULL, 0.45), color="ink", width=0.7)
        c.label(f(x, 0), rf"\mathrm{{{s}}}", pos="below", gap=4, size="footnotesize")
        c.label(f(x, gap), f"{want or round(gap)}", pos="above", gap=2, size="footnotesize")
    c.text(f(3.75, 92), "alkali metals", size="footnotesize", color=PULL)
    c.text(f(10.2, 182), "thallium, copper, silver", size="footnotesize", color=PUSH)


@figure("i1-02-from-balls-to-pairs", size=(FULL, 1.65), panels=4, kind="drawing",
        alt="Four steps. First, two round clouds side by side, plus and minus. Second, the cloud of the negative ion has a bulge "
            "toward the metal ion. Third, the bulge covers a part of the metal ion. Fourth, one common cloud lies around both, "
            "with a pair of dots between the two nuclei. In the steps before, the pair stands nearer to the negative ion.")
def from_balls_to_pairs(*panels):
    names = ("two balls", "the cloud leans", "a part is shared", "a common pair")
    for c, bulge, name in zip(panels, (0.0, 0.32, 0.95, None), names, strict=True):
        c.view(-1.72, 1.72, -1.2, 1.2)
        m, x, rm, rx = -0.95, 0.55, 0.52, 0.95
        t = np.linspace(0, 2 * math.pi, 121)
        c.circle((m, 0), rm, fill=tint(el.colour("Cu"), 0.55), color="ink", width=0.8)
        for i in range(6):
            q = 1 - 0.14 * i
            if bulge is None:
                pts = [(-0.18 + 1.42 * q * math.cos(a), (0.82 + 0.13 * math.cos(a)) * q * math.sin(a)) for a in t]
            else:
                r = [rx * q + bulge * q * math.exp(-((a - math.pi) / 0.55) ** 2) for a in t]
                pts = [(x + b * math.cos(a), b * math.sin(a)) for a, b in zip(t, r, strict=True)]
            c.polygon(pts, fill=tint(el.colour("Cl"), 0.8 - 0.1 * i), color="ink" if i == 0 else "none", width=0.8 if i == 0 else 0)
        if bulge is not None and bulge > 0.5 or bulge is None:
            c.circle((m, 0), rm, fill="none", color="ink", width=0.6)
        c.label((m - 0.12, 0), "+", pos="center")
        if bulge is not None:
            c.label((x + 0.25, 0), "-", pos="center")
        pair = {0.0: x - 0.62, 0.32: x - 0.85, 0.95: x - 1.02, None: -0.28}[bulge]
        for s in (-0.09, 0.09):
            c.point((pair, s), r=2.0)
        c.caption = name


TURN, TILT, PICK = 12, 10, 2          # so that all four lines of one copper ion can be seen


@figure("i1-02-four-neighbours", size=(0.86 * FULL, 2.35), panels=2, kind="crystal",
        alt="Two crystal cells. In rock salt the ion in the middle has six neighbours on three lines. In the zinc blende pattern "
            "each copper stands inside a tetrahedron of four chlorines, and four copper atoms fill half of the holes of the cell.")
def four_neighbours(*panels):
    grid = list(itertools.product((-1, 0, 1), repeat=3))
    unit = list(itertools.product((-1, 1), repeat=3))
    edges = [(p, q, "muted", 0.7) for p, q in itertools.combinations(unit, 2) if sum(a != b for a, b in zip(p, q, strict=True)) == 1]
    a, b = panels
    for c in panels:
        c.view(-1.75, 1.75, -1.6, 1.6)
    balls = [(p, "Cl" if sum(p) % 2 else "Na", 0, 0.23 if sum(p) % 2 else 0.17, False, "mark") for p in grid]
    near = [p for p in grid if sum(map(abs, p)) == 1]
    assert len(near) == 6
    solid(a, (0, 0), 0.98, balls, edges + [((0, 0, 0), p, PULL, 2.2) for p in near], turn=22, tilt=15)
    fcc = [p for p in grid if sum(map(abs, p)) in (1, 3)]                     # corners and middles of the faces
    holes = [(-0.5, -0.5, -0.5), (0.5, 0.5, -0.5), (0.5, -0.5, 0.5), (-0.5, 0.5, 0.5)]
    lines = list(edges)
    for i, h in enumerate(holes):
        four = [p for p in fcc if abs(sum((u - v) ** 2 for u, v in zip(p, h, strict=True)) - 0.75) < 1e-9]
        assert len(four) == 4
        lines += [(h, p, PULL if i == PICK else "muted", 2.6 if i == PICK else 1.0) for p in four]
    balls = [(p, "Cl", 0, 0.19, False, "mark") for p in fcc] + [(h, "Cu", 0, 0.19, False, "mark") for h in holes]
    solid(b, (0, 0), 0.98, balls, lines, turn=TURN, tilt=TILT)
    a.caption, b.caption = "rock salt: six", "zinc blende: four"


def two_ways(c, x, salt, top, base, k, y0, prints, diff):
    """Free ions at the top, the crystal on the left and the ions in water on the right. Energies from the free ions down."""
    metal, other = salt[:-2], salt[-2:]
    crystal = lattice(salt)
    water = ION[metal + "+"] - HEAT[metal + "+(aq)"] + ION[other + "-"] - HEAT[other + "-(aq)"]
    say(crystal, prints[0], 1, 1.0)
    say(water, prints[1], 1, 1.0)
    crystal, water = prints                                              # the drawing keeps the printed values
    c.segment((x, top), (x + 5.4, top), width=1.8)
    c.label((x + 2.7, top), rf"\mathrm{{{metal}^+ + {other}^-}}\ \text{{free}}", pos="above", gap=3, size="footnotesize")
    for u, e, colour, words in ((x + 0.75, crystal, MARK, "crystal"), (x + 4.65, water, PULL, "in water")):
        y = y0 + k * (base - e)
        c.segment((u - 0.75, y), (u + 0.75, y), width=1.8, color=colour)
        cut = top - 1.3
        c.segment((u, top), (u, cut), color=colour, width=2.4)
        c.arrow((u, cut - 0.22), (u, y), color=colour, width=2.4)
        for v in (cut, cut - 0.22):
            c.segment((u - 0.2, v - 0.08), (u + 0.2, v + 0.08), color="ink", width=0.9)
        c.label((u, cut - 0.75), f"-{e}", pos="right" if u < x + 2 else "left", gap=5, color=colour, size="footnotesize")
        c.text((u, y), words, pos="below", gap=4, color=colour, size="footnotesize")
    a, b = y0 + k * (base - crystal), y0 + k * (base - water)
    m = x + 2.7
    c.segment((x + 1.5, a), (m + 0.4, a), color=MARK, width=0.7, dash="dashed")
    c.segment((m - 0.4, b), (x + 3.9, b), color=PULL, width=0.7, dash="dashed")
    assert abs(abs(crystal - water) - diff) < 0.06
    return m, a, b


@figure("i1-02-salt-in-water-ladder", size=(FULL, 2.75), kind="energy-profile",
        alt="Two pairs of steps down from the free ions, on one scale with a cut axis. For NaCl the crystal lies at minus 787.4 and "
            "the ions in water at minus 783.5, nearly level, so dissolving costs 3.9. For AgCl the crystal lies at minus 915.7 "
            "and the ions in water at minus 850.2, so dissolving costs 65.5 kJ/mol.")
def salt_in_water_ladder(c):
    page(c, FULL, 2.75)
    for x, salt, prints, diff in ((0.4, "NaCl", (787.4, 783.5), 3.9), (7.6, "AgCl", (915.7, 850.2), 65.5)):
        m, a, b = two_ways(c, x, salt, 6.3, 920, 0.021, 0.7, prints, diff)
        if diff > 10:
            c.arrow((m, a), (m, b), color=PUSH, width=2.2)
            c.label((m, (a + b) / 2), f"+{diff}", pos="right", gap=4, color=PUSH, size="footnotesize")
        else:
            c.label((m, b), f"+{diff}", pos="above", gap=4, color=PUSH, size="footnotesize")


@figure("i1-02-hydration-over-size", size=(NARROW, 2.2), kind="graph",
        alt="Five points that fall from left to right: lithium with 68 pm and 248 kJ/mol, sodium 99 and 133, potassium 134 and 50, "
            "rubidium 149 and 25, caesium 177 and 0.")
def hydration_over_size(c):
    page(c, NARROW, 2.2)
    f = ph.Frame(c, (50, 200), (0, 300), box=(1.4, 0.75, 10.5, 5.1))
    f.axes(r"\text{size of the ion}", r"\text{more than}\ \mathrm{Cs^+}", "pm", "kJ/mol", xticks=(50, 100, 150, 200), yticks=(0, 100, 200, 300))
    held = {m: ION[m + "+"] - HEAT[m + "+(aq)"] for m in ("Li", "Na", "K", "Rb", "Cs")}
    pts = []
    for m, want in (("Li", 248), ("Na", 133), ("K", 50), ("Rb", 25), ("Cs", 0)):
        assert abs(held[m] - held["Cs"] - want) < 1.2, (m, held[m] - held["Cs"])
        pts.append((f(SIZE[m], want), m, want))
    c.path([p for p, *_ in pts], color="muted", width=0.8, dash="dashed")
    for p, m, want in pts:
        c.point(p, r=3.0, color=MARK)
        c.label(p, rf"\mathrm{{{m}^+}}\quad {want}", pos="above right", gap=3, size="footnotesize")


@figure("i1-02-check-warm-or-cold", size=(NARROW, 2.5), kind="energy-profile",
        alt="Two pairs of steps down from the free ions, with a cut axis. For LiCl the crystal lies at minus 861.3 and the ions in "
            "water at minus 898.3. For KCl the crystal lies at minus 717.9 and the ions in water at minus 700.7.")
def check_warm_or_cold(c):
    page(c, NARROW, 2.5)
    for x, salt, prints, diff in ((0.2, "LiCl", (861.3, 898.3), 37.0), (6.4, "KCl", (717.9, 700.7), 17.2)):
        two_ways(c, x, salt, 5.6, 900, 0.0125, 0.6, prints, diff)
