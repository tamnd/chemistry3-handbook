"""I1, Chapter 2, Section 2: formulas with too much and with too little of the halogen, judged by the ladder."""

import math

from _i1_02 import DOWN, HEAT, ION, MARK, UP, WRONG, lattice, level, page, say, step, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

NARROW = 0.9 * FULL
LEND = lattice("MgCl2")
NACL2 = ION["Na2+"] + 2 * ION["Cl-"] - LEND
MGCL = ION["Mg+"] + ION["Cl-"] - lattice("NaCl")
NA, HALF_CL2 = HEAT["Na(g)"], HEAT["Cl(g)"]
SERIES = ("#1D4ED8", "#B45309", "#0D9488")


def prices(metal, n):
    """What the electrons 1 to n cost, kJ/mol at 25 degrees."""
    names = [metal + (f"{k}+" if k > 1 else "+") for k in range(1, n + 1)]
    at = [HEAT[metal + "(g)"]] + [ION[k] for k in names]
    return [b - a for a, b in zip(at, at[1:], strict=False)]


@figure("i1-02-second-electron-wall", size=(FULL, 2.35), kind="graph",
        alt="Bars for the cost of each electron. Lithium: 526, then 7304. Sodium: 502, then 4568. Potassium: 425, then "
            "3058. Magnesium: 744, 1457, then 7739. Aluminium: 583, 1823, 2751, with no wall among the three. The tall dark "
            "bars are electrons of an inner shell.")
def second_electron_wall(c):
    page(c, FULL, 2.35)
    f = ph.Frame(c, (0, 13), (0, 8000), box=(1.3, 0.75, 13.0, 5.35))
    f.axes("", "", "", "", xticks=(), yticks=(0, 2000, 4000, 6000, 8000), over=0.2)
    c.text((1.35, 5.72), "kJ/mol", pos="right", gap=0, size="footnotesize")
    outer = {"Li": 1, "Na": 1, "K": 1, "Mg": 2, "Al": 3}
    shown = {"Li": (526.4, 7304.3), "Na": (502.0, 4567.6), "K": (425.0, 3058.0), "Mg": (743.9, 1456.9, 7738.8),
             "Al": (583.0, 1822.9, 2751.0)}
    x = 0.35
    for metal, n in outer.items():
        cost = prices(metal, len(shown[metal]))
        x0 = x
        for k, (e, p) in enumerate(zip(cost, shown[metal], strict=True)):
            inner = k >= n
            a, b = f(x, 0), f(x + 0.72, e)
            c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=MARK if inner else tint(MARK, 0.7), color="ink", width=0.6)
            c.label(((a[0] + b[0]) / 2, b[1]), say(e, p, 0), pos="above", gap=2.5, size="footnotesize")
            c.label(((a[0] + b[0]) / 2, a[1]), str(k + 1), pos="below", gap=2.5, size="footnotesize", tick=True)
            if inner:
                c.text((a[0] + 0.02, (a[1] + b[1]) / 2 + 0.3), "wall", pos="left", gap=3, size="footnotesize")
            x += 0.86
        c.text(f((x0 + x - 0.14) / 2, 0) + (0, -0.52), {"Li": "lithium", "Na": "sodium", "K": "potassium", "Mg": "magnesium", "Al": "aluminium"}[metal],
               size="footnotesize")
        x += 0.62


@figure("i1-02-ladder-of-nacl2", size=(FULL, 3.4), kind="energy-profile",
        alt="Two ladders on one scale from minus 500 to 5500 kJ/mol. NaCl: up 731, down 355, then down 787 to the crystal at "
            "minus 411. NaCl2: up 5420 for sodium with two charges and two chlorine atoms, down 710, then down 2524 with "
            "the borrowed lattice. It ends at plus 2187, high above the elements. A grey band shows 10 percent of the loan.")
