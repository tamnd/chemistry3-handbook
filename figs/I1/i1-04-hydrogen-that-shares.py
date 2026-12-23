"""I1, Chapter 4, Section 3: rich and poor ends, the hydrogen bond, and the four halides of hydrogen."""

import csv
import os

from _i1_04 import (CHI, FULL, MARK, PULL, STRUT, WRONG, bond, card, cloud, el, hooks, math, np, page, words)

from chb.figlib import figure
from chb.figlib import physics as ph

RICH = el.role("negative")
# Heats of formation at 25 °C, kJ/mol (wagman1982)
HEATS = {14: (("CH_4", -74.81), ("SiH_4", 34.3), ("GeH_4", 90.8), ("SnH_4", 162.8)),
         15: (("NH_3", -46.11), ("PH_3", 5.4), ("AsH_3", 66.44), ("SbH_3", 145.105)),
         16: (("H_2O", -241.818), ("H_2S", -20.63), ("H_2Se", 29.7), ("H_2Te", 99.6)),
         17: (("HF", -271.1), ("HCl", -92.307), ("HBr", -36.40), ("HI", 26.48))}
LINE = {14: "#43474D", 15: "#1D4ED8", 16: "#0F6868", 17: "#B45309"}
CSV = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "P1", "rossini-1952", "extract", "boiling-points.csv")
with open(CSV, encoding="utf-8") as _f:
    BOIL = {r["formula"]: float(r["t_C"]) for r in csv.DictReader(_f)}


def ball(c, x, y, s, r, show="symbol"):
    el.atom(c, (x, y), s, r=r, show=show)


@figure("i1-04-rich-and-poor-ends", size=(FULL, 1.9), kind="molecule-3d",
        alt="Four bonds to hydrogen in a row, B-H, C-H, N-H and Cl-H, with a red cloud at the rich end. In B-H a thin cloud lies at the "
            "hydrogen, and the difference is 0.16. In C-H the cloud lies at the carbon, 0.35. In N-H, 0.84, and Cl-H, 0.96, a strong cloud "
            "lies at the partner.")
def rich_and_poor(c):
    page(c, FULL, 1.9)
    for i, s in enumerate(("B", "C", "N", "Cl")):
        x, y, d = 0.95 + 3.35 * i, 2.9, round(CHI[s] - CHI["H"], 2)
        rich = x if d > 0 else x + 1.55
        k = min(abs(d), 1.0)
        for j, big in enumerate((1.0, 0.82)):
            cloud(c, rich, y, (0.72 + 0.32 * k) * big + (0.12 if d > 0 else 0), (0.72 + 0.32 * k) * big + (0.12 if d > 0 else 0), RICH,
                  1 - (0.12 + 0.34 * k) * (1 if j else 0.6))
        bond(c, (x, y), (x + 1.55, y), width=2.2)
        ball(c, x, y, s, 0.56)
        ball(c, x + 1.55, y, "H", 0.4)
        c.text((x if d > 0 else x + 1.55, y + 1.42), STRUT + "rich", size="footnotesize", color=RICH)
        c.label((x + 0.78, 1.15), rf"\text{{difference}}\ {abs(d):.2f}", pos="center", size="footnotesize")
        c.label((x, 0.55), f"{CHI[s]:.2f}", pos="center", size="footnotesize", color="muted")
        c.label((x + 1.55, 0.55), f"{CHI['H']:.2f}", pos="center", size="footnotesize", color="muted")


@figure("i1-04-heats-along-the-rows", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="A graph of the heat of formation at 25 degrees against the period of the partner, 2 to 5, with one line for each group. Group 14 "
            "runs from CH4 at minus 75 up to SnH4 at 163, group 15 from NH3 at minus 46 to SbH3 at 145, group 16 from water at minus 242 to "
            "H2Te at 100, group 17 from HF at minus 271 to HI at 26 kJ/mol. Every line climbs, and the zero line crosses all of them.")
