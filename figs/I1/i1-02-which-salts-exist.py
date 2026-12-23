"""I1, Chapter 2, Section 8, the exercises and the summary: the verdicts, the ladders of the problems and the ladder as a tool."""

import math

import numpy as np
from _i1_02 import CELL, DOWN, HEAT, ION, MARK, PULL, PUSH, UP, WRONG, lattice, page, say, step, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

NARROW = 0.9 * FULL

SHELF = (("CsCl", -443), ("LiF", -616), ("NaCl", -411), ("KCl", -437), ("MgCl2", -641), ("CaCl2", -796))
LOANS = (("AlCl2", "Al2+", 2, "Cl", "MgCl2", -258), ("CaCl", "Ca+", 1, "Cl", "KCl", -177), ("MgCl", "Mg+", 1, "Cl", "NaCl", -129),
         ("XeF", "Xe+", 1, "F", "CsF", 165), ("XeCl", "Xe+", 1, "Cl", "CsCl", 275), ("H^+Cl^-", "H+", 1, "Cl", "LiCl", 442),
         ("ArCl", "Ar+", 1, "Cl", "KCl", 576), ("KCl2", "K2+", 2, "Cl", "CaCl2", 851), ("NeF", "Ne+", 1, "F", "NaF", 904),
         ("NaCl2", "Na2+", 2, "Cl", "MgCl2", 2187), ("MgCl3", "Mg3+", 3, "Cl", "AlCl3", 3900), ("LiF2", "Li2+", 2, "F", "MgF2", 4518))


def math_name(s):
    return rf"\mathrm{{{s}}}" if "^" in s else r"\mathrm{" + "".join("_" + ch if ch.isdigit() else ch for ch in s) + "}"


@figure("i1-02-milestone-verdict", size=(FULL, 3.55), kind="graph",
        alt="Eighteen rows on one scale from minus 1000 to plus 5000 kJ/mol. The six known salts have full points between minus 796 "
            "and minus 411. Three candidates with open points lie below zero: AlCl2 at minus 258, CaCl at minus 177, MgCl at "
            "minus 129. Nine lie above zero, from XeF at plus 165 to LiF2 at plus 4518. Bars show 10 percent of each loan.")
def milestone_verdict(c):
    page(c, FULL, 3.55)
    x0, x1, top, row = 1.7, 12.6, 8.8, 0.435
    k = (x1 - x0) / 6000

    def at(e):
        return x0 + k * (e + 1000)
    low = top - 17.5 * row
    for e in range(-1000, 5001, 1000):
        c.segment((at(e), low - 0.1), (at(e), top + 0.15), color="ink" if e == 0 else "light", width=1.3 if e == 0 else 0.7)
        c.label((at(e), low - 0.1), f"{'+' if e > 0 else ''}{e}", pos="below", gap=3, size="footnotesize", tick=True)
    c.text(((x0 + x1) / 2, low - 0.62), "heat of formation in kJ/mol", pos="below", gap=0, size="footnotesize")
    rows = [(s, HEAT[s + "(cr)"], want, None) for s, want in sorted(SHELF, key=lambda t: t[1])]
    for s, cation, n, other, lender, want in LOANS:
        e = lattice(lender)
        rows.append((s, ION[cation] + n * ION[other + "-"] - e, want, 0.1 * e))
    assert len(rows) == 18
    for i, (s, value, want, loan) in enumerate(rows):
        assert abs(value - want) < 1.6, (s, value, want)
        y = top - i * row
        c.label((x0 - 0.15, y), math_name(s), pos="left", gap=0, size="footnotesize")
        if loan:
            c.segment((at(want - loan), y), (at(want + loan), y), color=PUSH if want > 0 else UP, width=1.6)
            for e in (want - loan, want + loan):
                c.segment((at(e), y - 0.09), (at(e), y + 0.09), color=PUSH if want > 0 else UP, width=1.2)
        c.point((at(want), y), r=2.6, color=MARK if loan is None else PUSH if want > 0 else UP, hollow=loan is not None)
        right = at(want + (loan or 0)) + 0.15
        right = max(right, at(0) + 0.15) if want < 0 else right
        c.polygon([(right, y - 0.17), (right + 0.95, y - 0.17), (right + 0.95, y + 0.17), (right, y + 0.17)], fill="white", color="none", width=0)
        c.label((right, y), f"{want:+d}", pos="right", gap=1, size="footnotesize")
    for y, wide in ((top - 2.5 * row, 3.6), (top - 7 * row, 5.1)):
        c.polygon([(x1 - wide, y - 0.2), (x1 + 0.05, y - 0.2), (x1 + 0.05, y + 0.2), (x1 - wide, y + 0.2)], fill="white", color="none", width=0)
    y = top - 5.5 * row
    c.segment((x0 - 1.5, y), (x1, y), color="muted", width=0.6, dash="dashed")
    c.text((x1, top - 2.5 * row), "on the shelf, measured", pos="left", gap=0, size="footnotesize", color=MARK)
    c.text((x1, top - 7 * row), "candidates, with a lattice on loan", pos="left", gap=0, size="footnotesize", color=PUSH)


