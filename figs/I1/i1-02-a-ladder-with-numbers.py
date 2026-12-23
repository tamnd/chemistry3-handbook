"""I1, Chapter 2, Section 1: the ladder of a salt, and what the numbers of its steps rest on."""

import math

from _i1_02 import DOWN, HEAT, ION, MARK, STRUT, UP, WRONG, ion, lattice, level, page, say, step, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

NARROW = 0.9 * FULL
NA, HALF_CL2 = HEAT["Na(g)"], HEAT["Cl(g)"]
E_NA, E_CL = ION["Na+"] - NA, ION["Cl-"] - HALF_CL2
SALT = HEAT["NaCl(cr)"]
RUNGS = (r"\mathrm{Na(s) + \tfrac12\,Cl_2(g)}", r"\mathrm{Na(g) + \tfrac12\,Cl_2(g)}", r"\mathrm{Na(g) + Cl(g)}",
         r"\mathrm{Na^+(g) + Cl(g) + e^-}", r"\mathrm{Na^+(g) + Cl^-(g)}", r"\mathrm{NaCl(s)}")


def small_ladder(c, x, y0, k, w, dx):
    """The four steps up and the long step down, from the elements at the height y0. Gives the heights."""
    at, ys = 0.0, [y0]
    c.segment((x, y0), (x + w, y0), width=1.4)
    for i, e in enumerate((NA, HALF_CL2, E_NA, E_CL)):
        step(c, x + (i + 1) * dx, y0 + k * at, y0 + k * (at + e), width=1.5)
        at += e
        ys.append(y0 + k * at)
        c.segment((x + (i + 1) * dx, ys[-1]), (x + (i + 1) * dx + w, ys[-1]), width=1.4)
    return ys


@figure("i1-02-three-views-salt-ladder", size=(FULL, 2.35), panels=3, kind="three-views",
        alt="Three views of common salt. What you see: a heap of white grains, most of them small cubes. What the "
            "particles do: sodium ions and chloride ions in rows, each between ions of the other kind. What the symbols "
            "say: a ladder to scale, from the elements up over four steps to the free ions, and one long step down to the "
            "crystal, which lies below the elements.")
