"""I1, Chapter 2, Section 5: the short formula, the sizes of the ions and what they can foretell."""

import math

import numpy as np
from _i1_02 import CELL, MARK, PULL, PUSH, SIZE, ion, lattice, page, say, tint

from chb.figlib import FULL, figure
from chb.figlib import elements as el
from chb.figlib import physics as ph

NARROW = 0.9 * FULL


def short(ions, charges, r):
    """The short formula of Kapustinskii, r in pm, the result in kJ/mol."""
    return 121380 * ions * charges / r * (1 - 34.5 / r)


@figure("i1-02-guess-without-a-structure", size=(FULL, 1.75), kind="drawing",
        alt="Three cards and a result. Count the ions of CaCl2: one calcium and two chloride ions, three. Multiply the charges: "
            "2 times 1. Add two sizes: 104 and 180 make 284 pm, shown as two balls that touch. An arrow leads to 2254 kJ/mol.")
def guess(c):
    page(c, FULL, 1.75)
    w = 3.05
    for i, words in enumerate(("count the ions", "multiply the charges", "add two sizes")):
        x = 0.1 + i * (w + 0.3)
        m = x + w / 2
        c.rounded_rect(x, 0.12, x + w, 4.3, 0.14, fill="white", color="muted", width=0.8)
        c.text((m, 3.92), words, size="footnotesize")
        if i == 0:
            for dx, s, r in ((-1.0, "Cl", 0.46), (0, "Ca", 0.3), (1.0, "Cl", 0.46)):
                ion(c, m + dx, 2.4, s, r)
            c.label((m, 0.75), r"\nu = 3", pos="center")
        elif i == 1:
            ion(c, m - 0.62, 2.4, "Ca", 0.42)
            c.label((m, 2.4), r"\times", pos="center")
            ion(c, m + 0.62, 2.4, "Cl", 0.42)
            c.label((m, 0.75), r"2 \times 1 = 2", pos="center")
        else:
            k = 0.0044
            a, b = k * SIZE["Ca"], k * SIZE["Cl"]
            left = m - a - b
            y = 2.5
            c.circle((left + a, y), a, fill=tint(el.colour("Ca"), 0.3), width=0.8)
            c.circle((left + 2 * a + b, y), b, fill=tint(el.colour("Cl"), 0.3), width=0.8)
            c.segment((left + a, y), (left + 2 * a + b, y), width=1.6, color=PULL)
            c.point((left + a, y), r=1.8)
            c.point((left + 2 * a + b, y), r=1.8)
            c.label((left + a / 2 + 0.05, y - b), "104", pos="below", gap=3, size="footnotesize")
            c.label((left + 2 * a + b, y - b), "180", pos="below", gap=3, size="footnotesize")
            assert round(SIZE["Ca"] + SIZE["Cl"]) == 284
            c.label((m, 0.75), r"r = 284\ \mathrm{pm}", pos="center")
    x = 3 * (w + 0.3) - 0.12
    c.arrow((x, 2.2), (x + 0.75, 2.2), width=1.8, color=MARK)
    c.text((x + 0.85, 2.95), "about", pos="right", gap=2, size="footnotesize")
    c.label((x + 0.85, 2.2), say(short(3, 2, SIZE["Ca"] + SIZE["Cl"]), 2254, 0, 0.6), pos="right", gap=2, color=MARK, size="normalsize")
    c.text((x + 0.85, 1.5), "kJ/mol", pos="right", gap=2, size="footnotesize")


@figure("i1-02-chlorides-touch", size=(FULL, 2.6), panels=2, kind="crystal",
        alt="One layer of potassium chloride and one of lithium chloride, drawn to one scale. In the first each chloride touches "
            "four potassium ions, and the chlorides stand apart. In the second the chlorides nearly touch each other, and a "
            "small lithium ion stands in each hole with free space around it.")
