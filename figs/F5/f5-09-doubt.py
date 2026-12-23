"""F5, Chapter 9, Sections 5 and 6 and the problems: other constants, a missing name, salt, four measured buffers, a label and a lemon."""

import csv
import math
import os

import numpy as np
from _f5_09 import AMOUNTS, BAD, CHOSEN, FINE, GOOD, LOST, RAW, STRUT, TEX, WELL, X, Plot, bound, box, card, changed, cross, end, nice, page, say, tick, tint, walk

from chb.figlib import FULL, figure

LG2 = math.log10(2)
LG = {r[0]: r[2] for r in WELL}


@figure("f5-09-two-tables-two-answers", size=(FULL, 2.7), kind="graph",
        alt="Left, bars for the change of the pH when one constant is doubled: hydrogencarbonate minus 0.23, carbon dioxide plus 0.24, H2PO4 minus plus 0.02, CaCO3 minus 0.03, CaHCO3 plus 0.00, and all ten less water plus 0.01. Right, the share of the calcium with a partner: 7.8 percent with 11.435 and 3.4 percent with 6.27.")
def two_answers(c):
    page(c, FULL, 2.7)
    rows = []
    for name in ("CO2", "H2PO4-", "CaHCO3+", "CaCO3", "HCO3-"):
        x, _, _ = walk(changed(name, LG[name] + LG2))
        rows.append((nice(TEX[name]), -x[0] + X[0]))
    x, _, _ = walk(tuple((n, t, k + (LG2 if a[0] >= 0 and k else 0), a) for n, t, k, a in WELL))
    rows.append(("all of them", -x[0] + X[0]))
    got = [round(v, 3) for _, v in rows]
    assert got == [0.239, 0.020, -0.004, -0.035, -0.225, 0.010] or max(abs(a - b) for a, b in zip(got, (0.239, 0.020, -0.004, -0.035, -0.225, 0.010), strict=True)) < 0.0011, got
    say(c, 0.1, 6.45, "one constant doubled:", color=CHOSEN)
    say(c, 0.1, 6.0, "how far does the pH move?", color=CHOSEN)
    zero, u = 5.2, 9.0
    for k, (words, v) in enumerate(rows):
        y = 5.2 - 0.72 * k - (0.15 if k == 5 else 0)
        say(c, 0.1, y, words)
        a, b = sorted((zero, zero + u * v))
        box(c, a, y - 0.2, max(b, a + 0.03), y + 0.2, tint(CHOSEN if k < 5 else GOOD, 0.5), CHOSEN if k < 5 else GOOD, 0.9)
        if v >= 0:
            say(c, b + 0.12, y, f"${v:+.2f}$", size=FINE)
        elif v > -0.005:
            say(c, zero + 0.15, y, "0.00", size=FINE)
        else:
            end(c, a - 0.12, y, f"${v:+.2f}$", size=FINE)
    c.segment((zero, 0.95), (zero, 5.55), color="ink", width=0.9)
    c.text((zero, 0.55), STRUT + "no change", size=FINE, color=RAW)
    say(c, 9.0, 6.45, "calcium with a partner,", color=CHOSEN)
    say(c, 9.0, 6.0, "in percent", color=CHOSEN)
    p = Plot(c, (9.5, 1.55, 13.2, 5.2), (0, 2), (0, 9))
    p.axes((), (0, 2, 4, 6, 8), grid=True)
    for k, (lgk, colour) in enumerate(((11.435, CHOSEN), (6.27, LOST))):
        _, m, _ = walk(changed("CaHCO3+", lgk))
        v = 100 * bound(m)
        assert round(v, 1) == (7.8, 3.4)[k]
        a, b = p.at(k + 0.22, 0)[0], p.at(k + 0.78, 0)[0]
        box(c, a, 1.55, b, p.at(0, v)[1], tint(colour, 0.5), colour, 1.0)
        c.text(((a + b) / 2, p.at(0, v)[1] + 0.28), STRUT + f"{v:.1f}")
        c.text(((a + b) / 2, 1.2), STRUT + (r"$\lg K$ 11.435" if k == 0 else "6.27"), size=FINE)
    c.text((11.35, 0.6), STRUT + "for " + nice("CaHCO_3^+"), size=FINE)


