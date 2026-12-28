"""M2, Chapter 6, Sections 6.3 and 6.4: two kinds of push, the squeeze, the balance of four parts, and where ions end."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _m2_06 import GOLD, MADELUNG, MARK, MINUS, PLUS, R0, WRONG, C, page, plot
from chb.figlib import FULL, WIDE, figure, tint

PULL = MADELUNG["NaCl"] * C / R0
MOL = 27.01                                               # cm3 for one mole of NaCl
B = 23.70                                                 # GPa, from the squeeze at small pressure
RAYS = ((0.95, 1.4), (0.90, 3.2), (0.85, 5.8), (0.80, 9.3), (0.75, 14.1), (0.70, 20.2), (0.65, 29.0))


def born(r, n):
    return -PULL * (R0 / r - (R0 / r) ** n / n)


def soft(r, length):
    return -PULL * (R0 / r - length / R0 * math.exp((R0 - r) / length))


@figure("m2-06-two-kinds-of-push", size=(WIDE, 2.8), aspect="auto", kind="graph",
        alt="Two model curves of the energy of salt against the distance, one with the push as a power and one with the push as an exponential. Both "
            "have the lowest place at 282 pm. The power gives minus 753 there, the exponential minus 763. The curves differ most at short distance.")
def two(c):
    f = plot(c, (225, 420), (-800, -550), (0, 0, 8.6, 5.1))
    f.axes("r", "E", "pm", "kJ/mol", xticks=range(250, 401, 50), yticks=range(-800, -549, 50), over=0.15)
    lo = 232
    while born(lo, 8) > -550:
        lo += 0.5
    lo2 = 225
    while soft(lo2, 32) > -550:
        lo2 += 0.5
    f.curve(lambda r: born(r, 8), lo, 415, color=MINUS)
    f.curve(lambda r: soft(r, 32), lo2, 415, color=WRONG)
    c.segment(f(R0, -800), f(R0, -745), color="muted", width=0.7, dash="dashed")
    c.point(f(R0, born(R0, 8)), color=MINUS, r=2.6)
    c.point(f(R0, soft(R0, 32)), color=WRONG, r=2.6)
    c.text(f(258, -585), "push as a power, $n = 8$: $-753$", pos="right", gap=0, color=MINUS)
    c.text(f(322, -765), "push as an exponential: $-763$", pos="right", gap=0, color=WRONG)
    c.label(f(R0, -800), "r_0", pos="above right", gap=4)


@figure("m2-06-squeeze-a-crystal", size=(WIDE, 2.8), aspect="auto", kind="graph",
        alt="The volume of salt, as a part of the volume without pressure, against the pressure up to 30 gigapascals. Seven measured dots fall from "
            "0.95 at 1.4 to 0.65 at 29. A straight line with the slope of the start leaves the dots soon and reaches 0.8 at 4.7 gigapascals.")
def squeeze(c):
    f = plot(c, (0, 30), (0.6, 1.0), (0, 0, 8.6, 5.0))
    f.axes("P", r"V/V_0", "GPa", "", xticks=range(0, 31, 5), yticks=(0.6, 0.7, 0.8, 0.9, 1.0), over=0.15)
    f.curve(lambda p: 1 - p / B, 0, 9.4, color=WRONG, width=1.0, dash="dashed")
    c.text(f(9.4, 0.625), "as soft as at the start", pos="right", gap=2, color=WRONG, size="footnotesize")
    a = 4.0                                               # the slope of B with pressure in a Murnaghan curve
    f.curve(lambda p: (1 + a * p / B) ** (-1 / a), 0, 29.5, color=MARK, width=1.0)
    c.text(f(20.5, 0.72), "model", pos="above right", gap=2, color=MARK)
    c.point(f(0, 1), color="ink", r=2.6)
    for v, p in RAYS:
        c.point(f(p, v), color="ink", r=2.6)


@figure("m2-06-slope-and-curve", size=(FULL, 2.4), panels=2, share=False, kind="graph",
        alt="Two pictures of the bottom of an energy curve. On the left two curves with the same depth, one narrow and one wide. On the right "
            "two curves with the same bend at the bottom and different depths. The heat gives the depth and the squeeze gives the bend.")
def bend(a, b):
    for c in (a, b):
        c.view(0, 6.4, 0, 5.6)
        c.arrow((0.5, 0.4), (6.2, 0.4), width=0.8)
        c.arrow((0.5, 0.4), (0.5, 5.4), width=0.8)
        c.label((6.1, 0.4), "r", pos="below", gap=3)
        c.label((0.5, 5.3), "E", pos="right", gap=4)
    for k, color in ((2.6, WRONG), (0.62, MARK)):
        w = math.sqrt(2.6 / k)
        a.path([(3.2 + w * (t / 40), 1.4 + k * (w * t / 40) ** 2) for t in range(-40, 41)], color=color, width=1.3)
    a.point((3.2, 1.4), r=2.6)
    a.text((3.2, 1.25), "one depth", pos="below", gap=2)
    a.text((3.95, 4.3), "hard", pos="above", gap=2, color=WRONG)
    a.text((5.3, 4.3), "soft", pos="above", gap=2, color=MARK)
    for y, color in ((1.1, MINUS), (2.6, PLUS)):
        b.path([(3.2 + 1.2 * t / 40, y + 1.3 * (1.2 * t / 40) ** 2) for t in range(-40, 41)], color=color, width=1.3)
        b.point((3.2, y), color=color, r=2.6)
    b.text((4.7, 1.8), "deep", pos="right", gap=0, color=MINUS)
    b.text((4.6, 4.0), "not so deep", pos="right", gap=0, color=PLUS)
    b.text((1.95, 4.75), "one bend", pos="right", gap=0)


@figure("m2-06-check-harder-salt", size=(WIDE, 2.45), aspect="auto", kind="graph",
        alt="Three straight lines from zero: the relative loss of volume in percent against the pressure up to one gigapascal. Line A ends at "
            "1.4 percent, line B at 3.8 percent, line C at 5.1 percent.")
def harder(c):
    f = plot(c, (0, 1), (0, 6), (0, 0, 8.4, 4.2))
    f.axes("P", "", "GPa", "", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0), yticks=range(7), over=0.15)
    c.text((0, 4.75), "loss of volume in \\%", pos="right", gap=0)
    for name, b, color in (("A", 69.9, WRONG), ("B", 26.6, MINUS), ("C", 19.7, MARK)):
        c.segment(f(0, 0), f(1, 100 / b), color=color, width=1.4)
        c.text(f(1, 100 / b), name, pos="right", gap=4, color=color)


@figure("m2-06-four-parts-of-the-energy", size=(FULL, 2.7), kind="graph",
        alt="The energy of salt as steps. The pull goes down to minus 861.0. The push goes up by 107.6, the clouds go down by 24.3 and "
            "the motion goes up by 6.0, to minus 772. A line shows the value from heats, minus 787.4. The scale starts at minus 650 and is cut.")
def four(c):
    page(c, FULL, 2.7)
    f = plot(c, (0, 10), (-900, -720), (1.5, 0.35, 11.0, 5.7))
    f.axes("", "E", "", "kJ/mol", xticks=(), yticks=range(-900, -719, 30), over=0.15)
    c.arrow(f(0.95, -722), f(0.95, -861.0), color=MINUS, width=2.0)
    c.text(f(1.05, -736), "pull", pos="right", gap=2, color=MINUS)
    c.label(f(1.05, -749), "-861.0", pos="right", gap=2, color=MINUS)
    level = -861.0
    for x, v, words, color, tag in ((3.0, 107.6, "push", WRONG, "+107.6"), (5.2, -24.3, "clouds", MARK, "-24.3"), (7.4, 6.0, "motion", PLUS, "+6.0")):
        c.segment(f(x - 2.05, level), f(x + 0.6, level), color="muted", width=0.6, dash="dashed")
        top, low = max(level, level + v), min(level, level + v)
        c.polygon([f(x - 0.4, low), f(x + 0.4, low), f(x + 0.4, top), f(x - 0.4, top)], fill=tint(color, 0.6), color=color, width=0.8)
        c.text((f(x, top)[0], f(x, top)[1] + 0.45), words, pos="above", gap=1, color=color)
        c.label(f(x, top), tag, pos="above", gap=3, color=color, size="footnotesize")
        level += v
    c.segment(f(7.0, level), f(10, level), color="ink", width=1.2)
    c.label(f(10, level), "-772", pos="right", gap=4)
    c.segment(f(0, -787.4), f(10, -787.4), color=GOLD, width=1.6, dash="dashed")
    c.label(f(10, -787.4), "-787.4", pos="right", gap=4)
    c.text(f(9.0, -787.4), "from heats", pos="below", gap=3, color="mutedtext", size="footnotesize")


@figure("m2-06-six-salts-again", size=(FULL, 2.6), kind="graph",
        alt="For six salts, how far three estimates lie from the lattice enthalpy, in percent. With an exponent from a table the misses are 3 to 6 percent. "
            "With an exponent from the squeeze they are 2 to 4 percent. With an exponential push they are 0 to 2 percent.")
def six(c):
    page(c, FULL, 2.6)
    f = plot(c, (0, 6), (-7, 1), (1.2, 0.8, 9.6, 5.7))
    f.axes("", "", xticks=(), yticks=range(-7, 2), over=0.12)
    c.text((1.2, 6.2), "miss in \\%", pos="center")
    rows = (("LiF", 1046, 1005, 1010.6, 1039.0), ("LiCl", 861, 810, 827.7, 841.9), ("NaF", 928, 898, 912.6, 929.2),
            ("NaCl", 787, 753, 763.0, 774.3), ("KF", 826, 795, 807.9, 819.0), ("KCl", 718, 686, 694.3, 702.3))
    c.segment(f(0, 0), f(6, 0), color="ink", width=1.0)
    for i, (name, true, *ways) in enumerate(rows):
        x = i + 0.5
        pts = [f(x + 0.22 * (k - 1), 100 * (v / true - 1)) for k, v in enumerate(ways)]
        c.polyline(pts, color="muted", width=0.7)
        for p, color in zip(pts, (MINUS, GOLD, WRONG), strict=True):
            c.point(p, color=color, r=3)
        c.label((f(x, 0)[0], 0.45), rf"\mathrm{{{name}}}", pos="center", gap=0)
    for y, words, color in ((4.9, "$n$ from a table", MINUS), (4.1, "$n$ from the squeeze", GOLD), (3.3, "exponential push", WRONG)):
        c.point((9.95, y), color=color, r=3)
        c.text((10.1, y), words, pos="right", gap=2)


@figure("m2-06-silver-does-not-fit", size=(WIDE, 2.3), aspect="auto", kind="graph",
        alt="Bars for the part of the lattice enthalpy that a model of ions does not reach: 34 kilojoules per mole for silver fluoride, 75 for "
            "silver chloride, 84 for silver bromide and 105 for silver iodide.")
def silver(c):
    f = plot(c, (0, 4), (0, 120), (0, 0, 8.4, 4.4))
    f.axes("", "", xticks=(), yticks=range(0, 121, 20), over=0.12)
    c.text((0, 4.95), "missing part (kJ/mol)", pos="right", gap=0)
    for i, (name, v) in enumerate((("AgF", 34), ("AgCl", 75), ("AgBr", 84), ("AgI", 105))):
        c.polygon([f(i + 0.25, 0), f(i + 0.75, 0), f(i + 0.75, v), f(i + 0.25, v)], fill=tint(GOLD, 0.4), color="ink", width=0.7)
        c.label(f(i + 0.5, v), str(v), pos="above", gap=3)
        c.label(f(i + 0.5, 0), rf"\mathrm{{{name}}}", pos="below", gap=5)


@figure("m2-06-from-ion-to-pair", size=(FULL, 1.95), kind="drawing",
        alt="Four small groups in a row. Sodium chloride and silver chloride have six neighbours, silver iodide and silicon have four. The charge "
            "between the neighbours grows from left to right.")
def slide(c):
    page(c, FULL, 1.95)
    for i, (name, n, cloud, a, b) in enumerate((("NaCl", 6, 0.0, PLUS, MINUS), ("AgCl", 6, 0.35, PLUS, MINUS), ("AgI", 4, 0.6, PLUS, MINUS), ("Si", 4, 0.9, "#64748B", "#64748B"))):
        x, y = 1.65 + 3.38 * i, 2.75
        for k in range(n):
            t = math.radians((0 if n == 6 else 45) + 360 * k / n)
            u = (math.cos(t), math.sin(t))
            if cloud:
                w = 0.09 + 0.2 * cloud
                side = [(x + s * u[0] + e * w * math.sin(math.pi * (s - 0.25) / 0.75) * -u[1], y + s * u[1] + e * w * math.sin(math.pi * (s - 0.25) / 0.75) * u[0]) for e, line in ((1, range(11)), (-1, range(10, -1, -1))) for s in [0.25 + 0.075 * q for q in line]]
                c.polygon(side, fill=tint(GOLD, 1 - cloud), color=GOLD, width=0.5)
            q = (x + 1.18 * u[0], y + 1.18 * u[1])
            c.circle(q, 0.36, fill=tint(b, 0.62), color=b, width=0.7)
        c.circle((x, y), 0.25 if i < 3 else 0.36, fill=tint(a, 0.62), color=a, width=0.7)
        c.label((x, 0.65), rf"\mathrm{{{name}}}", pos="center", gap=0)
        c.text((x, 0.15), f"{n} neighbours", pos="center", gap=0, color="mutedtext", size="footnotesize")


@figure("m2-06-problem-energy-curve", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="The bottom of a model curve of salt between 270 and 295 pm. The lowest place is at 282 pm with minus 753.4 kilojoules per mole. A second "
            "mark stands one percent further, at 284.8 pm, a little higher at minus 753.1.")
def curve(c):
    f = plot(c, (270, 296), (-754, -748), (0, 0, 8.4, 4.6))
    f.axes("r", "E", "pm", "kJ/mol", xticks=range(270, 296, 5), yticks=range(-754, -747), over=0.12)
    f.curve(lambda r: born(r, 8), 271.0, 295, color=MARK)
    c.point(f(R0, born(R0, 8)), color=MARK, r=2.8)
    q = 1.01 * R0
    c.point(f(q, born(q, 8)), color=WRONG, r=2.8)
    c.segment(f(q, -754), f(q, born(q, 8)), color=WRONG, width=0.7, dash="dashed")
    c.text(f(q, -753.75), "1\\% further", pos="right", gap=4, color=WRONG)
