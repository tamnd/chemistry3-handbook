"""I1, Chapter 12, Section 4: what a bond of xenon is worth, and why fluorine pays and chlorine does not."""

import math

import numpy as np
from _i1_12 import CL2, DOWN, EV, F2, GOLD, KRF, MARK, PUSH, TONE, UP, WRONG, XEF, ball, card, move, page, rung, say, tint

from chb.figlib import FULL, figure

GAS4, SOLID4 = -209.0, -251.0                           # kJ/mol, XeF4 above its elements
XECL = 88.0                                             # kJ/mol, the loan


@figure("i1-12-ladder-to-xef4", size=(FULL, 2.9), kind="energy-profile",
        alt="An energy ladder. From xenon and two F2 at 0 up by 316 kilojoules per mole to xenon and four fluorine atoms, then down "
            "by 525 to the gas XeF4 at minus 209. A dashed rung at minus 251 is the solid.")
def ladder(c):
    page(c, FULL, 2.9)
    y = lambda e: 3.05 + 0.0099 * e                                                                 # noqa: E731
    top = 2 * F2
    c.arrow((0.9, 0.35), (0.9, 6.7), width=1.2)
    c.text((0.2, 6.95), "kJ/mol", pos="right", gap=0, size="footnotesize")
    for e in (top, 0, GAS4, SOLID4):
        c.segment((0.8, y(e)), (0.9, y(e)), width=0.9)
        c.text((0.75, y(e)), f"{e:.0f}" if e >= 0 else f"$-${-e:.0f}", pos="left", gap=0, size="scriptsize")
    rung(c, 1.4, y(0), 3.0)
    c.label((2.9, y(0)), r"\mathrm{Xe + 2\,F_2}", pos="below", gap=4, size="small")
    rung(c, 4.3, y(top), 4.4)
    c.label((6.5, y(top)), r"\mathrm{Xe + 4\,F}", pos="above", gap=4, size="small")
    rung(c, 8.3, y(GAS4), 2.7)
    c.label((11.1, y(GAS4)), r"\mathrm{XeF_4}", pos="right", gap=0, size="small")
    c.text((12.1, y(GAS4)), "gas", pos="right", gap=0, size="footnotesize")
    rung(c, 8.3, y(SOLID4), 2.7, dash="dashed", width=1.3, color="#6B7280")
    c.text((11.1, y(SOLID4) - 0.12), "solid", pos="right", gap=0, size="footnotesize", color="#6B7280")
    move(c, 4.35, y(0), y(top), color=UP)
    say(c, 1.75, y(170), ("+316: two", "bonds F−F"), color=UP)
    move(c, 8.5, y(top), y(GAS4), color=DOWN)
    say(c, 8.75, y(150), (f"$-${top - GAS4:.0f}: four bonds", "Xe−F, so 131 each"), color=DOWN)
    c.arrow((5.5, y(0)), (5.5, y(GAS4)), color=MARK, width=1.6)
    c.text((5.65, y(-105)), "$-$209 is measured", pos="right", gap=0, size="footnotesize", color=MARK)
    c.segment((4.4, y(0)), (8.35, y(0)), color="muted", dash="dotted", width=0.9)
    c.segment((5.2, y(GAS4)), (8.3, y(GAS4)), color="muted", dash="dotted", width=0.9)


@figure("i1-12-weak-but-enough", size=(FULL, 2.4), kind="graph",
        alt="Bars for bonds to fluorine in kilojoules per mole: silicon 597, phosphorus 490, carbon 489, xenon 132, krypton 49, and "
            "the bond in F2 with 158. A dotted line at 79, half of 158. Xenon is above it and krypton below it.")