def rungs(c, x, w, y0, k, steps, labels=None, width=1.9):
    """A staircase from the elements: one arrow for each step. Gives the last x and the height of the ions."""
    at = 0.0
    c.segment((x - w, y0), (x, y0), width=1.5)
    for i, e in enumerate(steps):
        step(c, x, y0 + k * at, y0 + k * (at + e), width=width)
        if labels:
            words, pos, dy = labels[i]
            c.label((x, y0 + k * (at + 0.5 * e) + dy), words, pos=pos, gap=4, size="footnotesize", color=UP if e > 0 else DOWN)
        at += e
        c.segment((x, y0 + k * at), (x + w, y0 + k * at), width=1.5)
        x += w
    return x, y0 + k * at


@figure("i1-02-problem-loose-numbers", size=(NARROW, 2.75), kind="energy-profile",
        alt="A ladder without numbers: two small steps up, a long one up, a shorter one down, and from the elements a long step down "
            "to the crystal. A long arrow joins the crystal and the ions. Beside it lie five loose numbers: 76.1, 79.0, 381.9, "
            "minus 334.4 and minus 553.5.")
def problem_loose_numbers(c):
    page(c, NARROW, 2.75)
    steps = (HEAT["Cs(g)"], HEAT["F(g)"], ION["Cs+"] - HEAT["Cs(g)"], ION["F-"] - HEAT["F(g)"])
    for e, p in zip((*steps, HEAT["CsF(cr)"]), (76.1, 79.0, 381.9, 334.4, 553.5), strict=True):
        say(e, p)
    k, y0 = 0.0058, 3.55
    x, top = rungs(c, 1.6, 1.25, y0, k, steps)
    low = y0 + k * HEAT["CsF(cr)"]
    c.segment((0.35, low), (x + 0.75, low), width=1.8)
    step(c, 0.6, y0, low)
    c.segment((x, top), (x + 0.75, top), width=1.5)
    c.arrow((x + 0.35, low), (x + 0.35, top), color=MARK, width=3.0)
    c.label((x + 0.35, (low + top) / 2), "?", pos="right", gap=6, color=MARK)
    c.label((0.95, y0), r"\mathrm{Cs(s) + \tfrac12\,F_2(g)}", pos="below right", gap=4, size="footnotesize")
    c.label((2.4, low), r"\mathrm{CsF(s)}", pos="above", gap=4, size="footnotesize")
    c.label((x + 0.75, top), r"\mathrm{Cs^+ + F^-}", pos="above", gap=4, size="footnotesize")
    for (u, v), words in zip(((9.6, 5.9), (11.2, 5.0), (9.7, 3.7), (11.3, 2.7), (9.9, 1.4)), ("+79.0", "-553.5", "+381.9", "-334.4", "+76.1"), strict=True):
        c.rounded_rect(u - 0.62, v - 0.3, u + 0.62, v + 0.3, 0.08, fill="#F7F1E3", color="muted", width=0.8)
        c.label((u, v), words, pos="center")


@figure("i1-02-problem-two-ladders", size=(FULL, 3.0), kind="energy-profile",
        alt="Two ladders on one scale. CaCl: 178 up, 122 up, 596 up, 355 down to the ions at 541, then 718 down to the crystal at "
            "minus 177. CaCl2: 178, 243, 596 and 1152 up, 710 down to the ions at 1460, then 2255 down to the crystal at minus 796.")
