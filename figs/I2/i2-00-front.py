"""I2, the front pages and the passports: fig:i2-four-questions, fig:i2-chapter-graph, fig:i2-passport, fig:i2-gap-and-stay."""

import csv
import math
from pathlib import Path

from _i2 import STRUT, page, passport, shelves, unpaired
from _i2_04 import digits, formula
from _i2_05 import glass
from _i2_10 import Frame
from _i2_complex import octahedron

from chb.figlib import FULL, figure

COLOURS = "real"
VIOLET, BLUE, MARK = "#7C3AED", "#1D4ED8", "#B45309"
DATA = Path(__file__).resolve().parents[2] / "data" / "I2"
KJ = 0.01196266                                                       # kJ/mol for 1 cm-1


def table(path):
    with open(DATA / path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


GAPS = {r["complex"]: float(r["gap_per_cm"]) for r in table("gaps/extract/gaps.csv")}
RATES = {r["ion"]: (float(r["constant_per_s"]), r["relation"], int(r["d_electrons"])) for r in table("water-exchange/extract/water.csv")}


@figure("i2-00-four-questions", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="On the left a glass with a violet solution, marked nickel and ammonia in water. On the right four questions with their answers. Who are the neighbours? Six ammonia. How large is the gap? "
            "10,750 per centimetre, 129 kJ/mol. How do the electrons sit? Eight d electrons, two of them single. Who takes the metal, and how soon? Three en could, and the time is open.")
def four_questions(c):
    page(c, FULL, 3.1)
    gap = GAPS["[Ni(NH3)6]2+"]
    assert round(gap) == 10750 and round(gap * KJ) == 129 and unpaired(8) == 2
    glass(c, 1.65, 2.6, "#A694D8", 2.3, 3.4, 0.78)
    c.text((1.65, 2.1), STRUT + "nickel and ammonia", gap=0)
    c.text((1.65, 1.65), STRUT + "in water", gap=0)
    rows = ((r"\textbf{1  Who are the neighbours?}", "six ammonia, in an octahedron"), (r"\textbf{2  How large is the gap?}", f"{digits(gap)} cm⁻¹, or 129 kJ/mol"),
            (r"\textbf{3  How do the electrons sit?}", "eight, and two of them are single"), (r"\textbf{4  Who takes the metal, how soon?}", "three en could; the time is open"))
    for k, (ask, say) in enumerate(rows):
        y = 6.95 - 1.9 * k
        if k:
            c.segment((3.7, y + 0.95), (13.3, y + 0.95), color="light", width=0.8)
        c.text((3.7, y + 0.27), STRUT + ask, pos="right", gap=0)
        c.text((4.05, y - 0.27), STRUT + say, pos="right", gap=0, color="mutedtext")
    x, y = 11.9, 6.95
    octahedron(c, x, y, "Ni", ["NH3"] * 6, s=0.62, r=0.2, m=0.24, words=False)
    y -= 1.9
    c.segment((x - 0.75, y - 0.5), (x + 0.75, y - 0.5), color="#0F6868", width=2.2)
    c.segment((x - 0.5, y + 0.55), (x + 0.5, y + 0.55), color=VIOLET, width=2.2)
    c.arrow((x, y), (x, y + 0.47), color="ink", width=1.0)
    c.arrow((x, y), (x, y - 0.42), color="ink", width=1.0)
    y -= 1.9
    shelves(c, x, y - 0.6, 0.78, 8, names=False, w=0.4, side=0.5)
    y -= 1.9
    c.circle((x - 0.95, y), 0.24, fill="#CBD5E1", color="#475569", width=1.1)
    c.label((x - 0.95, y), r"\mathrm{Ni}", pos="center", size="footnotesize", tick=True)
    c.arrow((x - 0.6, y), (x + 0.2, y), color="ink", width=1.5)
    for t in (90, 210, 330):
        a = math.radians(t)
        u, v = x + 0.78 + 0.42 * math.cos(a), y + 0.42 * math.sin(a)
        c.path([(u + 0.3 * math.cos(a + s), v + 0.3 * math.sin(a + s)) for s in (math.radians(100 + 160 * k / 16) for k in range(17))], color=BLUE, width=2.0)
    c.circle((x + 0.78, y), 0.24, fill="#CBD5E1", color="#475569", width=1.1)
    c.label((x + 0.78, y), r"\mathrm{Ni}", pos="center", size="footnotesize", tick=True)


ASKS = (("What is held, and by whom?", "1"), ("How many, and in which shape?", "1, 3"), ("What charge does the rule give?", "1, 2"), ("How many are left outside?", "4"),
        ("How far apart are the shelves?", "4, 5"), ("Single or in pairs?", "6"), ("Who holds it best, how strongly?", "9 to 11"), ("How soon does one go?", "12"))


@figure("i2-00-passport", size=(FULL, 1.98), aspect="auto", kind="drawing",
        alt="A table with eight lines for the iron(II) ion in water: six water in an octahedron, oxidation number plus 2, six d electrons, a gap of 10,400 per centimetre or 124 kJ/mol, high spin with 4 single "
            "electrons, log K of 16.0 with EDTA, and 0.23 microseconds for one water. Beside each line stand its question and its chapter.")
def one_passport(c):
    page(c, FULL, 1.98)
    gap, (k, _, d) = GAPS["[Fe(H2O)6]2+"], RATES["Fe2+"]
    assert round(gap) == 10400 and round(gap * KJ) == 124 and d == 6 and unpaired(6) == 4 and f"{1e6 / k:.2f}" == "0.23"
    passport(c, 0.1, 4.25, {"formula": formula("[Fe(H_2O)_6]^{2+}"), "neighbours and shape": "6, octahedron", "oxidation number": "+2", "d electrons": "6",
                           "gap": f"{digits(gap)} cm⁻¹, 124 kJ/mol", "spin": "high, 4 single", "strongest constant": r"$\log K = 16.0$ with EDTA",
                           "one ligand stays": "0.23 µs, a water"}, w=7.15, left=3.25)
    c.text((7.5, 4.55), STRUT + r"\textbf{the question}", pos="right", gap=0)
    c.text((13.35, 4.55), STRUT + r"\textbf{Ch.}", pos="left", gap=0)
    for i, (ask, where) in enumerate(ASKS):
        y = 4.25 - 0.5 * (i + 0.5)
        c.text((7.5, y), STRUT + ask, pos="right", gap=0)
        c.text((13.35, y), STRUT + where, pos="left", gap=0, color="accent")


TITLES = ("Four Colours, One Metal", "What Can Hold", "Count without Missing One", "The Blue Is in the Neighbours", "The Light That Is Left", "Two Irons on a Balance", "A Line With Two Humps",
          "The Order that Charges Get Wrong", "Two Orders That Cross", "One Hand after the Other", "Same Bonds, Another Number", "The Needle Moves Again", "Ink That Gets Darker")
USES = {2: (1,), 3: (2,), 4: (2,), 5: (3, 4), 6: (5,), 7: (6,), 8: (7,), 9: (2,), 10: (9, 7), 11: (10,), 12: (4, 10), 13: (5, 11, 12)}
WAYS = ((8.2, BLUE, "the whole", "book", range(1, 14)), (10.2, MARK, "biology and", "medicine", (1, 2, 9, 10, 11, 12, 13)), (12.4, VIOLET, "colour, minerals", "and magnets", (1, 2, 4, 5, 6, 7, 8, 13)))
PART = {10.2: ((4, "4.1 to 4.3"),), 12.4: ()}


@figure("i2-00-chapter-graph", size=(FULL, 3.1), aspect="auto", kind="map",
        alt="A list of the thirteen chapters with a dot for each one. Lines on the left join a chapter to a later one that leans on it: 2 to 3, 4 and 9; 3 and 4 to 5; then one after the other to 8; 9 to 10 to 11; "
            "4 and 10 to 12; 5, 11 and 12 to 13. Three columns on the right mark three ways: all chapters; biology and medicine with 1, 2, 9 to 13 and a part of 4; colour, minerals and magnets with 1, 2, 4 to 8 and a part of 13.")
def graph(c):
    page(c, FULL, 3.1)
    at = lambda n: 6.72 - 0.525 * (n - 1)
    ink = {2: BLUE, 4: "#0F6868", 5: MARK, 7: VIOLET}
    for n, before in USES.items():
        for u in before:
            a, b, bow = at(u), at(n), 0.17 * (n - u) if n - u > 1 else 0.13
            c.path([(2.05 - bow * math.sin(math.pi * k / 30), (a + b) / 2 + (a - b) / 2 * math.cos(math.pi * k / 30)) for k in range(31)], color=ink.get(u, "muted"), width=1.0)
    for n, name in enumerate(TITLES, 1):
        c.point((2.05, at(n)), color="accent", r=2.0)
        c.text((2.3, at(n)), STRUT + f"{n}  {name}", pos="right", gap=0)
    for x, hue, one, two, path in WAYS:
        c.text((x, 7.6), STRUT + one, size="small", color=hue, gap=0)
        c.text((x, 7.22), STRUT + two, size="small", color=hue, gap=0)
        c.segment((x, at(1)), (x, at(max(path))), color=hue, width=0.8)
        for n in path:
            part = x > 12 and n == 13
            c.circle((x, at(n)), 0.19, fill="white" if part else hue, color=hue, width=1.2)
            c.text((x, at(n)), rf"\textbf{{{n}}}", size="tiny", color=hue if part else "white", gap=0)
    c.circle((10.2, at(4)), 0.19, fill="white", color=MARK, width=1.2)
    c.text((10.2, at(4)), r"\textbf{4}", size="tiny", color=MARK, gap=0)


TEN = (("V", 2), ("V", 3), ("Cr", 2), ("Cr", 3), ("Mn", 2), ("Fe", 2), ("Fe", 3), ("Co", 2), ("Ni", 2), ("Cu", 2))
SAYS = {("V", 2): ("right", 0.17, 0), ("V", 3): ("right", 0.17, 0), ("Cr", 2): ("right", 0.17, 0), ("Cr", 3): ("left", -0.17, 0), ("Mn", 2): ("left", -0.17, 0), ("Fe", 2): ("right", 0.17, 0),
        ("Fe", 3): ("right", 0.17, -0.12), ("Co", 2): ("above", 0, 0.12), ("Ni", 2): ("right", 0.17, 0), ("Cu", 2): ("left", -0.17, 0)}
STEPS = ((1e-9, r"\text{1 ns}"), (1e-6, r"\text{1 µs}"), (1e-3, r"\text{1 ms}"), (1.0, r"\text{1 s}"), (1e3, r"\text{17 min}"), (1e6, r"\text{12 days}"))


@figure("i2-00-gap-and-stay", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Ten ions with six water. To the right the gap from 8,000 to 20,000 per centimetre, upwards the mean stay of one water on a scale with a factor of 1000 for each line. Chromium(III) stands alone at the top with "
            "days. Vanadium(II), vanadium(III) and iron(III) are near milliseconds. Copper(II) is at the bottom, below one nanosecond, straight under vanadium(II). A line joins the two and says 60 million times.")
def gap_and_stay(c):
    page(c, FULL, 3.1)
    f = Frame(c, 1.9, 1.15, 13.1, 7.15, (7000, 20000), (-10.5, 6.6))
    xs = (8000, 10000, 12000, 14000, 16000, 18000, 20000)
    f.axes(xs, [math.log10(t) for t, _ in STEPS], r"gap in cm⁻¹", "one water stays", [rf"\text{{{v:,}}}" for v in xs], [w for _, w in STEPS])
    spot = {}
    for sym, q in TEN:
        k, relation, _ = RATES[f"{sym}{q}+"]
        spot[sym, q] = f.at(GAPS[f"[{sym}(H2O)6]{q}+"], math.log10(1 / k))
        hue = BLUE if q == 2 else MARK
        pos, dx, dy = SAYS[sym, q]
        p = spot[sym, q]
        if relation == ">":
            c.arrow(p, (p[0], p[1] - 0.55), color=hue, width=1.3)
        c.circle(p, 0.11, fill=hue, color="white", width=0.8)
        c.label((p[0] + dx, p[1] + dy), rf"\mathrm{{{sym}^{{{q}+}}}}", pos=pos, gap=0, color=hue)
    a, b = spot["V", 2], spot["Cu", 2]
    times = RATES["Cu2+"][0] / RATES["V2+"][0]
    assert 5.8e7 < times < 6.5e7 and abs(GAPS["[V(H2O)6]2+"] - GAPS["[Cu(H2O)6]2+"]) == 200
    m = (a[0] + b[0]) / 2
    c.arrow((m, b[1] + 1.5), (a[0] - 0.02, a[1] - 0.17), color="muted", width=1.1)
    c.arrow((m, b[1] + 1.5), (b[0] + 0.02, b[1] + 0.17), color="muted", width=1.1)
    c.text((m + 0.25, b[1] + 2.05), STRUT + "60 million times as long,", pos="right", gap=0, halo=True)
    c.text((m + 0.25, b[1] + 1.6), STRUT + "and nearly the same gap", pos="right", gap=0, halo=True)
    x, y = spot["Cr", 2]
    c.text((x + 1.0, y), STRUT + "or less", pos="right", gap=0, color="mutedtext")
    c.text((12.9, 2.55), STRUT + "blue: 2+, brown: 3+", pos="left", gap=0, color="mutedtext")