def heats(c):
    f = ph.Frame(c, (1.45, 5.75), (-300, 200))
    f.axes(r"\mathrm{period}", r"\Delta_\mathrm{f}H", "", "kJ/mol", xticks=(2, 3, 4, 5), yticks=(-300, -200, -100, 0, 100, 200), grid=False)
    c.path([f(1.45, 0), f(5.5, 0)], color="ink", width=0.9, dash="dashed")
    c.text(f(1.5, 0), "the elements", pos="above right", gap=2, size="footnotesize", color="muted")
    for g, line in HEATS.items():
        f.curve(([2, 3, 4, 5], [v for _, v in line]), color=LINE[g], width=1.5)
        for n, (_, v) in enumerate(line):
            f.point(n + 2, v, color=LINE[g])
        c.label(f(2, line[0][1]), rf"\mathrm{{{line[0][0]}}}", pos="left", gap=5, color=LINE[g])
        low = {16: -4, 17: 0, 15: -8, 14: 6}[g]
        c.label(f(5, line[3][1] + low), rf"\mathrm{{{line[3][0]}}}", pos="right", gap=5, color=LINE[g])


@figure("i1-04-boiling-again", size=(0.85 * FULL, 2.9), aspect="auto", kind="graph",
        alt="A graph of boiling points against the period, 2 to 5, for the hydrides of groups 14, 16 and 17. A dashed line through H2S, H2Se "
            "and H2Te foretells minus 93 degrees Celsius for water. Water is at 100, and an arrow says 193 degrees. Methane lies near the "
            "line of its group, hydrogen fluoride far above its sisters.")
def boiling_again(c):
    f = ph.Frame(c, (1.45, 5.8), (-180, 130))
    f.axes(r"\mathrm{period}", r"t_\mathrm{b}", "", "°C", xticks=(2, 3, 4, 5), yticks=(-150, -100, -50, 0, 50, 100), grid=False)
    names = {14: ("CH4", "SiH4", "GeH4", "SnH4"), 16: ("H2O", "H2S", "H2Se", "H2Te"), 17: ("HF", "HCl", "HBr", "HI")}
    for g, row in names.items():
        t = [BOIL[n] for n in row]
        f.curve(([3, 4, 5], t[1:]), color=LINE[g], width=1.3)
        for n, v in enumerate(t):
            f.point(n + 2, v, color=LINE[g])
        tex = ["".join(f"_{a}" if a.isdigit() else a for a in n) for n in row]
        c.label(f(2, t[0]), rf"\mathrm{{{tex[0]}}}", pos="left", color=LINE[g], gap=5)
        c.label(f(5, t[3]), rf"\mathrm{{{tex[3]}}}", pos="right", color=LINE[g], gap=5)
    t = [BOIL[n] for n in names[16]]
    slope, base = np.polyfit([3, 4, 5], t[1:], 1)
    guess = base + 2 * slope
    assert round(guess) == -93 and round(t[0] - guess) == 193
    c.path([f(2, guess), f(5, base + 5 * slope)], color=LINE[16], width=1.1, dash="dashed")
    f.point(2, guess, color=LINE[16], hollow=True)
    c.arrow(f(2.0, guess + 9), f(2.0, t[0] - 7), color=LINE[16], width=1.4)
    c.text(f(2.08, 45), "193 degrees", pos="right", color=LINE[16], gap=3, size="footnotesize")
    c.label(f(2.08, guess - 4), "-93", pos="below right", color=LINE[16], gap=1, size="footnotesize")


def hf(c, k, p, angle, rf=0.36, rh=0.25):
    """A molecule of HF with the fluorine at p, and its hydrogen 95 pm away in the direction of the angle. Gives the hydrogen."""
    a = math.radians(angle)
    q = (p[0] + 95 * k * math.cos(a), p[1] + 95 * k * math.sin(a))
    bond(c, p, q, width=2.4)
    return q


def chain(c, k, start, angles, rf=0.36, rh=0.25):
    p, spots = start, []
    for i, a in enumerate(angles):
        q = hf(c, k, p, a)
        t = math.radians(a)
        n = (p[0] + 250 * k * math.cos(t), p[1] + 250 * k * math.sin(t))
        spots.append((p, q))
        if i < len(angles) - 1:
            c.segment(q, n, color=PULL, width=1.5, dash="dashed")
        p = n
    for p, q in spots:
        ball(c, *q, "H", rh, show="none")
        ball(c, *p, "F", rf)
    return spots


@figure("i1-04-hydrogen-bond-3d", size=(FULL, 2.0), kind="molecule-3d",
        alt="Left: two molecules of hydrogen fluoride in a line, 95 pm inside the molecule and 155 pm from the hydrogen to the fluorine of the "
            "next one. Right: four molecules in a chain with corners, joined by dashed lines, at the same scale.")