def three_views_salt_ladder(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    for x, y, w in ((1.0, 0.9, 1.3), (2.8, 0.7, 1.5), (4.8, 0.8, 1.4), (6.7, 0.7, 1.5), (1.9, 2.4, 1.4), (3.8, 2.5, 1.5),
                    (5.8, 2.4, 1.3), (2.9, 4.2, 1.3), (4.8, 4.2, 1.4), (3.9, 5.8, 1.3)):
        d, e = 0.35 * w, 0.25 * w
        see.polygon([(x, y + w), (x + w, y + w), (x + w + d, y + w + e), (x + d, y + w + e)], fill="#FFFFFF", width=0.7)
        see.polygon([(x + w, y), (x + w + d, y + e), (x + w + d, y + w + e), (x + w, y + w)], fill="#C9D2DB", width=0.7)
        see.polygon([(x, y), (x + w, y), (x + w, y + w), (x, y + w)], fill="#E9EEF2", width=0.7)
    for i in range(5):
        for j in range(5):
            odd = (i + j) % 2
            ion(do, 1.24 + 1.88 * i, 1.0 + 1.85 * j, "Na" if odd else "Cl", 0.7 if odd else 0.98, size="scriptsize")
    k, y0 = 0.0062, 3.3
    ys = small_ladder(symbols, 0.4, y0, k, 1.35, 1.35)
    x = 8.3
    symbols.segment((x - 1.2, ys[-1]), (x + 0.9, ys[-1]), width=1.4)
    step(symbols, x, ys[-1], y0 + k * SALT, width=2.4)
    symbols.segment((x - 0.9, y0 + k * SALT), (x + 0.9, y0 + k * SALT), width=1.4)
    symbols.text((0.4, y0), "elements", pos="below right", gap=3)
    symbols.text((9.2, ys[-1]), "ions", pos="above left", gap=2)
    symbols.text((7.3, y0 + k * SALT), "crystal", pos="left", gap=3)


@figure("i1-02-ladder-of-salt", size=(FULL, 3.4), kind="energy-profile",
        alt="A ladder to scale for one mole of NaCl. From the elements up: 107.3 to free the sodium atoms, 121.7 for the "
            "chlorine atoms, 502.0 to take the electron, then 354.8 down when chlorine takes it. The heat of formation leads "
            "411.2 down from the elements to the crystal. A long arrow of 787.4 kJ/mol joins the crystal and the free ions.")
def ladder_of_salt(c):
    page(c, FULL, 3.4)
    k, y0, w, x0, first = 0.0061, 3.05, 1.8, 0.3, 2.85
    names = (r"\text{to vapour}", r"\text{to atoms}", r"\text{electron out}", r"\text{electron in}")
    prints = (107.32, 121.68, 502.04, 354.81)
    at, x = 0.0, x0 + first
    c.segment((x0, y0), (x, y0), width=1.5)
    c.label((x0 + 0.35, y0), RUNGS[0], pos="below right", gap=4, size="footnotesize")
    for i, (e, p) in enumerate(zip((NA, HALF_CL2, E_NA, E_CL), prints, strict=True)):
        up = e > 0
        step(c, x, y0 + k * at, y0 + k * (at + e), names[i] + (r"\ {+}" if up else r"\ {-}") + say(e, p, 1), pos="left" if up else "right")
        at += e
        c.segment((x, y0 + k * at), (x + w, y0 + k * at), width=1.5)
        c.label((x + 0.02, y0 + k * at), RUNGS[i + 1], pos="below right" if i < 2 else "above right", gap=3, size="footnotesize")
        x += w
    top, low = y0 + k * at, y0 + k * SALT
    c.segment((x0, low), (x + 0.8, low), width=1.8)
    c.label((x - 1.6, low), RUNGS[5], pos="above", gap=4, size="footnotesize")
    c.segment((x0 + first + 2.2, y0), (x + 0.2, y0), color="muted", width=0.6, dash="dashed")
    assert round(-SALT, 0) == 411
    step(c, x0 + 0.2, y0, low, r"\text{heat of formation}\ {-}411.2", pos="right", at=0.68)
    c.segment((x, top), (x + 0.8, top), width=1.5)
    xx = x + 0.45
    c.arrow((xx, low), (xx, top), color=MARK, width=3.0)
    for dy, words in ((0.55, "lattice"), (0.12, "enthalpy"), (-0.33, None), (-0.78, "kJ/mol")):
        if words:
            c.text((xx, (low + top) / 2 + dy), words, pos="right", gap=6, color=MARK, size="footnotesize")
        else:
            c.label((xx, (low + top) / 2 + dy), "+" + say(lattice("NaCl"), 787.38, 1), pos="right", gap=6, color=MARK)


@figure("i1-02-two-ways-same-height", size=(NARROW, 2.75), kind="energy-profile",
        alt="Two staircases between the same two floors. The lower floor is the crystal, the upper one the free ions. Left, "
            "one arrow goes up at once, 787 kJ/mol. Right, five steps: from the crystal up to the elements, up to sodium "
            "vapour, up to chlorine atoms, up when the electron leaves, and down when chlorine takes it.")
def two_ways_same_height(c):
    page(c, NARROW, 2.75)
    k, low = 0.00505, 0.6
    top = low + k * lattice("NaCl")
    for y, words in ((low, "crystal"), (top, "free ions")):
        c.segment((1.3, y), (11.9, y), color="ink", width=1.8)
        c.text((1.25, y), words, pos="left", gap=0, size="footnotesize")
    c.arrow((2.3, low), (2.3, top), color=MARK, width=3.0)
    c.label((2.3, (low + top) / 2), r"+787.4", pos="right", gap=6, color=MARK)
    at, x, w = 0.0, 5.2, 1.3
    words = ("into the elements", "sodium vapour", "chlorine atoms", "electron out", "electron in")
    vals = (("+411.2", -SALT), ("+107.3", NA), ("+121.7", HALF_CL2), ("+502.0", E_NA), ("-354.8", E_CL))
    for i, ((p, e), name) in enumerate(zip(vals, words, strict=True)):
        say(e, float(p))
        step(c, x, low + k * at, low + k * (at + e), width=2.0)
        mid = low + k * (at + e * (0.5 if i != 4 else 0.45))
        side = "left" if i in (0, 1, 2, 3) else "right"
        color = UP if e > 0 else DOWN
        if i in (1, 2):
            c.label((x, mid), rf"\text{{{name}}}\ {{+}}{p[1:]}", pos=side, gap=5, color=color, size="footnotesize")
        else:
            c.text((x, mid + 0.17), name, pos=side, gap=5, color=color, size="footnotesize")
            c.label((x, mid - 0.2), p, pos=side, gap=5, color=color, size="footnotesize")
        at += e
        if i < 4:
            c.segment((x, low + k * at), (x + w, low + k * at), width=1.2)
        x += w


@figure("i1-02-who-measured-which-step", size=(FULL, 2.5), kind="drawing",
        alt="Five cards in a row, each with a step of the ladder, its number and a small picture of how it was measured: a "
            "thermometer for the heat of formation, a gauge for the pressure of sodium vapour, a coloured ray that splits a "
            "chlorine molecule, a spectrum of lines for the electron of sodium, and a ray that takes the electron from a "
            "chloride ion.")
def who_measured(c):
    page(c, FULL, 2.5)
    cards = (("heat of formation", "-411.2", "heat"), ("sodium to vapour", "+107.3", "vapour pressure"),
             (r"$\tfrac12\,\mathrm{Cl_2}$ to atoms", "+121.7", "light that splits"), ("electron out", "+502.0", "lines of light"),
             ("electron in", "-354.8", "light that tears"))
    w = 2.52
    for i, (name, number, how) in enumerate(cards):
        x = 0.12 + i * (w + 0.155)
        m = x + w / 2
        c.rounded_rect(x, 0.15, x + w, 6.2, 0.14, fill="white", color="muted", width=0.8)
        c.text((m, 5.75), STRUT + name, size="footnotesize")
        c.label((m, 5.15), number, pos="center", color=UP if number[0] == "+" else DOWN)
        c.segment((x + 0.25, 4.75), (x + w - 0.25, 4.75), color="light", width=0.8)
        c.text((m, 0.6), STRUT + how, size="footnotesize")
        y = 2.7
        if i == 0:                                       # a vessel in water with a thermometer
            c.polygon([(m - 0.85, y - 1.2), (m + 0.85, y - 1.2), (m + 0.85, y + 0.55), (m - 0.85, y + 0.55)], fill="#CFE4F1", width=0)
            c.path([(m - 0.85, y + 1.0), (m - 0.85, y - 1.2), (m + 0.85, y - 1.2), (m + 0.85, y + 1.0)], width=1.2)
            c.rounded_rect(m - 0.6, y - 0.95, m + 0.1, y - 0.1, 0.1, fill="#D9DEE3", width=0.9)
            c.rounded_rect(m + 0.36, y - 0.75, m + 0.52, y + 1.6, 0.07, fill="white", width=0.8)
            c.segment((m + 0.44, y - 0.65), (m + 0.44, y + 0.85), color=WRONG, width=1.8)
        elif i == 1:                                     # metal below its vapour, and a gauge
            c.path([(m - 0.8, y + 0.2), (m - 0.8, y - 1.2), (m + 0.8, y - 1.2), (m + 0.8, y + 0.2), (m + 0.15, y + 0.45),
                    (m + 0.15, y + 0.8), (m - 0.15, y + 0.8), (m - 0.15, y + 0.45)], closed=True, width=1.1)
            c.polygon([(m - 0.78, y - 1.18), (m + 0.78, y - 1.18), (m + 0.78, y - 0.8), (m - 0.78, y - 0.8)], fill="#B8BEC5", width=0.6)
            for dx, dy in ((-0.5, -0.5), (0.1, -0.35), (0.5, -0.05), (-0.2, 0.05), (-0.55, 0.05), (0.0, 0.55)):
                c.circle((m + dx, y + dy), 0.08, fill="#B190FE", width=0.5)
            c.circle((m, y + 1.25), 0.45, fill="white", width=1.0)
            c.arrow((m - 0.05, y + 1.1), (m + 0.24, y + 1.5), color=WRONG, width=1.0)
        elif i in (2, 4):                                # a ray of light that hits
            if i == 2:
                for dx in (-0.62, 0.62):
                    ion(c, m + dx, y - 0.6, "Cl", 0.42, charge=0)
                c.segment((m - 0.12, y - 0.9), (m + 0.12, y - 0.3), width=0.9, color="muted", dash="dashed")
            else:
                ion(c, m - 0.45, y - 0.6, "Cl", 0.5)
                c.circle((m + 0.75, y - 0.75), 0.15, fill="white", width=0.8)
                c.label((m + 0.75, y - 0.75), "e^-", pos="below", gap=5, size="footnotesize")
                c.arrow((m + 0.1, y - 0.65), (m + 0.57, y - 0.73), width=0.9)
            x1, y1 = (m, y - 0.35) if i == 2 else (m - 0.3, y + 0.02)
            pts = [(x1 + 0.09 * math.sin(14 * t), y1 + 0.2 + 1.65 * t) for t in [j / 60 for j in range(61)]]
            c.path(pts, color="#6D28D9" if i == 4 else "#2563EB", width=1.6)
            c.arrow((x1, y1 + 0.28), (x1, y1 + 0.05), color="#6D28D9" if i == 4 else "#2563EB", width=1.6)
        else:                                            # the lines of sodium vapour crowd toward their end
            c.polygon([(m - 1.0, y - 0.7), (m + 1.0, y - 0.7), (m + 1.0, y + 0.7), (m - 1.0, y + 0.7)], fill="#20262D", width=0.8)
            for n in range(3, 14):                       # the series 3s to np, with the quantum defect 0.85 of the p levels
                e = (1 / (3 - 1.35) ** 2 - 1 / (n - 0.85) ** 2) * (3 - 1.35) ** 2
                c.segment((m - 1.0 + 1.75 * e, y - 0.55), (m - 1.0 + 1.75 * e, y + 0.55), color="#F5C518", width=0.9)
            c.arrow((m + 0.75, y - 1.15), (m + 0.75, y - 0.78), width=0.9)
            c.text((m + 0.6, y - 1.15), "the end", pos="left", gap=0, size="footnotesize")


@figure("i1-02-three-ladders", size=(FULL, 2.75), kind="energy-profile",
        alt="Three ladders on one scale, for NaCl, KCl and CsCl. The free ions lie at 376, 281 and 225 kJ/mol above the "
            "elements. The arrows down to the crystals are 787, 718 and 668 long. The crystals lie at minus 411, minus 437 "
            "and minus 443, nearly at one depth.")
def three_ladders(c):
    page(c, FULL, 2.75)
    k, y0 = 0.0064, 3.55
    c.segment((1.7, y0), (13.3, y0), color="muted", width=0.8, dash="dashed")
    c.text((1.6, y0), "elements", pos="left", gap=0, size="footnotesize")
    for i, (m, salt, up, down, bottom) in enumerate((("Na", "NaCl", 376.2, 787.4, 411.2), ("K", "KCl", 281.1, 717.9, 436.7),
                                                     ("Cs", "CsCl", 224.8, 667.9, 443.0))):
        x = 2.0 + 3.8 * i
        e = ION[m + "+"] + ION["Cl-"]
        top, low = y0 + k * e, y0 + k * HEAT[salt + "(cr)"]
        level(c, x, top, 2.9, rf"\mathrm{{{m}^+(g) + Cl^-(g)}}", gap=4)
        level(c, x, low, 2.9, rf"\mathrm{{{salt}(s)}}\;\,{{-}}{say(HEAT[salt + '(cr)'], bottom)}", pos="below", gap=4)
        step(c, x + 0.45, y0, top, "+" + say(e, up), pos="right")
        step(c, x + 2.0, top, low, "-" + say(lattice(salt), down), pos="right", at=0.72, width=2.6)


@figure("i1-02-breaking-costs", size=(NARROW, 2.1), panels=2, kind="energy-profile",
        alt="Two accounts of the breaking of a salt crystal. Left, crossed out: the free ions lie below the crystal, and an "
            "arrow leads down to them. Right: the free ions lie 787 kJ/mol above the crystal, and an arrow leads up to them.")
def breaking_costs(a, b):
    for c, wrong in ((a, True), (b, False)):
        c.view(0, 5.6, 0, 4.7)
        lo, hi = 0.75, 3.85
        for y, words in ((hi, "crystal" if wrong else "free ions"), (lo, "free ions" if wrong else "crystal")):
            c.segment((0.5, y), (5.1, y), width=1.8)
            c.text((0.55, y), words, pos="above right", gap=4) if y == hi else c.text((0.55, y), words, pos="below right", gap=4)
        for y, what in ((hi, wrong), (lo, not wrong)):
            for i in range(4):
                x = (3.0 if what else 2.6) + (0.42 if what else 0.75) * i
                s = "Cl" if i % 2 else "Na"
                ion(c, x, y + 0.3, s, 0.24 if i % 2 else 0.18, show="mark")
        if wrong:
            step(c, 1.6, hi, lo, r"\text{gives 787?}", pos="right", width=2.6, gap=16)
            for s in (-1, 1):
                c.segment((1.6 - 0.45, 2.3 - 0.45 * s), (1.6 + 0.45, 2.3 + 0.45 * s), color=WRONG, width=2.2)
        else:
            step(c, 1.6, lo, hi, r"\text{costs }787\;\mathrm{kJ/mol}", pos="right", width=2.6)
    a.caption, b.caption = "wrong", "measured"


@figure("i1-02-check-missing-step", size=(0.75 * FULL, 2.75), kind="energy-profile",
        alt="The ladder of potassium bromide to scale. Potassium vapour plus 89.2, bromine atoms plus 111.9, then a step up "
            "with a question mark, then electron in minus 331.0. The heat of formation is minus 393.8 and the lattice "
            "enthalpy 689.0 kJ/mol.")
def check_missing_step(c):
    page(c, 0.75 * FULL, 2.75)
    k, y0, x0, w = 0.0062, 3.0, 0.1, 1.42
    steps = ((HEAT["K(g)"], "+" + say(HEAT["K(g)"], 89.2)), (HEAT["Br(g)"], "+" + say(HEAT["Br(g)"], 111.9)),
             (ION["K+"] - HEAT["K(g)"], "?"), (ION["Br-"] - HEAT["Br(g)"], "-" + say(ION["Br-"] - HEAT["Br(g)"], 331.0)))
    names = (r"\mathrm{K(g)}", r"\mathrm{Br(g)}", r"\mathrm{K^+(g)}", r"\mathrm{Br^-(g)}")
    at, x = 0.0, x0 + 2.55
    c.segment((x0, y0), (x, y0), width=1.5)
    c.label((x0 + 0.3, y0), r"\mathrm{K(s)+\tfrac12\,Br_2(l)}", pos="below right", gap=4, size="footnotesize")
    for i, (e, p) in enumerate(steps):
        if p == "?":
            c.arrow((x, y0 + k * at), (x, y0 + k * (at + e)), color="muted", width=1.6, dash="dashed")
            c.circle((x, y0 + k * (at + e / 2)), 0.32, fill="white", color="ink", width=1.2)
            c.label((x, y0 + k * (at + e / 2)), "?", pos="center")
        else:
            step(c, x, y0 + k * at, y0 + k * (at + e), p, pos="left" if e > 0 else "right")
        at += e
        level(c, x, y0 + k * at, w, names[i], pos="below" if i < 2 else "above", at=0.55)
        x += w
    assert abs(ION["K+"] - HEAT["K(g)"] - 425.0) < 0.6
    top, low = y0 + k * at, y0 + k * HEAT["KBr(cr)"]
    c.segment((x0, low), (x + 0.5, low), width=1.8)
    c.label((x - 1.5, low), r"\mathrm{KBr(s)}", pos="above", gap=3, size="footnotesize")
    step(c, x0 + 0.2, y0, low, "-" + say(HEAT["KBr(cr)"], 393.8), pos="right", at=0.6)
    c.segment((x, top), (x + 0.5, top), width=1.5)
    c.arrow((x + 0.25, low), (x + 0.25, top), color=MARK, width=2.6)
    c.label((x + 0.25, (low + top) / 2), "+" + say(lattice("KBr"), 689.0), pos="right", gap=5, color=MARK, size="footnotesize")