def problem_two_ladders(c):
    page(c, FULL, 3.0)
    k, y0 = 0.00218, 2.2
    ca, cl, e1, e2, a = HEAT["Ca(g)"], HEAT["Cl(g)"], ION["Ca+"] - HEAT["Ca(g)"], ION["Ca2+"] - ION["Ca+"], ION["Cl-"] - HEAT["Cl(g)"]
    for value, want in ((ca, 178), (cl, 122), (2 * cl, 243), (e1, 596), (e2, 1152), (a, 355), (2 * a, 710)):
        say(value, want, 0, 1.0)
    c.segment((0.2, y0), (13.2, y0), color="light", width=0.8)
    for x, steps, words, name, lat, form, shown in (
            (0.95, (ca, cl, e1, a), (("+178", "left", 0), ("+122", "left", 0.05), ("+596", "left", 0), ("-355", "right", 0)), "CaCl", 718, -177, r"\mathrm{Ca^+ + Cl^-}"),
            (6.6, (ca, 2 * cl, e1, e2, 2 * a), (("+178", "left", 0), ("+243", "left", 0), ("+596", "left", 0), ("+1152", "left", 0), ("-710", "right", 0)),
             "CaCl2", 2255, -796, r"\mathrm{Ca^{2+} + 2\,Cl^-}")):
        end, top = rungs(c, x, 1.05 if name == "CaCl" else 1.0, y0, k, steps, words)
        low = y0 + k * form
        c.segment((end - 1.0, low), (end + 0.35, low), width=1.8)
        c.segment((end, top), (end + 0.35, top), width=1.5)
        c.arrow((end + 0.1, top), (end + 0.1, low), color=MARK, width=2.8)
        assert abs((top - low) / k - lat) < 1.5, ((top - low) / k, lat)
        c.label((end + 0.1, (top + low) / 2), f"-{lat}", pos="right" if name != "CaCl" else "left", gap=5, color=MARK, size="footnotesize")
        c.label((end - 1.0, low), rf"{math_name(name)}\quad {{-}}{abs(form)}", pos="left", gap=4, size="footnotesize")
        c.label((end - 0.1, top), shown, pos="right" if name != "CaCl" else "above right", gap=18 if name != "CaCl" else 3, size="footnotesize")
    c.text((0.0, y0), "elements", pos="below right", gap=3, size="footnotesize")


@figure("i1-02-problem-judge-page", size=(NARROW, 2.1), kind="drawing",
        alt="A page with lines, written by a student. NaF. The ion of sodium 609.4, the ion of fluorine minus 255.4, heat of formation "
            "minus 573.6. Lattice enthalpy: 609.4 minus 255.4 minus 573.6 is about minus 220 kJ/mol. Negative, so the crystal falls "
            "apart by itself.")
def problem_judge_page(c):
    page(c, NARROW, 2.1)
    for value, p in ((ION["Na+"], 609.4), (ION["F-"], 255.4), (HEAT["NaF(cr)"], 573.6)):
        say(value, p)
    assert round(609.4 - 255.4 - 573.6) == -220
    c.polygon([(0.6, 0.1), (11.5, 0.1), (11.5, 5.2), (0.6, 5.2)], fill="#FFFDF5", color="muted", width=0.9)
    lines = (r"\text{Lattice enthalpy of }\mathrm{NaF}", r"\mathrm{Na^+(g)}\quad {+}609.4\qquad\qquad \mathrm{F^-(g)}\quad {-}255.4",
             r"\text{heat of formation of }\mathrm{NaF}\quad {-}573.6", r"609.4 - 255.4 - 573.6 \approx -220\ \mathrm{kJ/mol}",
             r"\text{Negative, so the crystal falls apart by itself.}")
    for i, words in enumerate(lines):
        y = 4.55 - 0.92 * i
        c.segment((0.9, y - 0.3), (11.2, y - 0.3), color="#C7D7EA", width=0.7)
        c.label((1.5, y), words, pos="right", gap=0, color="#1E3A8A")
    c.segment((1.2, 0.1), (1.2, 5.2), color="#E2A3A3", width=0.8)


@figure("i1-02-problem-melting", size=(NARROW, 2.3), kind="graph",
        alt="Four points, sodium iodide, bromide, chloride and fluoride, near a straight line that rises from 721 K at 550 kJ/mol to "
            "1451 K at 1050 kJ/mol.")
def problem_melting(c):
    page(c, NARROW, 2.3)
    data = (("NaI", 700.1, 933), ("NaBr", 751.3, 1020), ("NaCl", 787.4, 1073.8), ("NaF", 927.6, 1269))
    x, y = np.array([e for _, e, _ in data]), np.array([t for *_, t in data])
    slope, start = np.polyfit(x, y, 1)
    assert abs(slope - 1.459) < 0.0015 and abs(start + 81) < 1.2, (slope, start)
    f = ph.Frame(c, (550, 1100), (700, 1500), box=(1.6, 0.8, 10.4, 5.3))
    f.axes(r"E", r"T_\mathrm{m}", "kJ/mol", "K", xticks=range(600, 1101, 100), yticks=(800, 1000, 1200, 1400))
    c.segment(f(550, slope * 550 + start), f(1070, slope * 1070 + start), color=PULL, width=1.4)
    for s, e, t in data:
        assert abs(lattice(s) - e) < 2.7
        c.point(f(e, t), r=3.0, color=MARK)
        c.label(f(e, t), rf"\mathrm{{{s}}}", pos="below right", gap=3, size="footnotesize")
    c.label(f(990, slope * 990 + start), r"T_\mathrm{m} = 1.459\,E - 81", pos="above left", gap=4, size="footnotesize", color=PULL)