def hydrogen_bond(c):
    page(c, FULL, 2.0)
    k = 0.0105
    y = 2.9
    (p, q), (n, _) = chain(c, k, (0.75, y), (0, 0))
    for a, b, words_, colour in ((p, q, "95 pm", "ink"), (q, n, "155 pm", PULL)):
        for u in (a, b):
            c.segment((u[0], y - 0.45), (u[0], y - 0.95), color="muted", width=0.5)
        c.arrow((a[0], y - 0.85), (b[0], y - 0.85), width=0.9, color=colour)
        c.arrow((b[0], y - 0.85), (a[0], y - 0.85), width=0.9, color=colour)
        c.text(((a[0] + b[0]) / 2, y - 0.9), words_, pos="below", gap=3, size="footnotesize", color=colour)
    words(c, 2.7, 0.65, ("two molecules",), pos="center")
    chain(c, k, (5.4, 2.25), (30, -30, 30, -30))
    words(c, 9.4, 0.65, ("a chain in the solid",), pos="center")
    c.segment((4.95, 0.4), (4.95, 4.7), color="light", width=1.0)
    c.text((8.55, 4.6), "dashed: hydrogen bond", size="footnotesize", color=PULL)


def water(c, x, y, turn, r=0.42, k=0.98, rh=0.29):
    """A water molecule with lines; turn is the direction of its middle axis. Gives the places of the two hydrogens."""
    hs = [(x + k * math.cos(math.radians(turn + s * 52.25)), y + k * math.sin(math.radians(turn + s * 52.25))) for s in (-1, 1)]
    for q in hs:
        bond(c, (x, y), q, width=2.4)
    for q in hs:
        ball(c, *q, "H", rh)
    ball(c, x, y, "O", r)
    return hs


@figure("i1-04-misconception-hydrogen-bond-inside", size=(FULL, 2.2), kind="molecule-3d",
        alt="Left, marked wrong: one water molecule, and the two lines from O to H carry the label hydrogen bond. Right, marked right: two "
            "water molecules. The lines inside carry the label shared pair, and a longer dashed line from a hydrogen of one molecule to the "
            "oxygen of the other carries the label hydrogen bond.")
def inside(c):
    w, h, mid = 2.54 * FULL, 2.54 * 2.2, 5.3
    page(c, FULL, 2.2)
    hooks(c, w, h, mid)
    a, b = water(c, 2.6, 2.6, -90, k=1.15)
    for p, x in ((a, 1.35), (b, 3.95)):
        mid_ = ((2.6 + p[0]) / 2, (2.6 + p[1]) / 2)
        c.segment((mid_[0], mid_[1] + 0.12), (x + (0.1 if x < 2 else -0.1), 4.02), color=WRONG, width=0.9)
    c.text((1.4, 4.3), STRUT + "hydrogen bond?", size="footnotesize", color=WRONG)
    c.text((3.85, 4.3), STRUT + "hydrogen bond?", size="footnotesize", color=WRONG)
    x, y = 7.1, 3.0
    hs = water(c, x, y, 52.25, k=0.95)
    right = hs[0]
    ox = x + 0.95 + 1.85
    c.segment((right[0] + 0.29, y), (ox - 0.42, y), color=PULL, width=1.9, dash="dashed")
    water(c, ox, y, 0)
    c.segment(((right[0] + ox) / 2, y - 0.12), (9.0, 1.35), color=PULL, width=0.9)
    c.text((9.6, 1.0), STRUT + "hydrogen bond", size="footnotesize", color=PULL)
    c.segment((x + 0.5, y - 0.1), (6.75, 1.35), width=0.9)
    c.text((6.75, 1.0), STRUT + "shared pair", size="footnotesize")


@figure("i1-04-proton-between-two", size=(FULL, 2.2), kind="molecule-3d",
        alt="Left: the ion FHF minus, a hydrogen exactly in the middle between two fluorines, 114 pm from each. Right: an ion H3O plus with "
            "three equal hydrogens, each with a dashed line to the oxygen of a water molecule around it.")
