"""I2, Chapter 11, the labs and the problems: fig:che-ring-cord, fig:che-game-result, fig:che-sheet, fig:che-passport, fig:che-three-drawings,
fig:che-three-arms, fig:che-three-arms-answer."""

import math

from _i2 import METAL, STRUT, page
from _i2_10 import Frame
from _i2_11 import AMM, ENN, beta, game, mean
from _i2_11_draw import EDGE, arrow, bow, dot, en, panel, seat, six
from _i2_complex import ACROSS, brackets, octahedron

from chb.figlib import FULL, figure, tint


@figure("i2-11-ring-and-cord", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A sheet of seven times seven fields with M on the middle field. A thick line goes round the three times three fields in the middle. The field "
            "right of M has the letters F and T. Beside it the moves: 1 up, 2 right, 3 down, 4 left, 5 and 6 stay.")
def cord(c):
    page(c, FULL, 2.9)
    x0, y0, s = 0.4, 0.4, 0.94
    for k in range(8):
        c.segment((x0 + s * k, y0), (x0 + s * k, y0 + 7 * s), color="mutedtext", width=0.6)
        c.segment((x0, y0 + s * k), (x0 + 7 * s, y0 + s * k), color="mutedtext", width=0.6)
    c.rounded_rect(x0 + 2 * s, y0 + 2 * s, x0 + 5 * s, y0 + 5 * s, 0.01, color=ENN, width=3.0)
    m = (x0 + 3.5 * s, y0 + 3.5 * s)
    c.circle(m, 0.32, fill="#CBD5E1", color=EDGE, width=1.0)
    c.text(m, STRUT + r"\textbf{M}", gap=0)
    for u, w, hue in ((-0.21, "F", AMM), (0.21, "T", ENN)):
        c.rounded_rect(m[0] + s + u - 0.18, m[1] - 0.2, m[0] + s + u + 0.18, m[1] + 0.2, 0.03, fill="white", color=hue, width=1.1)
        c.text((m[0] + s + u, m[1]), STRUT + rf"\textbf{{{w}}}", gap=0, color=hue)
    x = 8.0
    for k, (what, words) in enumerate((("1", "up"), ("2", "right"), ("3", "down"), ("4", "left"), ("5, 6", "stay"))):
        y = 6.55 - 0.62 * k
        c.text((x + 0.5, y), STRUT + rf"\textbf{{{what}}}", gap=0)
        c.text((x + 1.3, y), STRUT + words, pos="right", gap=0)
        if k < 4:
            u, v = ((0, 1), (1, 0), (0, -1), (-1, 0))[k]
            c.arrow((x + 3.1 - 0.22 * u, y - 0.22 * v), (x + 3.1 + 0.22 * u, y + 0.22 * v), color="ink", width=1.3)
    c.text((x, 2.85), STRUT + r"\textbf{F}, free: the whole sheet", pos="right", gap=0, color=AMM)
    c.text((x, 2.2), STRUT + r"\textbf{T}, tied: inside the thick line", pos="right", gap=0, color=ENN)
    c.text((x, 1.55), STRUT + r"\textbf{M}, the metal", pos="right", gap=0)


@figure("i2-11-game-result", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Bars for the chance of each number of visits in 60 throws. The free hand: 37 per cent for no visit, falling fast, mean 1.9. The tied hand: a hill "
            "between 3 and 11 with its top at 6 or 7, mean 6.8.")
def result(c):
    page(c, FULL, 2.75)
    free, tied = game(7), game(3)
    assert abs(mean(free) - 1.9) < 0.05 and abs(mean(tied) - 6.8) < 0.05 and abs(free[0] - 0.37) < 0.005
    assert sum(tied[3:12]) > 0.8 and max(range(61), key=lambda n: tied[n]) in (6, 7)
    f = Frame(c, 1.5, 1.3, 13.0, 6.6, (-0.6, 16.6), (0, 0.4))
    f.axes((), (), "visits to M in 60 throws", "")
    for v in (0, 0.1, 0.2, 0.3, 0.4):
        c.segment((f.left, f.y(v)), (f.right, f.y(v)), color="light", width=0.6)
        c.label((f.left - 0.12, f.y(v)), rf"{100 * v:.0f}\,\%", pos="left", gap=0, size="footnotesize", tick=True)
    c.segment((f.left, f.low), (f.right, f.low), color="ink", width=1.0)
    for n in range(17):
        for share, u, hue in ((free[n], -0.38, AMM), (tied[n], 0.02, ENN)):
            if share > 0.0005:
                c.rounded_rect(f.x(n + u), f.low, f.x(n + u + 0.36), f.y(share), 0.005, fill=tint(hue, 0.4), color=hue, width=0.7)
        if n % 2 == 0:
            c.label((f.x(n), f.low - 0.14), str(n), pos="below", gap=1, size="footnotesize", tick=True)
    c.text((f.x(1.7), f.y(0.33)), STRUT + "the free hand, 1.9 in the mean", pos="right", gap=0, color=AMM)
    c.text((f.x(7.2), f.y(0.18)), STRUT + "the tied hand, 6.8 in the mean", pos="right", gap=0, color=ENN)


