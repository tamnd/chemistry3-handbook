"""I2, Chapter 11, the opening and Section 1: fig:che-opening, fig:che-lengths, fig:che-towers, fig:che-check-copper, fig:che-three-tables."""

import math

from _i2 import STRUT, cross, page
from _i2_02 import bites, places, space
from _i2_11 import AMM, BAD, ENN, NICKEL, POWER, beta
from _i2_10 import AMMONIA, COPPER_K, EN, Frame
from _i2_11_draw import panel

from chb.figlib import FULL, figure, tint

GREY, NICKEL_HUE = "#64748B", "#3E7D5A"
IDEAL = 212.6                       # nickel to nitrogen with six ammonia, COD 2010746
TURN, TILT, SCALE = -20, 24, 0.0092


def en_parts():
    rows = places(2300357)
    atoms = [((0, 0, 0), "Ni", NICKEL_HUE, 0.42)] + [(p, e, ENN if e == "N" else GREY, 0.32 if e == "N" else 0.25) for e, _, _, p in rows]
    sticks = []
    for i, (e, _, ring, p) in enumerate(rows, 1):
        if e == "N":
            sticks.append((0, i, "ink"))
        for j, (g, _, other, q) in enumerate(rows, 1):
            if i < j and ring == other and {e, g} != {"N"} and math.dist(p, q) < 170:
                sticks.append((i, j, GREY))
    return atoms, sticks


@figure("i2-11-opening-two-nickel-ions", size=(FULL, 2.75), aspect="auto", kind="molecule-3d",
        alt="Two nickel ions in space. Left: six separate nitrogen atoms of ammonia at the corners of an octahedron, 212.6 pm from nickel. Right: "
            "six nitrogen atoms of three en, joined in pairs by two carbon atoms each, 213.2 pm from nickel.")
def opening(c):
    page(c, FULL, 2.75)
    d, _, _ = bites(2300357)
    assert abs(d - 213.2) < 0.05
    corners = [(IDEAL, 0, 0), (-IDEAL, 0, 0), (0, IDEAL, 0), (0, -IDEAL, 0), (0, 0, IDEAL), (0, 0, -IDEAL)]
    space(c, (3.4, 3.75), [((0, 0, 0), "Ni", NICKEL_HUE, 0.42)] + [(p, "N", AMM, 0.32) for p in corners], [(0, k, "ink") for k in range(1, 7)], TURN, TILT, SCALE)
    atoms, sticks = en_parts()
    assert len(sticks) == 6 + 9
    space(c, (10.0, 3.85), atoms, sticks, TURN, 55, SCALE)
    for x, words, n, hue in ((3.4, "six ammonia, one hand each", 212.6, AMM), (10.0, "three en, two hands each", 213.2, ENN)):
        c.text((x, 6.65), STRUT + words, gap=0, color=hue)
        c.text((x, 0.75), STRUT + f"nickel to nitrogen {n} pm", gap=0)
    c.text((3.4, 0.25), STRUT + "ideal shape, measured distance", gap=0, color="mutedtext")
    c.text((10.0, 0.25), STRUT + "measured places, no hydrogen drawn", gap=0, color="mutedtext")


@figure("i2-11-same-atoms-same-length", size=(FULL, 1.75), aspect="auto", kind="graph",
        alt="Two marks at nearly the same place on an axis from 200 to 220 pm. Six ammonia: 212.6 pm. Three en: 213.2 pm.")
def lengths(c):
    page(c, FULL, 1.75)
    f = Frame(c, 3.1, 1.15, 12.6, 4.0, (200, 220), (0, 2))
    for v in range(200, 221, 5):
        c.segment((f.x(v), f.low), (f.x(v), f.high), color="light", width=0.7)
        c.label((f.x(v), f.low - 0.14), str(v), pos="below", gap=1, size="footnotesize", tick=True)
    c.segment((f.left, f.low), (f.right, f.low), color="ink", width=1.0)
    for y, words, n, hue in ((1.45, "six ammonia", 212.6, AMM), (0.5, "three en", bites(2300357)[0], ENN)):
        c.segment((f.left, f.y(y)), (f.x(n), f.y(y)), color=hue, width=0.9, dash="dotted")
        c.circle((f.x(n), f.y(y)), 0.17, fill=tint(hue, 0.4), color=hue, width=1.1)
        c.text((f.left - 0.2, f.y(y)), STRUT + words, pos="left", gap=0, color=hue)
        c.label((f.x(n) + 0.3, f.y(y)), f"{n:.1f}", pos="right", gap=0, color=hue, halo=True)
    c.text((f.right, 0.25), STRUT + "nickel to nitrogen, pm", pos="left", gap=0)


@figure("i2-11-two-towers-of-log-beta", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Two stairs of the logarithm of the constant. With ammonia one stair at 5.06 for two molecules and one at 8.73 for six. With en stairs at "
            "7.32, 13.50 and 17.60 for one, two and three molecules. The gap between the tops is 8.87.")