# How far each constant is moved: the uncertainty of the report of 1991 where it gives one, and a guess of our own for four.
# The constants of a pair hang together: when HCO3- moves, CO2 and CaHCO3+ move with it.
ALONE = {"OH-": 0.01, "NH4+": 0.05, "H3PO4": 0.05, "CaHCO3+": 0.07, "CaCO3": 0.14, "CaHPO4": 0.10}


def shaken():
    """A hundred answers (pH, percent of the calcium with a partner), each from constants with small chance changes."""
    rng = np.random.default_rng(9)
    out = []
    for _ in range(100):
        a, b = rng.normal(0, 0.01, 2)
        p, q = rng.normal(0, 0.03, 2)
        move = {"HCO3-": a, "CO2": a + b, "HPO4-2": p, "H2PO4-": q}
        for name, sd in ALONE.items():
            move[name] = rng.normal(0, sd)
        move["CaHCO3+"] += a
        move["CaHPO4"] += p
        x, m, _ = walk(tuple((n, t, k + move.get(n, 0.0), s) for n, t, k, s in WELL))
        out.append((-x[0], 100 * bound(m)))
    return out


@figure("f5-09-shake-the-constants", size=(FULL * 0.95, 2.9), kind="graph",
        alt="A cloud of a hundred computed points. Across: the pH, from 7.56 to 7.64. Up: the share of the calcium with a partner, from 6.5 to 9.8 percent. A cross of two lines marks the answer without shaking, pH 7.60 and 7.8 percent.")
def shake(c):
    page(c, FULL * 0.95, 2.9)
    pts = shaken()
    ph, part = np.array(pts).T
    assert len(pts) == 100 and abs(ph.mean() - 7.601) < 1e-3 and abs(ph.std(ddof=1) - 0.015) < 1e-3 and abs(part.std(ddof=1) - 0.65) < 0.02
    p = Plot(c, (1.2, 1.25, 9.3, 6.6), (7.4, 7.8), (0, 11))
    p.axes((7.4, 7.5, 7.6, 7.7, 7.8), (0, 2, 4, 6, 8, 10), "pH", "calcium with a partner, in percent", fx=lambda v: f"{v:.1f}", grid=True)
    u, v = p.at(-X[0], 100 * bound(AMOUNTS))
    c.segment((u, 1.25), (u, 6.6), color=RAW, width=0.9, dash="dashed")
    c.segment((1.2, v), (9.3, v), color=RAW, width=0.9, dash="dashed")
    p.dots(pts, r=1.0, color=CHOSEN)
    say(c, 9.6, 5.9, "100 answers")
    say(c, 9.6, 5.1, "pH: they scatter")
    say(c, 9.6, 4.65, "by 0.015", color=CHOSEN)
    say(c, 9.6, 3.85, "calcium: they")
    say(c, 9.6, 3.4, "scatter by 0.7", color=LOST)
    say(c, 9.6, 2.3, "dashed: without", size=FINE, color=RAW)
    say(c, 9.6, 1.9, "shaking", size=FINE, color=RAW)


@figure("f5-09-missing-species", size=(FULL, 2.2), kind="graph",
        alt="Two bars for the 0.100 mmol/L of phosphate. With the full list: HPO4 two minus 0.041, H2PO4 minus 0.017 and CaHPO4 0.042. Without CaHPO4 in the list: HPO4 two minus 0.072 and H2PO4 minus 0.028. Beside both stands: all tests pass.")
def missing(c):
    page(c, FULL, 2.2)
    short = tuple(r for r in WELL if r[0] != "CaHPO4")
    _, other, _ = walk(short)
    assert abs(other["HPO4-2"] - 0.072) < 5e-4
    u = 90.0
    for k, (words, m) in enumerate((("with 15 names", AMOUNTS), ("with 14 names, " + nice("CaHPO_4") + " left out", other))):
        y = 3.65 - 2.35 * k
        say(c, 0.1, y + 0.95, words, color=CHOSEN if k == 0 else LOST)
        x = 0.1
        for name, fill in (("HPO4-2", tint(GOOD, 0.55)), ("H2PO4-", "#DCE6F7"), ("CaHPO4", tint(LOST, 0.65))):
            if name not in m:
                continue
            w = m[name] * u
            box(c, x, y - 0.4, x + w, y + 0.55, fill, "ink", 0.9)
            c.text((x + w / 2, y + 0.29), STRUT + nice(TEX[name]), size=FINE)
            c.text((x + w / 2, y - 0.14), STRUT + f"{m[name]:.3f}", size=FINE)
            x += w
        tick(c, 9.6, y + 0.35)
        say(c, 9.95, y + 0.35, "the totals fit", size=FINE, color=GOOD)
        tick(c, 9.6, y - 0.15)
        say(c, 9.95, y - 0.15, "the charge is zero", size=FINE, color=GOOD)
    c.text((4.6, 0.35), STRUT + "phosphate in mmol/L, together 0.100", size=FINE, color=RAW)