def chlorides_touch(*panels):
    for c, metal, r0 in zip(panels, ("K", "Li"), (CELL["KCl"][0], CELL["LiCl"][0]), strict=True):
        box = (-640, -500, 640, 500)
        c.view(-660, 660, -520, 520)
        gap = math.sqrt(2) * r0 - 2 * SIZE["Cl"]
        assert (metal == "K" and gap > 80 and abs(r0 - SIZE["K"] - SIZE["Cl"]) < 0.2) or (metal == "Li" and 0 < gap < 4)
        for i in range(-4, 5):
            for j in range(-3, 4):
                s = "Cl" if (i + j) % 2 else metal
                x, y = i * r0, j * r0
                r = SIZE[s]
                if abs(x) - r < 640 and abs(y) - r < 500:
                    t = np.linspace(0, 2 * math.pi, 181)
                    pts = [(min(max(x + r * math.cos(a), box[0]), box[2]), min(max(y + r * math.sin(a), box[1]), box[3])) for a in t]
                    c.polygon(pts, fill=tint(el.colour(s), 0.25), color="ink", width=0.7)
        c.polygon([(-640, -500), (640, -500), (640, 500), (-640, 500)], fill="none", color="ink", width=1.2)
        if metal == "K":
            a, b, colour = (0, 0), (0, r0), PULL
        else:
            a, b, colour = (0, r0), (r0, 0), PUSH
        c.segment(a, b, color=colour, width=2.0)
        c.point(a, r=2.0, color=colour)
        c.point(b, r=2.0, color=colour)
        c.caption = r"$\mathrm{KCl}$: neighbours touch at $314.7\ \mathrm{pm}$" if metal == "K" else r"$\mathrm{LiCl}$: chlorides touch at $363\ \mathrm{pm}$"
    assert round(CELL["KCl"][0], 1) == 314.7 and round(math.sqrt(2) * CELL["LiCl"][0]) == 363


HALIDES = [s for s in CELL if s[:2] in ("Li", "Na", "Rb", "Cs") or (s[0] == "K" and s[1] in "FCBI")]


@figure("i1-02-small-and-charged", size=(FULL, 3.1), kind="graph",
        alt="Lattice enthalpy against the distance of the neighbours. The halides of the alkali metals lie on a low curve, from "
            "caesium iodide at 396 pm and 608 kJ/mol to lithium fluoride at 201 pm and 1046. The fluorides of magnesium, "
            "calcium, strontium and barium lie on a high curve between 2961 and 2357 kJ/mol.")
def small_and_charged(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (190, 410), (0, 3200), box=(1.5, 0.95, 12.6, 7.6))
    f.axes(r"r_0", r"\text{lattice enthalpy}", "pm", "kJ/mol", xticks=(200, 250, 300, 350, 400), yticks=(0, 1000, 2000, 3000))
    for ions, charges, r0, r1, colour in ((2, 1, 195, 405, PULL), (3, 2, 198, 275, PUSH)):
        c.path([f(r, short(ions, charges, r)) for r in np.linspace(r0, r1, 200)], color=colour, width=1.0)
    assert len(HALIDES) == 16, HALIDES
    for s in HALIDES:
        c.point(f(CELL[s][0], lattice(s)), r=2.4, color=PULL)
    for s, side in (("LiF", "above"), ("LiCl", "above"), ("NaCl", "above"), ("KCl", "above"), ("CsI", "above")):
        c.label(f(CELL[s][0], lattice(s)), rf"\mathrm{{{s}}}", pos=side, gap=4, size="footnotesize", color=PULL)
    for m, value in (("Mg", 2961), ("Ca", 2635), ("Sr", 2496), ("Ba", 2357)):
        e = lattice(m + "F2")
        say(e, value, 0, 0.6)
        p = f(SIZE[m] + SIZE["F"], e)
        c.point(p, r=2.8, color=PUSH, hollow=True)
        c.label(p, rf"\mathrm{{{m}F_2}}", pos="above right", gap=3, size="footnotesize", color=PUSH)
    c.label(f(300, 2350), r"\mathrm{M^{2+}}\ \text{and two}\ \mathrm{F^-}", pos="right", gap=2, color=PUSH)
    c.label(f(300, 1150), r"\mathrm{M^+}\ \text{and}\ \mathrm{X^-}", pos="right", gap=2, color=PULL)


@figure("i1-02-melting-follows-lattice", size=(NARROW, 2.3), kind="graph",
        alt="Four points that rise from left to right: sodium iodide with 700 kJ/mol and 933 K, the bromide with 751 and 1020, "
            "the chloride with 787 and 1074, the fluoride with 928 and 1269.")
def melting_follows_lattice(c):
    page(c, NARROW, 2.3)
    f = ph.Frame(c, (650, 1000), (850, 1350), box=(1.6, 0.95, 10.7, 5.5))
    f.axes(r"\text{lattice enthalpy}", r"\text{melting point}", "kJ/mol", "K", xticks=range(650, 1001, 50), yticks=range(900, 1301, 100), xat=850)
    for s, t in (("NaI", 933), ("NaBr", 1020), ("NaCl", 1073.8), ("NaF", 1269)):
        p = f(lattice(s), t)
        c.point(p, r=3.0, color=MARK)
        c.label(p, rf"\mathrm{{{s}}}\quad {t:.0f}", pos="below right", gap=3, size="footnotesize")