@figure("i2-11-sheet-fifty", size=(FULL, 3.2), aspect="auto", kind="drawing",
        alt="An empty sheet. Above, a table with the columns pair, powers of ten, gain, heat and freedom, and three empty lines. Below, an empty scale from "
            "minus 60 to plus 20 kJ/mol with a line at zero.")
def sheet(c):
    page(c, FULL, 3.2)
    cols = (("pair", 0.2), ("powers of ten", 2.5), ("gain, kJ/mol", 5.3), ("heat", 8.1), ("freedom", 10.7))
    top, h = 7.9, 0.78
    c.rounded_rect(0.2, top - 4 * h, 13.25, top, 0.08, color=METAL, width=1.1, fill="white")
    for k in range(1, 4):
        c.segment((0.2, top - k * h), (13.25, top - k * h), color="mutedtext", width=0.6)
    for name, x in cols:
        if x > 1:
            c.segment((x, top), (x, top - 4 * h), color="mutedtext", width=0.6)
        c.text((x + 0.2, top - h / 2), STRUT + name, pos="right", gap=0, color="mutedtext")
    f = Frame(c, 0.8, 0.95, 12.7, 4.1, (-60, 20), (0, 3))
    for v in range(-60, 21, 10):
        c.segment((f.x(v), f.low), (f.x(v), f.high), color="ink" if v == 0 else "light", width=1.4 if v == 0 else 0.7)
        c.label((f.x(v), f.low - 0.14), str(v), pos="below", gap=1, size="footnotesize", tick=True)
    c.segment((f.left, f.low), (f.right, f.low), color="ink", width=1.0)
    c.text((f.x(0) - 0.15, 4.4), STRUT + "helps en", pos="left", gap=0, color="mutedtext")
    c.text((f.x(0) + 0.15, 4.4), STRUT + "helps ammonia", pos="right", gap=0, color="mutedtext")
    c.text((f.right, 0.2), STRUT + "kJ/mol", pos="left", gap=0)


ROWS = (("formula", r"$\mathrm{[Ni(en)_3]^{2+}}$"), ("neighbours and shape", "6, octahedron"), ("oxidation number", ""), ("d electrons, unpaired", ""),
        ("rings, atoms in each", ""), ("all three together", ""), ("one en stays", ""))


@figure("i2-11-problem-passport", size=(FULL, 2.35), aspect="auto", kind="structure",
        alt="Left: a nickel ion with six nitrogen atoms at the corners of an octahedron, joined in pairs by three bows, in brackets with the charge 2+. "
            "Right: a list. Formula and shape are filled in, the other five lines are empty.")
def passport(c):
    page(c, FULL, 2.35)
    at = octahedron(c, 2.65, 3.0, "Ni", ["N"] * 6, s=1.45, r=0.34)
    top, low = max(range(6), key=lambda k: at[k][1]), min(range(6), key=lambda k: at[k][1])
    left = [k for k in range(6) if at[k][0] < 2.5]
    right = sorted((k for k in range(6) if at[k][0] > 2.8), key=lambda k: at[k][1])
    for i, j in ((top, right[1]), (low, right[0]), left):
        assert ACROSS[i] != j
        way = [p for p in bow(at[i], at[j], (2.65, 3.0), 0.6) if min(math.dist(p, at[i]), math.dist(p, at[j])) > 0.33]
        c.path(way, color=ENN, width=1.8)
    brackets(c, 2.65, 3.0, r"2+", w=2.05, h=2.2)
    x, w, h, y = 5.9, 7.35, 0.72, 5.52
    c.rounded_rect(x, y - h * len(ROWS), x + w, y, 0.1, color=METAL, width=1.1, fill="white")
    for k, (name, words) in enumerate(ROWS):
        at = y - (k + 0.5) * h
        if k:
            c.segment((x, at + h / 2), (x + w, at + h / 2), color="light", width=0.7)
        c.text((x + 0.18, at), STRUT + name, pos="right", gap=0, color="mutedtext")
        if words:
            c.text((x + 4.1, at), STRUT + words, pos="right", gap=0)
        else:
            c.segment((x + 4.1, at - 0.16), (x + 7.1, at - 0.16), color="mutedtext", width=0.8)