@figure("f5-09-error-program-found-it", size=(FULL * 0.95, 2.25), kind="drawing",
        alt="Two pictures. Left, with a red cross: a bottle of water goes into a program, and the names of all that is in it come out. Right, with a green tick: a list of names and the totals go into a program, and only amounts come out, one for each name of the list.")
def found(c):
    page(c, FULL * 0.95, 2.25)
    for x0, x1, colour in ((0.1, 6.0, BAD), (6.3, 12.7, GOOD)):
        card(c, x0, 0.1, x1, 5.6, color=colour, width=1.3)
    cross(c, 0.55, 5.1)
    say(c, 0.95, 5.1, "it finds what is there", color=BAD)
    tick(c, 6.75, 5.1)
    say(c, 7.15, 5.1, "it shares out", color=GOOD)
    for x0, into, out in ((0.1, ["the water"], ["names", "and amounts"]), (6.5, ["your names,", "your totals"], ["amounts for", "your names"])):
        card(c, x0 + 2.05, 2.1, x0 + 3.8, 3.5, color="ink", fill="white", width=1.4)
        c.text((x0 + 2.92, 2.8), STRUT + "program")
        for k, words in enumerate(into):
            c.text((x0 + 1.0, 4.15 - 0.45 * k + (0 if len(into) == 2 else -0.2)), STRUT + words, size=FINE)
        c.path([(x0 + 1.0, 3.4), (x0 + 1.0, 2.8)], color="ink", width=1.5)
        c.arrow((x0 + 1.0, 2.8), (x0 + 1.95, 2.8), color="ink", width=1.5)
        c.path([(x0 + 3.85, 2.8), (x0 + 4.85, 2.8)], color="ink", width=1.5)
        c.arrow((x0 + 4.85, 2.8), (x0 + 4.85, 2.05), color="ink", width=1.5)
        for k, words in enumerate(out):
            c.text((x0 + 4.75, 1.75 - 0.42 * k), STRUT + words, size=FINE)
    c.text((3.05, 0.55), STRUT + "as if it had looked", size=FINE, color=BAD)
    c.text((9.5, 0.55), STRUT + "what you do not name stays hidden", size=FINE, color=GOOD)


def davies(s):
    r = math.sqrt(s)
    return -0.509 * (r / (1 + r) - 0.3 * s)


@figure("f5-09-activities-left-out", size=(FULL * 0.95, 2.6), kind="graph",
        alt="A curve of the shift of the constant against the ionic strength from 0 to 0.5 mol/L. It falls steeply at first, minus 0.10 at 0.005 and minus 0.32 at 0.1, and flattens to about minus 0.4. After 0.1 the curve is dashed. A dot marks the well water.")
def activities(c):
    page(c, FULL * 0.95, 2.6)
    assert abs(davies(0.1) + 0.1070) < 1e-4 and abs(3 * davies(0.01) + 0.134) < 1e-3
    p = Plot(c, (1.6, 1.25, 9.4, 5.85), (0, 0.5), (-0.5, 0))
    p.axes((0, 0.1, 0.2, 0.3, 0.4, 0.5), (0, -0.1, -0.2, -0.3, -0.4, -0.5), "ionic strength in mol/L", "shift of the constant", fx=lambda v: f"{v:.1f}", fy=lambda v: f"${v:.1f}$" if v else "0", grid=True)
    xs = [0.1 * (k / 60) ** 2 for k in range(61)]
    p.line([(s, 3 * davies(s)) for s in xs], color=CHOSEN, width=2.2)
    p.line([(0.1 + 0.01 * k, 3 * davies(0.1 + 0.01 * k)) for k in range(41)], color=CHOSEN, width=1.6, dash="dashed")
    well = 0.00587
    u, v = p.at(well, 3 * davies(well))
    c.point((u, v), color=GOOD, r=2.4)
    say(c, u + 0.3, v + 0.36, f"the well water, ${3 * davies(well):.2f}$", color=GOOD)
    u, v = p.at(0.1, 3 * davies(0.1))
    c.point((u, v), color=CHOSEN, r=2.0)
    say(c, u + 0.15, v + 0.4, f"${3 * davies(0.1):.2f}$ at 0.1", color=CHOSEN)
    say(c, 9.7, 3.4, "dashed: here the", size=FINE, color=RAW)
    say(c, 9.7, 3.0, "rule gets worse", size=FINE, color=RAW)