def between_two(c):
    page(c, FULL, 2.2)
    k, y, x = 0.0145, 3.05, 1.0
    d = 114 * k
    bond(c, (x, y), (x + 2 * d, y), width=2.6)
    for i in (0, 2):
        ball(c, x + i * d, y, "F", 0.52)
    ball(c, x + d, y, "H", 0.36)
    for i in (0, 1):
        for u in (x + i * d, x + i * d + d):
            c.segment((u, y - 0.65), (u, y - 1.15), color="muted", width=0.5)
        for s, e in ((0, 1), (1, 0)):
            c.arrow((x + (i + s) * d, y - 1.05), (x + (i + e) * d, y - 1.05), width=0.9)
        c.text((x + (i + 0.5) * d, y - 1.1), "114 pm", pos="below", gap=3, size="footnotesize")
    c.label((x + 2 * d + 0.55, y + 0.5), "-", pos="right", gap=1, size="normalsize")
    c.label((x + d, 0.55), r"\mathrm{FHF^-}", pos="center")
    c.segment((5.35, 0.4), (5.35, 5.2), color="light", width=1.0)
    x, y = 8.9, 2.85
    r1, r2 = 0.88, 2.2
    for a, turn in ((90, 25), (210, 215), (330, -35)):
        t = math.radians(a)
        q, o = (x + r1 * math.cos(t), y + r1 * math.sin(t)), (x + r2 * math.cos(t), y + r2 * math.sin(t))
        if a == 90:
            o = (x, y + 1.95)
        bond(c, (x, y), q, width=2.4)
        c.segment(q, o, color=PULL, width=1.5, dash="dashed")
        ball(c, *q, "H", 0.27)
        water(c, *o, turn, r=0.34, k=0.72, rh=0.22) if a != 90 else water(c, *o, 0, r=0.34, k=0.72, rh=0.22)
    ball(c, x, y, "O", 0.42)
    c.label((x + 0.45, y + 0.42), "+", pos="right", gap=1, size="normalsize")
    c.label((12.1, 4.7), r"\mathrm{H_3O^+}", pos="center")
    c.text((12.1, 4.25), "in water", size="footnotesize")


@figure("i1-04-acid-down-the-group", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A graph with four points. Across, the energy to break the bond of the gas: HI 298, HBr 366, HCl 432, HF 571 kJ/mol. Up, the Gibbs "
            "energy that is released when the gas goes into water and gives its proton: 53, 50, 36 and 6 kJ/mol. The stronger the bond, the "
            "less is released.")
def acid(c):
    f = ph.Frame(c, (270, 625), (0, 62))
    f.axes("", "", "", "", xticks=(300, 400, 500, 600), yticks=(0, 20, 40, 60), grid=False)
    pts = (("HI", 298, 53), ("HBr", 366, 50), ("HCl", 432, 36), ("HF", 571, 6))
    f.curve(([p[1] for p in pts], [p[2] for p in pts]), color="muted", width=0.8, dash="dashed")
    for s, x, y in pts:
        f.point(x, y, color=WRONG if s == "HF" else MARK, r=3)
        c.label(f(x, y), rf"\mathrm{{{s}}}", pos="above right", gap=4, color=WRONG if s == "HF" else MARK)
    c.text(f(275, 1), "bond energy (kJ/mol)", pos="above right", gap=2, size="footnotesize")
    c.text(f(272, 63), "Gibbs energy released in water (kJ/mol)", pos="right", gap=6, size="footnotesize")
    c.text(f(571, 12), "weak acid", pos="above right", gap=14, size="footnotesize", color=WRONG)
    c.text(f(330, 30), "strong acids", pos="center", size="footnotesize", color=MARK)


@figure("i1-04-check-which-end", size=(0.95 * FULL, 1.35), kind="molecule-3d",
        alt="Four bonds to hydrogen with the electronegativities under the letters: Si 1.90 and H 2.20, P 2.19 and H 2.20, S 2.58 and H 2.20, "
            "O 3.44 and H 2.20. No end is marked.")
def which_end(c):
    page(c, 0.95 * FULL, 1.35)
    for i, s in enumerate(("Si", "P", "S", "O")):
        x, y = 0.75 + 3.2 * i, 2.15
        card(c, x - 0.62, 0.2, x + 2.2, 3.25)
        bond(c, (x + 0.05, y), (x + 1.55, y), width=2.2)
        ball(c, x + 0.05, y, s, 0.52)
        ball(c, x + 1.55, y, "H", 0.38)
        c.label((x + 0.05, 0.85), f"{CHI[s]:.2f}", pos="center", size="footnotesize")
        c.label((x + 1.55, 0.85), f"{CHI['H']:.2f}", pos="center", size="footnotesize")