@figure("i1-02-problem-layer-crystal", size=(0.75 * FULL, 2.35), kind="crystal",
        alt="A flat pattern that goes on in all directions. Dark ions M stand on the corners of squares and pale chloride ions on the "
            "middles of the sides. A frame joins four dark ions, so it cuts them at the corners and four pale ions on its sides.")
def problem_layer_crystal(c):
    w = 0.75 * FULL
    page(c, w, 2.35)
    x0, y0, d = 5.05, 2.98, 1.62
    box = (x0 - 3.7, 0.35, x0 + 3.7, 5.62)

    def ball(x, y, r, colour):
        t = np.linspace(0, 2 * math.pi, 121)
        pts = [(min(max(x + r * math.cos(a), box[0]), box[2]), min(max(y + r * math.sin(a), box[1]), box[3])) for a in t]
        if box[0] - r < x < box[2] + r and box[1] - r < y < box[3] + r:
            c.polygon(pts, fill=colour, color="ink", width=0.8)
    for i in range(-3, 3):
        for j in range(-3, 3):
            x, y = x0 + d * (i + 0.5), y0 + d * (j + 0.5)
            ball(x, y, 0.33, "#4B5563")
            ball(x + d / 2, y, 0.46, "#CDE8D5")
            ball(x, y + d / 2, 0.46, "#CDE8D5")
    c.polygon([(x0 - d / 2, y0 - d / 2), (x0 + d / 2, y0 - d / 2), (x0 + d / 2, y0 + d / 2), (x0 - d / 2, y0 + d / 2)], fill="none", color=PUSH, width=2.6)


@figure("i1-02-summary-ladder", size=(FULL, 3.0), kind="story",
        alt="A ladder from the elements up over the ions and down to the crystal. Four numbered questions stand at their places: 1 at "
            "the steps up, what do the ions cost; 2 at the long step down, what does the crystal pay; 3 between the elements and the "
            "crystal, is it lower than its elements; 4 at a lower level beside the crystal, is it lower than its neighbours.")
def summary_ladder(c):
    page(c, FULL, 3.0)
    y0, top, low, other = 3.3, 6.35, 1.75, 0.75
    c.segment((0.3, y0), (3.6, y0), width=1.8)
    c.text((0.4, y0), "the elements", pos="below right", gap=4, size="footnotesize")
    c.segment((3.0, top), (8.6, top), width=1.8)
    c.text((5.4, top), "the free ions", pos="above", gap=4, size="footnotesize")
    c.segment((7.4, low), (10.1, low), width=1.8)
    c.text((8.75, low), "the crystal", pos="above right", gap=4, size="footnotesize")
    c.arrow((3.3, y0), (3.3, top), color=UP, width=3.0)
    c.arrow((8.0, top), (8.0, low), color=MARK, width=3.0)
    c.segment((3.6, y0), (7.2, y0), color="muted", width=0.7, dash="dashed")
    c.arrow((6.6, y0), (6.6, low), color=DOWN, width=2.2)
    c.segment((6.2, low), (7.4, low), color="muted", width=0.7, dash="dashed")
    c.segment((10.9, other), (13.2, other), width=1.8, color=WRONG)
    c.text((12.05, other), "another salt", pos="below", gap=4, size="footnotesize", color=WRONG)
    c.arrow((10.1, low - 0.08), (10.95, other + 0.12), color=WRONG, width=2.0)
    marks = (((3.75, 4.85), "1", ("What do the", "ions cost?"), UP), ((8.45, 4.6), "2", ("What does the", "crystal pay?"), MARK),
             ((3.35, 2.2), "3", ("Is it lower than", "its elements?"), DOWN), ((11.0, 2.05), "4", ("Lower than", "its neighbours?"), WRONG))
    for (x, y), n, words, colour in marks:
        c.circle((x + 0.25, y), 0.27, fill=tint(colour, 0.82), color=colour, width=1.2)
        c.text((x + 0.25, y), n, size="footnotesize")
        for i, w in enumerate(words):
            c.text((x + 0.65, y + 0.2 - 0.4 * i), w, pos="right", gap=0, size="footnotesize", color=colour)