def towers(c):
    page(c, FULL, 3.0)
    f = Frame(c, 1.5, 0.9, 12.9, 6.9, (0, 10), (0, 20))
    f.axes((), (0, 5, 10, 15, 20), "", r"$\log\beta$")
    two, top = beta("Ni2+", "NH3", 2, "llnl"), beta("Ni2+", "NH3", 6, "llnl")
    e = [beta("Ni2+", "en", n) for n in (1, 2, 3)]
    assert [round(b - a, 2) for a, b in zip([0, *e], e)] == [7.32, 6.18, 4.1] and abs(e[2] - top - 8.866) < 1e-9
    for x0, marks, hue, words in ((1.0, [(two, r"2\,\mathrm{NH_3}"), (top, r"6\,\mathrm{NH_3}")], AMM, "ammonia"),
                                  (5.2, [(e[0], r"1\,\mathrm{en}"), (e[1], r"2\,\mathrm{en}"), (e[2], r"3\,\mathrm{en}")], ENN, "en")):
        low = 0
        for v, name in marks:
            c.rounded_rect(f.x(x0), f.y(low), f.x(x0 + 1.7), f.y(v), 0.02, fill=tint(hue, 0.72), color=hue, width=1.1)
            c.label((f.x(x0 + 0.85), f.y((low + v) / 2)), name, pos="center", gap=0, color=hue)
            c.label((f.x(x0 + 1.7) + 0.12, f.y(v) - 0.05), f"{v:.2f}", pos="right", gap=0, size="footnotesize", tick=True, halo=True)
            low = v
        c.text((f.x(x0 + 0.85), 0.45), STRUT + words, gap=0, color=hue)
    x = f.x(8.2)
    c.segment((f.x(3.6), f.y(top)), (x + 0.2, f.y(top)), color="mutedtext", width=0.8, dash="dashed")
    c.segment((f.x(7.8), f.y(e[2])), (x + 0.2, f.y(e[2])), color="mutedtext", width=0.8, dash="dashed")
    c.arrow((x, f.y(top)), (x, f.y(e[2])), color="ink", width=1.3)
    c.label((x + 0.15, f.y((top + e[2]) / 2)), r"\mathbf{8.87}", pos="right", gap=0)
    c.text((x + 0.15, f.y((top + e[2]) / 2) - 0.5), STRUT + "the gain", pos="right", gap=0, color="mutedtext")


@figure("i2-11-check-gain-for-copper", size=(FULL, 1.55), aspect="auto", kind="drawing",
        alt="Four cards for copper(II). A: four ammonia, 12.4, no other ions. B: two en, 19.6, no other ions. C: four ammonia, 13.3, in 2 mol/L of an "
            "ammonium salt. D: one en, 10.5, no other ions.")
def cards(c):
    page(c, FULL, 1.55)
    salt = sum(math.log10(k) for k in COPPER_K[:4])
    assert abs(70.6 / POWER - 12.37) < 0.01 and abs(salt - 13.33) < 0.02
    assert beta("Cu2+", "en", 2) == 19.6 and beta("Cu2+", "en", 1) == 10.5
    for k, (name, formula, value, one, two) in enumerate((
            ("A", r"\mathrm{[Cu(NH_3)_4]^{2+}}", 12.4, "no other ions", "in the water"), ("B", r"\mathrm{[Cu(en)_2]^{2+}}", 19.6, "no other ions", "in the water"),
            ("C", r"\mathrm{[Cu(NH_3)_4]^{2+}}", 13.3, "2 mol/L of an", "ammonium salt"), ("D", r"\mathrm{[Cu(en)]^{2+}}", 10.5, "no other ions", "in the water"))):
        x = 0.2 + 3.3 * k
        panel(c, x, 0.2, x + 3.1, 3.75)
        c.text((x + 0.35, 3.4), STRUT + rf"\textbf{{{name}}}", gap=0)
        c.label((x + 1.55, 2.75), formula, pos="center", gap=0, color=ENN if "en" in formula else AMM)
        c.label((x + 1.55, 1.95), rf"\log\beta = {value}", pos="center", gap=0)
        c.text((x + 1.55, 1.15), STRUT + one, gap=0, color="mutedtext")
        c.text((x + 1.55, 0.65), STRUT + two, gap=0, color="mutedtext")


@figure("i2-11-three-tables-three-numbers", size=(FULL, 2.0), aspect="auto", kind="graph",
        alt="Three bars for the gain of nickel in powers of ten: 8.87 from two files of one program, 8.65 with the ammonia of the tables of 1982, and "
            "9.87, marked with a cross, from two different waters.")
def tables(c):
    page(c, FULL, 2.0)
    f = Frame(c, 6.1, 1.05, 12.3, 4.75, (0, 10), (0, 3))
    for v in (0, 2, 4, 6, 8, 10):
        c.segment((f.x(v), f.low), (f.x(v), f.high), color="light", width=0.7)
        c.label((f.x(v), f.low - 0.14), str(v), pos="below", gap=1, size="footnotesize", tick=True)
    c.segment((f.left, f.low), (f.right, f.low), color="ink", width=1.0)
    old = beta("Ni2+", "en", 3) - 51.1 / POWER
    mixed = sum(EN["Ni"]) - sum(AMMONIA["Ni"])
    assert abs(NICKEL[0] - 8.87) < 0.006 and abs(old - 8.65) < 0.006 and 9.865 < mixed < 9.88
    for k, (one, two, v, hue) in enumerate((("two free files", "no other ions, 25 °C", NICKEL[0], ENN), ("ammonia from 1982", "no other ions, 25 °C", old, ENN),
                                            ("both from 1945", "two kinds of water", 9.87, BAD))):
        y = f.y(2.5 - k)
        c.rounded_rect(f.left, y - 0.27, f.x(v), y + 0.27, 0.03, fill=tint(hue, 0.65), color=hue, width=1.0, dash="dashed" if hue == BAD else "solid")
        c.text((0.25, y), STRUT + one, pos="right", gap=0)
        c.text((5.95, y), STRUT + two, pos="left", gap=0, color="mutedtext")
        c.label((f.x(v) + 0.15, y), f"{v:.2f}", pos="right", gap=0, color=hue, halo=True)
    cross(c, 13.15, f.y(0.5), colour=BAD)
    c.text((f.right, 0.2), STRUT + "gain in powers of ten", pos="left", gap=0)