def weak(c):
    page(c, FULL, 2.4)
    x0, k, y0 = 1.9, 0.0172, 5.55
    rows = (("Si−F", 597, "#94A3B8"), ("P−F", 490, "#94A3B8"), ("C−F", 489, "#94A3B8"), ("Xe−F", XEF, TONE["Xe"]), ("Kr−F", KRF, TONE["Kr"]), ("F−F", F2, GOLD))
    x = x0 + k * F2 / 2
    c.segment((x0, y0 + 0.4), (x0, y0 - 6 * 0.72 + 0.3), width=1.1)
    for i, (name, value, tone) in enumerate(rows):
        y = y0 - 0.72 * i - (0.1 if name == "F−F" else 0)
        c.text((x0 - 0.15, y), name, pos="left", gap=0, size="footnotesize")
        c.polygon([(x0, y - 0.23), (x0 + k * value, y - 0.23), (x0 + k * value, y + 0.23), (x0, y + 0.23)], fill=tint(tone, 0.35), color=tone, width=0.9)
        c.text((max(x0 + k * value, x), y), f"{value:.0f}", pos="right", gap=4, size="footnotesize")
    c.segment((x, y0 + 0.4), (x, 0.95), color=WRONG, width=1.8, dash="dotted")
    c.text((x, 0.9), "79: half of 158", pos="below", gap=1, size="footnotesize", color=WRONG)
    y = y0 - 3 * 0.72
    c.text((x0 + k * XEF + 1.15, y), "above the line: a gain from F$_2$", pos="right", gap=0, size="footnotesize", color=TONE["Xe"])
    c.text((x0 + k * XEF + 1.15, y - 0.72), "below the line: no gain", pos="right", gap=0, size="footnotesize", color=TONE["Kr"])
    c.text((13.1, 0.75), "kJ/mol", pos="left", gap=0, size="footnotesize", color="muted")


@figure("i1-12-why-not-chlorine", size=(FULL, 2.7), panels=2, kind="energy-profile",
        alt="Two ladders. With fluorine: up 158 to open F2, down 264 for two bonds, and the end lies 107 kilojoules per mole below the start. With "
            "chlorine: up 243 to open Cl2, down 176 for two bonds, and the end lies 67 above the start.")
def why_not(a, b):
    y = lambda e: 0.0155 * e                                                                        # noqa: E731
    for c, s, tone, open_, bond, end in ((a, "F", "#4D7C0F", F2, XEF, -107.0), (b, "Cl", "#15803D", CL2, XECL, CL2 - 2 * XECL)):
        c.view(0, 6.5, -2.35, 4.45)
        assert abs(open_ - 2 * bond - end) < 1.2
        c.segment((0.2, 0), (6.3, 0), color="muted", dash="dotted", width=0.9)
        rung(c, 0.2, 0, 1.75)
        rung(c, 1.9, y(open_), 2.6)
        rung(c, 4.45, y(end), 1.7, color=MARK if end < 0 else WRONG, width=2.6)
        c.label((1.05, 0), rf"\mathrm{{Xe + {s}_2}}", pos="below", gap=4, size="footnotesize")
        c.label((3.2, y(open_)), rf"\mathrm{{Xe + 2\,{s}}}", pos="above", gap=4, size="footnotesize")
        c.label((5.3, y(end)), rf"\mathrm{{Xe{s}_2}}", pos="below" if end < 0 else "above", gap=4, size="footnotesize")
        move(c, 1.92, 0, y(open_), f"+{open_:.0f}", pos="left")
        move(c, 4.48, y(open_), y(end), pos="left")
        c.text((4.35, y(0.45 * open_ + 0.55 * max(end, 0) + 8)), rf"$-$2 $\times$ {bond:.0f}", pos="left", gap=0, size="footnotesize", color=DOWN)
        c.text((5.35, y(end)), f"+{end:.0f}" if end > 0 else f"$-${-end:.0f}", pos="above" if end < 0 else "below", gap=4, size="small", color=MARK if end < 0 else WRONG)
    a.caption, b.caption = "fluorine", "chlorine (the bond is a loan)"


@figure("i1-12-gases-by-ionization", size=(FULL, 2.9), kind="graph",
        alt="The bond energy in a difluoride against the first ionization energy. Points: krypton at 14.00 electron volts with 49, and "
            "xenon at 12.13 with 132 kilojoules per mole. The line through them falls by 44 per electron volt, is near 193 at radon "
            "and below zero at argon.")