def ladder_of_nacl2(c):
    page(c, FULL, 3.4)
    f = ph.Frame(c, (0, 1), (-600, 5600), box=(1.45, 0.3, 13.2, 8.1))
    f.axes("", "", "", "", xticks=(), yticks=(0, 1000, 2000, 3000, 4000, 5000), over=0.2, grid=False)
    c.text((1.5, 8.35), "kJ/mol", pos="right", gap=0, size="footnotesize")
    y = lambda e: f(0, e)[1]
    for x0, x1 in ((1.45, 4.55), (5.6, 13.2)):
        c.segment((x0, y(0)), (x1, y(0)), color="muted", width=0.8, dash="dashed")
    c.text((10.6, y(0)), "elements", pos="above", gap=2, size="footnotesize")
    # NaCl
    top = ION["Na+"] + HALF_CL2
    free = ION["Na+"] + ION["Cl-"]
    c.segment((2.7, y(top)), (3.5, y(top)), width=1.5)
    c.segment((3.5, y(free)), (4.7, y(free)), width=1.5)
    c.segment((4.3, y(HEAT["NaCl(cr)"])), (6.1, y(HEAT["NaCl(cr)"])), width=1.8)
    step(c, 2.7, y(0), y(top), "+" + say(top, 731, 0), pos="left", gap=3)
    step(c, 3.5, y(top), y(free))
    step(c, 4.5, y(free), y(HEAT["NaCl(cr)"]), "-" + say(lattice("NaCl"), 787, 0), pos="right", at=0.478)
    c.label((6.15, y(HEAT["NaCl(cr)"])), r"\mathrm{NaCl(s)}\ \,{-}411", pos="right", gap=2, size="footnotesize")
    c.label((4.75, y(free)), r"\mathrm{Na^+ + Cl^-}", pos="right", gap=2, size="footnotesize")
    # NaCl2
    x = 7.9
    up = ION["Na2+"] + 2 * HALF_CL2
    free = ION["Na2+"] + 2 * ION["Cl-"]
    c.segment((x, y(up)), (x + 1.3, y(up)), width=1.5)
    c.segment((x + 1.3, y(free)), (x + 3.0, y(free)), width=1.5)
    c.label((x + 2.3, y(free)), r"\mathrm{Na^{2+} + 2\,Cl^-}", pos="above", gap=4, size="footnotesize")
    step(c, x, y(0), y(up), "+" + say(up, 5420, 0), pos="left", at=0.55)
    step(c, x + 1.3, y(up), y(free), "-" + say(up - free, 710, 0), pos="left", gap=3)
    band = 0.1 * LEND
    c.polygon([(x + 2.1, y(NACL2 - band)), (x + 5.2, y(NACL2 - band)), (x + 5.2, y(NACL2 + band)), (x + 2.1, y(NACL2 + band))],
              fill=tint("muted", 0.72), color="none", width=0)
    c.segment((x + 2.1, y(NACL2)), (x + 5.2, y(NACL2)), width=1.8, dash="dashed")
    step(c, x + 2.5, y(free), y(NACL2), "-" + say(LEND, 2524, 0), pos="right", at=0.45, width=2.6)
    c.text((x + 2.5, y(free - 0.45 * LEND) - 0.42), "on loan", pos="right", gap=4, color=DOWN, size="footnotesize")
    c.label((x + 3.75, y(NACL2 - band)), rf"\mathrm{{NaCl_2(s)}}\ \,{{+}}{say(NACL2, 2187, 0)}", pos="below", gap=4, size="footnotesize")


@figure("i1-02-mgcl-falls-apart", size=(NARROW, 2.45), kind="energy-profile",
        alt="A slope with three flat places. At the top two magnesium and one chlorine molecule, at 0. Halfway a ledge with two "
            "MgCl at minus 258 kJ. At the bottom a valley with magnesium and MgCl2 at minus 641 kJ. From the ledge 384 kJ "
            "lead down to the valley.")
def mgcl_falls_apart(c):
    page(c, NARROW, 2.45)
    k, y0 = 0.0068, 5.75
    ys = [y0, y0 + k * 2 * MGCL, y0 + k * HEAT["MgCl2(cr)"]]
    say(2 * MGCL, 257.7), say(HEAT["MgCl2(cr)"], 641.3)
    flat = ((0.4, 3.0), (4.6, 7.3), (8.9, 11.9))
    pts = [(flat[0][0], ys[0])]
    for i in (0, 1):
        a, b = flat[i][1], flat[i + 1][0]
        hump = 0.35 if i else 0.15
        for j in range(41):
            t = j / 40
            pts.append((a + t * (b - a), ys[i] + (ys[i + 1] - ys[i]) * (1 - math.cos(math.pi * t)) / 2 + hump * math.sin(math.pi * min(1, 2.2 * t)) ** 2))
    pts.append((flat[2][1], ys[2]))
    c.polygon([*pts, (flat[2][1], 0.2), (flat[0][0], 0.2)], fill=tint("muted", 0.82), color="none", width=0)
    c.path(pts, width=1.6)
    for (a, b), y, name, e in zip(flat, ys, (r"\mathrm{2\,Mg(s) + Cl_2(g)}", r"\mathrm{2\,MgCl(s)}", r"\mathrm{Mg(s) + MgCl_2(s)}"),
                                  ("0", "-257.7", "-641.3"), strict=True):
        c.label(((a + b) / 2, y - 0.38), name, pos="center", size="footnotesize")
        c.label(((a + b) / 2, y - 0.82), e, pos="center", size="footnotesize")
    c.text((5.95, ys[1] + 0.3), "on loan from NaCl", size="footnotesize", color="mutedtext")
    c.segment((7.4, ys[1]), (9.3, ys[1]), color="muted", width=0.6, dash="dashed")
    c.text((1.7, ys[0] - 1.35), "kJ for the whole", size="footnotesize", color="mutedtext")
    c.arrow((9.3, ys[1]), (9.3, ys[2] + 0.12), color=DOWN, width=2.4)
    c.label((9.3, (ys[1] + ys[2]) / 2 + 0.25), "-" + say(HEAT["MgCl2(cr)"] - 2 * MGCL, 384, 0), pos="right", gap=5, color=DOWN)