@figure("i2-11-problem-three-drawings", size=(FULL, 3.5), aspect="auto", kind="particles",
        alt="Three rows. P: six ammonia at nickel and three en before; after it, one en stretches across the metal to two opposite places, and six "
            "ammonia are free. Q: after it three en hold, and only three ammonia are free. R: after it three en hold neighbouring places, and six are free.")
def drawings(c):
    page(c, FULL, 3.5)
    for k, name in enumerate("PQR"):
        y = 7.35 - 2.93 * k
        panel(c, 0.15, y - 1.36, 13.3, y + 1.36)
        c.text((0.55, y + 0.95), STRUT + rf"\textbf{{{name}}}", gap=0)
        six(c, 2.15, y, 0.88, "NH3")
        for j in range(3):
            en(c, 4.6, y + 0.72 - 0.78 * j, 0.3, 0, r=0.14)
        arrow(c, 5.5, 6.6, y)
        x = 8.35
        if name == "P":
            pts = [seat(x, y, 0.88, j) for j in range(6)]
            for p in pts:
                c.segment((x, y), p, color=ENN, width=1.0)
            for a, b in ((1, 2), (4, 5)):
                c.path(bow(pts[a], pts[b], (x, y), 0.85), color=ENN, width=1.8)
            c.path([pts[0], (x + 0.4, y + 0.62), (x + 0.5, y), (x + 0.4, y - 0.62), pts[3]], color=ENN, width=1.8, smooth=True)
            c.circle((x, y), 0.35, fill="#CBD5E1", color=EDGE, width=1.0)
            c.label((x, y), r"\mathrm{Ni}", pos="center", gap=0, size="footnotesize", tick=True)
            for p in pts:
                dot(c, p, ENN, 0.176)
        else:
            six(c, x, y, 0.88, "en")
        n = 3 if name == "Q" else 6
        for j in range(n):
            dot(c, (10.8 + 0.75 * (j % 3), y + (0 if n == 3 else 0.4 - 0.8 * (j // 3))), AMM, 0.17)


def ladder(c, answer):
    page(c, FULL, 2.6)
    f = Frame(c, 1.4, 1.3, 12.8, 6.2, (0.3, 6.7), (0, 24))
    f.axes((1, 2, 3, 4, 5, 6), (0, 5, 10, 15, 20), "hands of the ligand", r"$\log K$")
    two, four, six_ = beta("Ni2+", "en", 1), beta("Ni2+", "NTA", 1), beta("Ni2+", "EDTA", 1)
    assert (two, four, six_) == (7.32, 12.79, 20.1)
    for n, v, words, hue in ((1, 2.61, "ammonia", AMM), (2, two, "en", ENN), (4, four, "nitrilotriacetate", "#C2410C"), (6, six_, "EDTA", "#C2410C")):
        p = f.at(n, v)
        c.circle(p, 0.13, fill=hue, color=hue)
        c.label((p[0] + 0.22, p[1] - 0.05), str(v), pos="right", gap=0, size="footnotesize", tick=True, halo=True)
        c.text((p[0], p[1] + 0.5), STRUT + words, gap=0, color=hue, halo=True)
    x = f.x(3)
    if answer:
        c.rounded_rect(x - 0.3, f.y(10), x + 0.3, f.y(12), 0.03, fill=tint(ENN, 0.5), color=ENN, width=1.2)
        c.text((x, f.y(12) + 0.35), STRUT + "10 to 12", gap=0, color=ENN, halo=True)
    else:
        c.rounded_rect(x - 0.3, f.y(5.2), x + 0.3, f.y(17), 0.03, fill="white", color="mutedtext", width=1.0, dash="dashed")
        c.label((x, f.y(11.1)), r"\mathbf{?}", pos="center", gap=0)
    assert math.pi > 3


@figure("i2-11-problem-three-arms", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Logarithm of the constant on nickel against the hands of the ligand. One hand, ammonia: 2.61. Two, en: 7.32. Four, nitrilotriacetate: "
            "12.79. Six, EDTA: 20.1. At three hands an empty box with a question mark.")
def three_arms(c):
    ladder(c, False)


@figure("i2-11-answer-three-arms", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The same graph as in the problem, with a band from 10 to 12 at three hands, between 7.32 for two hands and 12.79 for four.")
def three_arms_answer(c):
    ladder(c, True)