COMPUTED = {"A1": (7.201, 6.794, 0.4504), "A5": (7.201, 6.844, 0.1497), "A11": (7.199, 6.887, 0.0913), "A16": (7.199, 7.016, 0.0208)}   # printed by 09-buffers


@figure("f5-09-lab-buffer-table", size=(FULL, 2.6), kind="graph",
        alt="Four buffers on one axis of pH from 6.6 to 7.3. For A1, with ionic strength 0.45, the measured pH is 6.634, with salt it is computed as 6.794 and without as 7.201. For A5 6.793, 6.844 and 7.201. For A11 6.854, 6.887 and 7.199. For A16, the thinnest, 7.003, 7.016 and 7.199.")
def buffers(c):
    page(c, FULL, 2.6)
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "..", "..", "data", "P2", "phosphate-buffers-nbs", "extract", "table-8.csv"), encoding="utf-8") as f:
        table = {r["solution"]: r for r in csv.DictReader(f)}
    p = Plot(c, (3.6, 1.2, 13.1, 5.3), (6.6, 7.3), (0, 4))
    p.axes((6.6, 6.7, 6.8, 6.9, 7.0, 7.1, 7.2, 7.3), (), "pH", fx=lambda v: f"{v:.1f}")
    say(c, 0.1, 5.75, "buffer", size=FINE, color=RAW)
    say(c, 1.5, 5.75, "ionic strength", size=FINE, color=RAW)
    for k, (name, (plain, salty, strength)) in enumerate(COMPUTED.items()):
        m1, m2, measured = (float(table[name][j]) for j in ("m1", "m2", "pH_25"))
        assert abs(2 * m1 + 3 * m2 - strength) < 0.003 and abs(7.207 + math.log10(m2 / m1) - plain) < 0.002, (name, 2 * m1 + 3 * m2)
        _, y = p.at(0, 3.5 - k)
        say(c, 0.1, y, name)
        say(c, 1.5, y, f"{strength:.2f}")
        c.segment((3.6, y), (13.1, y), color="light", width=0.6)
        a, b, d = (p.at(v, 0)[0] for v in (measured, salty, plain))
        c.segment((a, y), (d, y), color="muted", width=0.8, dash="dotted")
        c.segment((b, y - 0.27), (b, y + 0.27), color=CHOSEN, width=2.4)
        c.segment((d, y - 0.27), (d, y + 0.27), color=LOST, width=2.4, dash="dotted")
        c.point((a, y), color="ink", r=2.5)
        if k == 0:
            say(c, 3.7, y + 0.55, "measured", size=FINE)
            c.text((b, y + 0.55), STRUT + "with salt", size=FINE, color=CHOSEN)
            c.text((d, y + 0.55), STRUT + "without salt", size=FINE, color=LOST)


@figure("f5-09-problem-hard-water", size=(FULL * 0.9, 1.9), kind="graph",
        alt="Two bars made of three parts each, on an axis in mmol/L of charge from 0 to 8, marked as invented. Plus: calcium about 5, magnesium about 1, sodium 1. Minus: hydrogencarbonate 5, sulfate 1, chloride about one half. The plus bar is a little longer.")