@figure("i1-02-which-formula-wins", size=(FULL, 2.75), panels=2, share=False, kind="graph",
        alt="Two graphs of the heat of formation against the number of chlorides, the right one a cut of the left one. Sodium: "
            "minus 411 for one, plus 2187 for two. Magnesium: minus 129, minus 641, plus 3900. Aluminium: minus 111, minus "
            "258, minus 704. The lowest points of the three curves lie at one, two and three, and all three are full points.")
def which_formula_wins(a, b):
    loan1 = lattice("NaCl")
    curves = (("Na", "s", (HEAT["NaCl(cr)"], NACL2), (-411, 2187), (1,)),
              ("Mg", "o", (MGCL, HEAT["MgCl2(cr)"], ION["Mg3+"] + 3 * ION["Cl-"] - lattice("AlCl3")), (-129, -641, 3900), (2,)),
              ("Al", "d", (ION["Al+"] + ION["Cl-"] - loan1, ION["Al2+"] + 2 * ION["Cl-"] - LEND, HEAT["AlCl3(cr)"]), (-111, -258, -704), (3,)))
    for c, lo, hi, ticks, cap in ((a, -1000, 4000, (-1000, 0, 1000, 2000, 3000, 4000), "the whole"),
                                  (b, -800, 200, (-800, -600, -400, -200, 0, 200), "the lower part, five times as tall")):
        c.aspect = "auto"
        f = ph.Frame(c, (0, 3.35), (lo, hi), box=(0, 0, 5.0, 5.2))
        f.axes("", "", "", "", xticks=(0, 1, 2, 3), yticks=ticks, xat=lo,
               xticklabels=[r"\mathrm{M}", r"\mathrm{MCl}", r"\mathrm{MCl_2}", r"\mathrm{MCl_3}"])
        c.text(f(0, hi) + (0.1, 0.35), "kJ/mol", pos="right", gap=0, size="footnotesize")
        c.segment(f(0, 0), f(3.35, 0), width=0.9)
        for (metal, _, es, ps, real), colour, dash in zip(curves, SERIES, ("solid", "dashed", "dotted"), strict=True):
            for e, p in zip(es, ps, strict=True):
                say(e, p, 0, 3.0)
            pts = [(0, 0)] + [(n + 1, e) for n, e in enumerate(es)]
            for (x0, e0), (x1, e1) in zip(pts, pts[1:], strict=False):
                if e0 <= hi:
                    t = min(1.0, (hi - e0) / (e1 - e0)) if e1 > hi else 1.0
                    c.path([f(x0, e0), f(x0 + t * (x1 - x0), e0 + t * (e1 - e0))], color=colour, width=1.3, dash=dash)
            for x, e in pts[1:]:
                if e <= hi:
                    c.point(f(x, e), r=2.4, color=colour, hollow=x not in real)
        c.caption = cap
    f = ph.Frame(a, (0, 3.35), (-1000, 4000), box=(0, 0, 5.0, 5.2))
    a.text(f(2, 2187), "Na", pos="left", gap=5, color=SERIES[0])
    a.text(f(3, 3900), "Mg", pos="left", gap=8, color=SERIES[1])
    a.text(f(3, -704), "Al", pos="above", gap=6, color=SERIES[2])
    f = ph.Frame(b, (0, 3.35), (-800, 200), box=(0, 0, 5.0, 5.2))
    for x, e, words, pos, k in ((1, -411, r"\mathrm{NaCl}", "below left", 0), (2, -641, r"\mathrm{MgCl_2}", "below left", 1),
                                (3, -704, r"\mathrm{AlCl_3}", "below left", 2),
                                (2, -258, r"\mathrm{AlCl_2}", "above right", 2)):
        b.label(f(x, e), words, pos=pos, gap=4, color=SERIES[k], size="footnotesize")
    b.segment(f(0.72, 70), f(0.97, -95), width=0.5)
    b.label(f(0.6, 75), r"\mathrm{MgCl,\ AlCl}", pos="above", gap=1, size="footnotesize")