def by_ionization(c):
    page(c, FULL, 2.9)
    X = lambda e: 1.6 + 1.62 * (e - 10)                                                             # noqa: E731
    Y = lambda b: 1.95 + 0.0205 * b                                                                 # noqa: E731
    slope = (KRF - XEF) / (EV["Kr"] - EV["Xe"])
    line = lambda e: XEF + slope * (e - EV["Xe"])                                                   # noqa: E731
    assert round(slope) == -44 and round(line(EV["Rn"])) in (193, 194) and line(EV["Ar"]) < 0
    c.segment((X(10), Y(0)), (X(16.9), Y(0)), color="muted", width=0.9)
    c.arrow((X(10), 1.05), (X(16.95), 1.05), width=1.1)
    c.arrow((X(10), 1.05), (X(10), 6.95), width=1.1)
    for e in range(10, 17):
        c.segment((X(e), 1.05), (X(e), 0.95), width=0.9)
        c.text((X(e), 0.95), str(e), pos="below", gap=1, size="footnotesize")
    for v in (0, 50, 100, 150, 200):
        c.segment((X(10) - 0.1, Y(v)), (X(10), Y(v)), width=0.9)
        c.text((X(10) - 0.12, Y(v)), str(v), pos="left", gap=1, size="footnotesize")
    c.text((7.2, 0.22), "first ionization energy (eV)", size="footnotesize")
    c.text((X(10) + 0.35, 6.85), "bond X−F in XF$_2$ (kJ/mol)", pos="right", gap=0, size="footnotesize")
    c.segment((X(10), Y(F2 / 2)), (X(16.7), Y(F2 / 2)), color=WRONG, dash="dotted", width=1.6)
    c.text((X(16.7), Y(F2 / 2)), "79: the elements win below", pos="above left", gap=2, size="footnotesize", color=WRONG)
    lo, hi = EV["Rn"] - 0.25, EV["Ar"] + 0.05
    c.segment((X(lo), Y(line(lo))), (X(hi), Y(line(hi))), color="ink", dash="dashed", width=1.3)
    for s, name in (("Rn", "radon?"), ("Xe", "xenon 132"), ("Kr", "krypton 49"), ("Ar", "argon?")):
        p = (X(EV[s]), Y(line(EV[s])))
        known = s in ("Xe", "Kr")
        c.circle(p, 0.15, fill=TONE[s] if known else "white", color=TONE[s], width=1.3)
        c.text(p, name, pos={"Kr": "below left", "Ar": "right"}.get(s, "above right"), gap=6, size="footnotesize", color=TONE[s])


@figure("i1-12-what-exists", size=(FULL, 2.5), kind="drawing",
        alt="A table of what was found. Helium: Na2He, in a crystal under huge pressure, no number. Neon: nothing. Argon: HArF, held "
            "in frozen argon, no number. Krypton: KrF2, above its elements. Xenon: XeF2, XeF4 and XeF6, below. Radon: a fluoride, "
            "reported in 1962, no number.")
def what_exists(c):
    page(c, FULL, 2.5)
    rows = (("He", r"\mathrm{Na_2He}", "a crystal under huge pressure", ""), ("Ne", "", "nothing that we have found", ""),
            ("Ar", r"\mathrm{HArF}", "held in frozen argon", ""), ("Kr", r"\mathrm{KrF_2}", "crystals that do not last", "above"),
            ("Xe", r"\mathrm{XeF_2,\ XeF_4,\ XeF_6}", "colourless crystals", "below"), ("Rn", "", "a fluoride, reported in 1962", ""))
    y0, h = 5.15, 0.86
    for x, w in ((1.75, "found"), (5.6, "how"), (11.9, "its height")):
        c.text((x, 5.95), w, pos="right" if x < 11 else "center", gap=0, size="footnotesize", color="muted")
    for i, (s, found, how, high) in enumerate(rows):
        y = y0 - h * i
        if i % 2 == 0:
            c.polygon([(0.3, y - h / 2), (13.15, y - h / 2), (13.15, y + h / 2), (0.3, y + h / 2)], fill="#F5F6F8", color=None)
        ball(c, 0.85, y, s, 0.33)
        if found:
            c.label((1.75, y), found, pos="right", gap=0, size="small")
        else:
            c.text((1.75, y), "−" if s == "Ne" else "no formula", pos="right", gap=0, size="footnotesize", color="muted")
        c.text((5.6, y), how, pos="right", gap=0, size="footnotesize")
        tone = {"above": WRONG, "below": MARK}.get(high)
        if tone:
            card(c, 11.1, y - 0.28, 12.7, y + 0.28, fill=tint(tone, 0.86), color=tone)
            c.text((11.9, y), high, size="footnotesize", color=tone)
        else:
            c.text((11.9, y), "−", size="small", color="muted")