def hard_water(c):
    page(c, FULL * 0.9, 1.9)
    p = Plot(c, (1.4, 1.15, 11.8, 4.3), (0, 8), (0, 2))
    p.axes(range(9), (), "charge in mmol/L", grid=True)
    for k in range(9):
        u, _ = p.at(k, 0)
        c.segment((u, 1.15), (u, 4.3), color="light", width=0.5)
    sets = (("plus", (("Ca^{2+}", 2 * 100 / 40.08, "#D9ECD9"), ("Mg^{2+}", 2 * 12 / 24.31, "#F1EFE8"), ("Na^+", 23 / 22.99, "#E9DDF3"))), ("minus", (("HCO_3^-", 305 / 61.02, "#DCE6F7"), ("SO_4^{2-}", 2 * 48 / 96.06, "#FBE3C2"), ("Cl^-", 18 / 35.45, "#E4F0EA"))))
    for k, (words, parts) in enumerate(sets):
        _, y = p.at(0, 1.5 - k)
        end(c, 1.2, y, words)
        x = 0.0
        for tex, v, fill in parts:
            a, b = p.at(x, 0)[0], p.at(x + v, 0)[0]
            box(c, a, y - 0.45, b, y + 0.45, fill, RAW, 1.0)
            c.text(((a + b) / 2, y), STRUT + nice(tex), size="" if v > 0.6 else FINE)
            x += v
    end(c, 11.8, 4.5, "invented", size=FINE, color=RAW)


LEMON = (("H+", "H^+", 0.0, (1, 0)), ("Cit-3", "Cit^{3-}", 0.0, (0, 1)), ("OH-", "OH^-", -14.0, (-1, 0)), ("HCit-2", "HCit^{2-}", 5.68, (1, 1)), ("H2Cit-", "H_2Cit^-", 10.06, (2, 1)), ("H3Cit", "H_3Cit", 13.02, (3, 1)))


def glasses(c, filled):
    page(c, FULL * 0.95, 2.6)
    fills = {"H3Cit": tint(LOST, 0.55), "H2Cit-": "#FBE3C2", "HCit-2": "#DCE6F7", "Cit-3": tint(CHOSEN, 0.55)}
    tex = {r[0]: r[1] for r in LEMON}
    for k in range(4):
        x = 0.95 + 3.05 * k
        x1 = x + 1.7
        lg, m, _ = walk(LEMON, (750 - 250 * k, 250))
        share = {n: m[n] / 250 for n in fills}
        assert abs(sum(share.values()) - 1) < 1e-8
        if filled:
            y = 1.3
            for n, fill in fills.items():
                h = 3.75 * share[n]
                if h > 0.02:
                    box(c, x, y, x1, y + h, fill, "muted", 0.7)
                if h > 0.45:
                    c.text(((x + x1) / 2, y + h / 2), STRUT + nice(tex[n]) + f" {100 * share[n]:.0f}", size=FINE)
                elif h > 0.1:
                    c.text(((x + x1) / 2, y + h + 0.22), STRUT + nice(tex[n]) + f" {100 * share[n]:.0f}", size=FINE)
                y += h
            c.text(((x + x1) / 2, 5.95), STRUT + f"pH {-lg[0]:.2f}", color=CHOSEN)
            assert round(-lg[0], 2) == (1.79, 3.67, 5.03, 9.54)[k]
        else:
            for j in range(1, 4):
                c.segment((x, 1.3 + 3.75 * j / 4), (x1, 1.3 + 3.75 * j / 4), color="light", width=0.8, dash="dotted")
            c.text(((x + x1) / 2, 3.17), "?", size="Large", color=RAW)
        c.path([(x, 5.5), (x, 1.3), (x1, 1.3), (x1, 5.5)], color="ink", width=1.6)
        c.text(((x + x1) / 2, 0.9), STRUT + (["no sodium", "1 sodium", "2 sodium", "3 sodium"][k]))
    for v, words in ((1.3, "0"), (1.3 + 3.75 / 2, "50"), (5.05, "100")):
        end(c, 0.8, v, words, size=FINE)
    c.text((6.4, 0.35), STRUT + "for each acid; shares in percent", size=FINE, color=RAW)


@figure("f5-09-problem-lemon", size=(FULL * 0.95, 2.6), kind="drawing",
        alt="Four empty glasses with a scale from 0 to 100 percent and a question mark in each. They have no sodium, one, two and three sodium for each citric acid.")
def problem_lemon(c):
    glasses(c, False)


@figure("f5-09-answer-lemon", size=(FULL * 0.95, 2.6), kind="graph",
        alt="The four glasses with their shares. No sodium, pH 1.79: H3Cit 94 percent and H2Cit minus 6. One sodium, pH 3.67: H3Cit 14, H2Cit minus 72, HCit two minus 14. Two sodium, pH 5.03: H2Cit minus 15, HCit two minus 69, Cit three minus 16. Three sodium, pH 9.54: Cit three minus 100 percent.")
def answer_lemon(c):
    glasses(c, True)