SIX = ["LiF", "LiCl", "LiBr", "NaF", "NaCl", "NaBr", "NaI", "KF", "KCl", "KBr", "KI", "RbCl", "RbBr", "RbI"]
EIGHT = ["CsCl", "CsBr", "CsI"]


def ratio(salt):
    metal = salt[:2] if salt[:2] in SIZE else salt[0]
    a, b = SIZE[metal], SIZE[salt[len(metal):]]
    return min(a, b) / max(a, b)


@figure("i1-02-size-ratio-map", size=(FULL, 2.6), kind="graph",
        alt="The ratio of the sizes from 0.3 to 1, with three bands: up to 0.414 four neighbours, up to 0.732 six, above it "
            "eight. In the upper row stand the 14 salts that have six neighbours: two in the first band, seven in the second, "
            "five in the third. In the lower row stand the three caesium salts with eight neighbours, all in the third band. "
            "Ten points are full and seven are open.")
def size_ratio_map(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0.3, 1.02), (0, 1), box=(1.75, 0.95, 13.2, 6.3))
    limits = (0.3, 0.414, 0.732, 1.02)
    for i, (n, colour) in enumerate(((4, "#FDE9D9"), (6, "#DCE9FB"), (8, "#DDF1E6"))):
        a, b = f(limits[i], 0), f(limits[i + 1], 1)
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=colour, color="none", width=0)
        c.label(((a[0] + b[0]) / 2, b[1] - 0.32), rf"\text{{rule: }}{n}", pos="center")
    c.segment(f(0.3, 0), f(1.02, 0), width=1.0)
    for x, words in ((0.3, "0.3"), (0.414, "0.414"), (0.5, "0.5"), (0.6, "0.6"), (0.732, "0.732"), (0.8, "0.8"), (0.9, "0.9"), (1.0, "1.0")):
        c.tick(f(x, 0), (0, 1))
        c.label(f(x, 0), words, pos="below", gap=3, size="footnotesize", tick=True)
    c.text((7.4, 0.12), "small size divided by large size", size="footnotesize")
    good = 0
    for row, have, names in ((0.5, 6, SIX), (0.13, 8, EIGHT)):
        c.segment(f(0.3, row), f(1.02, row), color="muted", width=0.6)
        c.text((1.65, f(0.3, row)[1]), f"has {have}", pos="left", gap=0, size="footnotesize")
        for s in sorted(names, key=ratio):
            q = ratio(s)
            rule = 4 if q < 0.414 else 6 if q < 0.732 else 8
            good += rule == have
            h = 0.6 + 0.5 * (s in ("LiCl", "LiF", "RbI", "NaF", "RbCl")) - 1.15 * (s in ("NaBr", "KBr", "KCl"))
            p = f(q, row)
            c.segment(p, (p[0], p[1] + h - 0.12 * (1 if h > 0 else -1)), color="muted", width=0.5)
            c.point(p, r=3.0, color=MARK if rule == have else PUSH, hollow=rule != have)
            c.label((p[0], p[1] + h), rf"\mathrm{{{s}}}", pos="center", size="footnotesize")
    assert good == 10


@figure("i1-02-check-rank-four", size=(FULL, 1.5), panels=4, kind="drawing",
        alt="The ions of one formula, drawn to one scale. CsI: two large ions with one charge each. NaCl: a small and a large ion "
            "with one charge each. CaF2: one ion with two charges and two with one. MgO: a small ion and a larger one with two "
            "charges each.")
def check_rank_four(*panels):
    k = 0.0036
    for c, (name, row) in zip(panels, (("CsI", ("Cs", "I")), ("NaCl", ("Na", "Cl")), ("CaF_2", ("F", "Ca", "F")), ("MgO", ("Mg", "O"))), strict=True):
        c.view(-1.55, 1.55, -1.25, 1.0)
        x = -sum(k * SIZE[s] for s in row)
        for s in row:
            r = k * SIZE[s]
            q = {"Cs": "+", "Na": "+", "Ca": "2+", "Mg": "2+", "I": "-", "Cl": "-", "F": "-", "O": "2-"}[s]
            c.circle((x + r, 0.05), r, fill=tint(el.colour(s), 0.45), width=0.8)
            c.label((x + r, 0.05), q, pos="center", size="footnotesize")
            x += 2 * r
        c.label((0, -1.05), rf"\mathrm{{{name}}}", pos="center")