@figure("i1-02-full-shell-costs", size=(NARROW, 2.75), panels=2, kind="energy-profile",
        alt="Left, crossed out: a magnesium atom rolls down by itself to an ion with a full shell. Right, to scale: the ion "
            "with its two electrons gone lies 2201 kJ/mol above the atom. Only with two chloride ions does it go down again, "
            "by 2524 kJ/mol, into the crystal.")
def full_shell_costs(a, b):
    for c in (a, b):
        c.view(0, 5.8, 0, 6.2)
    a.segment((0.3, 4.6), (2.3, 4.6), width=1.8)
    a.label((1.3, 4.6), r"\mathrm{Mg}", pos="above", gap=4)
    a.segment((3.2, 1.6), (5.4, 1.6), width=1.8)
    a.label((4.3, 1.6), r"\mathrm{Mg^{2+}}", pos="below", gap=4)
    a.text((4.3, 0.75), "full shell", size="footnotesize")
    a.arrow((2.4, 4.5), (3.6, 1.75), color="muted", width=2.2)
    for s in (-1, 1):
        a.segment((3.0 - 0.45, 3.12 - 0.45 * s), (3.0 + 0.45, 3.12 + 0.45 * s), color=WRONG, width=2.2)
    e = ION["Mg2+"] - HEAT["Mg(g)"]
    k, y0 = 0.00172, 1.35
    level(b, 0.2, y0, 1.5, r"\mathrm{Mg(g)}", pos="below")
    b.segment((1.4, y0 + k * e), (4.0, y0 + k * e), width=1.8)
    b.label((2.7, y0 + k * e), r"\mathrm{Mg^{2+}(g)}", pos="above", gap=4, size="footnotesize")
    step(b, 1.55, y0, y0 + k * e, "+" + say(e, 2201, 0), pos="right", width=2.6)
    step(b, 3.8, y0 + k * e, y0 + k * (e - LEND), "-" + say(LEND, 2524, 0), pos="right", width=2.6)
    b.segment((3.2, y0 + k * (e - LEND)), (5.6, y0 + k * (e - LEND)), width=1.8)
    b.label((4.4, y0 + k * (e - LEND)), r"\mathrm{MgCl_2(s)}", pos="below", gap=4, size="footnotesize")
    b.label((4.0, y0 + k * e - 0.45), r"\text{with }\mathrm{2\,Cl^-}", pos="right", gap=0, size="footnotesize")
    a.caption, b.caption = "wrong", "measured"


@figure("i1-02-check-exists-or-not", size=(NARROW, 1.75), kind="drawing",
        alt="Four cards. KCl2: ions at 3106, loan of CaCl2 2255. LiF2: ions at 7479, loan of MgF2 2961. CaCl: ions at 541, loan "
            "of KCl 718. ArCl: ions at 1294, loan of KCl 718.")
def check_exists_or_not(c):
    page(c, NARROW, 1.75)
    cards = ((r"\mathrm{KCl_2}", ION["K2+"] + 2 * ION["Cl-"], 3106, "CaCl2", 2255, r"\mathrm{K^{2+} + 2\,Cl^-}"),
             (r"\mathrm{LiF_2}", ION["Li2+"] + 2 * ION["F-"], 7479, "MgF2", 2961, r"\mathrm{Li^{2+} + 2\,F^-}"),
             (r"\mathrm{CaCl}", ION["Ca+"] + ION["Cl-"], 541, "KCl", 718, r"\mathrm{Ca^+ + Cl^-}"),
             (r"\mathrm{ArCl}", ION["Ar+"] + ION["Cl-"], 1294, "KCl", 718, r"\mathrm{Ar^+ + Cl^-}"))
    w = 2.85
    for i, (name, e, p, lender, q, ions) in enumerate(cards):
        x = 0.1 + i * (w + 0.18)
        m = x + w / 2
        c.rounded_rect(x, 0.1, x + w, 4.3, 0.12, fill="white", color="muted", width=0.8)
        c.label((m, 3.8), name + "?", pos="center")
        c.segment((x + 0.25, 3.4), (x + w - 0.25, 3.4), color="light", width=0.8)
        c.label((m, 2.95), ions, pos="center", size="footnotesize")
        c.label((m, 2.42), "+" + say(e, p, 0), pos="center", color=UP)
        c.label((m, 1.45), rf"\text{{lattice of }}\mathrm{{{lender.replace('2', '_2')}}}", pos="center", size="footnotesize")
        c.label((m, 0.8), say(lattice(lender), q, 0), pos="center", color=DOWN)