@figure("i1-12-misconception-compound-of-helium", size=(FULL, 2.3), kind="drawing",
        alt="Left, a helium atom inside a round cage of atoms: the wall is all around it, and nothing runs between them. Right, "
            "a xenon atom between two fluorine atoms with clouds of electrons between them; the arrows mark the bonds, 132 "
            "kilojoules per mole each.")
def caged(c):
    page(c, FULL, 2.3)
    card(c, 0.25, 0.25, 6.45, 5.6, fill="#FBFAF5", color="muted")
    card(c, 6.85, 0.25, 13.2, 5.6, fill="#F3F8F7", color="muted")
    c.text((3.35, 5.2), "in a cage", size="small")
    c.text((10.0, 5.2), "in a molecule", size="small")
    x, y, r = 3.35, 3.0, 1.6
    pts = [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(0, 360, 30)]
    inner = [(x + 1.1 * math.cos(math.radians(a)), y + 1.1 * math.sin(math.radians(a))) for a in range(15, 375, 60)]
    c.path(pts, closed=True, color="muted", width=1.6)
    c.path(inner, closed=True, color="light", width=1.2)
    for i, p in enumerate(inner):
        c.segment(p, pts[2 * i], color="light", width=1.0)
        c.segment(p, pts[(2 * i + 1) % 12], color="light", width=1.0)
    for p in pts:
        c.circle(p, 0.16, fill="#4B5563", color="ink", width=0.6)
    ball(c, x, y, "He", 0.46)
    c.arrow((5.75, 4.55), (4.75, 3.95), color=PUSH, width=1.6)
    c.text((5.75, 4.6), "the wall", pos="above", gap=2, size="footnotesize", color=PUSH)
    c.text((x, 0.75), "open the door, and it is helium", size="footnotesize")
    y = 3.0
    for s in (-1, 1):
        mid = 10.0 + 0.95 * s
        c.polygon([(mid + 1.05 * math.cos(t), y + 0.5 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 60)], fill=tint(MARK, 0.55), color=MARK, width=0.9)
    for s in (-1, 1):
        ball(c, 10.0 + 1.9 * s, y, "F", 0.42)
        c.arrow((10.0 + 0.95 * s, 4.25), (10.0 + 0.95 * s, 3.55), color=MARK, width=1.6)
    ball(c, 10.0, y, "Xe", 0.55)
    c.text((10.0, 4.3), "shared electrons, 132 kJ/mol each", pos="above", gap=2, size="footnotesize", color=MARK)
    c.text((10.0, 0.75), "nothing here is xenon as it was", size="footnotesize")


@figure("i1-12-check-argon", size=(0.9 * FULL, 2.2), kind="energy-profile",
        alt="A ladder for ArF2. From argon and F2 at 0 up by 158 kilojoules per mole to argon and two fluorine atoms. From there an "
            "arrow with a question mark goes down to a dashed rung at the height of the elements, and an empty box stands for the "
            "bond.")
def check_argon(c):
    w = 0.9 * FULL
    page(c, w, 2.2)
    y = lambda e: 1.3 + 0.0195 * e                                                                  # noqa: E731
    rung(c, 0.8, y(0), 3.0)
    c.label((2.3, y(0)), r"\mathrm{Ar + F_2}", pos="below", gap=4, size="small")
    rung(c, 3.7, y(F2), 4.0)
    c.label((5.7, y(F2)), r"\mathrm{Ar + 2\,F}", pos="above", gap=4, size="small")
    rung(c, 7.6, y(0), 3.2, dash="dashed")
    c.label((9.2, y(0)), r"\mathrm{ArF_2\,?}", pos="below", gap=4, size="small")
    c.segment((3.8, y(0)), (7.6, y(0)), color="muted", dash="dotted", width=0.9)
    move(c, 3.75, y(0), y(F2), "+158", pos="left", color=UP, size="small")
    move(c, 7.7, y(F2), y(0), color=DOWN)
    c.label((8.0, y(75)), r"-2\times", pos="right", gap=0, size="small", color=DOWN)
    card(c, 8.95, y(75) - 0.42, 10.2, y(75) + 0.42, color=DOWN, width=1.3)
    c.text((9.57, y(75)), "?", size="large", color=DOWN)
    c.text((w * 2.54 - 0.2, 5.25), "kJ/mol", pos="left", gap=0, size="footnotesize", color="muted")
