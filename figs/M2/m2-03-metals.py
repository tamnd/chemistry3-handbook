"""M2, Chapter 3: the stacks of the metals. The cells come from the data set metal-cells, and the densities are computed here from the cells."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _m2_03 import (
    AXIS,
    FIRST,
    GREY,
    LIGHT,
    PLANE,
    SECOND,
    Axes,
    box,
    data,
    page,
    words,
)
from chb.figlib import FULL, figure, tint
from chb.figlib.elements import SYMBOLS
from chb.figlib.ptable import cell

GROUPS = {
    "bcc": "Li Na K V Cr Fe Rb Nb Mo Cs Ba Ta W Ra Eu",
    "hcp": "Be Mg Sc Ti Co Zn Y Zr Tc Ru Cd Lu Hf Re Os Tl Gd Tb Dy Ho Er Tm",
    "ccp": "Al Ca Ni Cu Sr Rh Pd Ag Ir Pt Au Pb Yb Ac Th Es",
    "four": "La Ce Pr Nd Pm Am Cm Bk Cf",
    "nine": "Sm",
    "simple": "Po",
}
assert [len(v.split()) for v in GROUPS.values()] == [15, 22, 16, 9, 1, 1]
FILL = {"bcc": tint(PLANE, 0.62), "hcp": tint(SECOND, 0.5), "ccp": tint(FIRST, 0.45), "four": tint("#6D28D9", 0.55), "nine": tint("#6D28D9", 0.8), "simple": tint(AXIS, 0.6)}
NAME = {"bcc": "body-centred cubic", "hcp": "hexagonal, A B", "ccp": "cubic, A B C", "four": "four layers, A B A C", "nine": "nine layers", "simple": "simple cubic"}

# molar masses in g/mol. The program checks them against the densities that the old collection prints beside its cells.
MASS = {"Mg": 24.305, "Al": 26.982, "Ti": 47.867, "Cr": 51.996, "Fe": 55.845, "Ni": 58.693, "Cu": 63.546, "Zn": 65.38, "Mo": 95.95, "Ru": 101.07, "Rh": 102.906, "Pd": 106.42,
        "Ag": 107.868, "Cd": 112.414, "Hf": 178.49, "Ta": 180.948, "W": 183.84, "Re": 186.207, "Os": 190.23, "Ir": 192.217, "Pt": 195.084, "Au": 196.967, "Pb": 207.2}


def computed(r):
    """The density of balls that touch, in g/cm3, from half the distance of neighbours, the mass and the filled share of the stack."""
    a = float(r["a_pm"]) * 1e-10
    v = {"fcc": a ** 3 / 4, "bcc": a ** 3 / 2}[r["stack"]] if r["stack"] != "hcp" else math.sqrt(3) / 4 * a ** 2 * float(r["c_pm"]) * 1e-10
    d = MASS[r["symbol"]] / (6.02214076e23 * v)                  # the share and the volume of the ball cancel to the volume for one atom
    if r["density_circular"]:
        off = abs(d / float(r["density_circular"]) - 1)
        assert off < (0.0065 if r["symbol"] in ("Ru", "Ir") else 0.003), (r["symbol"], off)
    return d


@figure("m2-03-metals-in-the-table", size=(FULL, 3.1), kind="periodic-table",
        alt="The periodic table with the stacks of the metals as colours. Body-centred cubic metals fill the first group and the groups 5 and 6. Hexagonal metals stand in the groups 3, 4, 7 and 8 and in the row of "
            "the lanthanides. Cubic close-packed metals stand in the groups 9 to 11. Aluminium, lead, calcium and strontium are cubic close-packed too.")
def table(c):
    page(c, FULL, 3.1)
    kind = {s: k for k, v in GROUPS.items() for s in v.split()}
    S = 0.715
    for s in SYMBOLS:
        x, y = cell(s)
        x, y, h = S * (x - 0.42), 7.82 + S * (y + 0.5), S / 2 - 0.02
        k = kind.get(s)
        box(c, x - h, y - h, 2 * h, 2 * h, FILL[k] if k else "#FFFFFF", s if k else "", edge="ink" if k else LIGHT, size="footnotesize")
    for i, k in enumerate(GROUPS):
        x, y = 0.25 + 4.5 * (i % 3), 0.72 - 0.5 * (i // 3)
        box(c, x, y - 0.17, 0.4, 0.34, FILL[k])
        words(c, x + 0.52, y, NAME[k], pos="right", gap=0, size="small")


@figure("m2-03-axis-ratio-of-metals", size=(FULL, 2.45), kind="graph",
        alt="Eight points in a row, one for each hexagonal metal, with the ratio c over a upwards. Cadmium at 1.886 and zinc at 1.856 stand high above a dashed line at 1.633. Magnesium at 1.623 lies close "
            "below the line, and rhenium, titanium, ruthenium, hafnium and osmium lie between 1.58 and 1.62.")
def ratio(c):
    page(c, FULL, 2.45)
    rows = sorted(((float(r["c_pm"]) / float(r["a_pm"]), r["symbol"]) for r in data("metal-cells", "cells") if r["stack"] == "hcp"), reverse=True)
    assert [s for _, s in rows] == ["Cd", "Zn", "Mg", "Re", "Ti", "Ru", "Hf", "Os"]
    ax = Axes(c, (1.7, 0.85, 11.0, 5.9), (0.4, 8.6), (1.53, 1.9))
    ax.ticks(ys=(1.55, 1.6, 1.65, 1.7, 1.75, 1.8, 1.85, 1.9), form="{:.2f}")
    hard = math.sqrt(8 / 3)
    c.segment(ax(0.4, hard), ax(8.6, hard), color=AXIS, width=1.2, dash="dashed")
    words(c, 11.15, ax(1, hard)[1], ["hard balls", "1.633"], pos="right", gap=0, colour=AXIS, size="small")
    for i, (v, s) in enumerate(rows, 1):
        x, y = ax(i, v)
        c.segment((x, ax(i, hard)[1]), (x, y), color=GREY, width=0.8)
        c.circle((x, y), 0.11, fill=SECOND, color="ink", width=0.6)
        words(c, x, y + (0.32 if v > hard else -0.32), f"{v:.3f}", size="small")
        words(c, x, 0.52, s)
    c.label((0.45, 3.4), "c/a", pos="center")


@figure("m2-03-radius-to-density", size=(FULL, 3.5), kind="graph",
        alt="A plot with logarithmic axes from 1.5 to 25 grams per cubic centimetre: computed density to the right, density of a table upwards. Twenty-three points lie on the diagonal line, from magnesium "
            "and aluminium at the lower left to osmium and iridium at the upper right.")
def density(c):
    page(c, FULL, 3.5)
    rows = [(r["symbol"], r["stack"], computed(r), float(r["density_table"])) for r in data("metal-cells", "cells")]
    assert len(rows) == 23
    off = {r[0]: abs(r[2] / r[3] - 1) for r in rows}
    assert max(off, key=off.get) == "Ti" and off["Ti"] < 0.01
    lo, hi = 1.4, 27
    ax = Axes(c, (1.7, 1.15, 9.3, 8.2), (lo, hi), (lo, hi), log=True)
    ax.ticks(xs=(2, 5, 10, 20), ys=(2, 5, 10, 20))
    c.segment(ax(lo, lo), ax(hi, hi), color=GREY, width=1.0)
    high = {-1: 0.0, 1: 0.0}                                      # the height of the last name on the left and on the right
    for k, (s, stack, x, y) in enumerate(sorted(rows, key=lambda r: r[2])):
        p = ax(x, y)
        way = 1 if k % 2 == 0 else -1
        up = max(high[way] + 0.36, p[1] - 0.3 * way)
        high[way] = up
        end = (up - 1.15) / (8.2 - 1.15) * (9.3 - 1.7) + 1.7 + 0.55 * way      # beside the line, at the height of the name
        c.segment(p, (end, up), color=GREY, width=0.4)
        c.circle(p, 0.1, fill={"hcp": FILL["hcp"], "fcc": FILL["ccp"], "bcc": FILL["bcc"]}[stack], color="ink", width=0.6)
        words(c, end + 0.05 * way, up, s, pos="right" if way == 1 else "left", gap=0, size="footnotesize")
    words(c, 5.5, 0.35, "density from distance, mass and pattern, in g/cm³")
    words(c, 1.85, 8.55, "density in the table, in g/cm³", pos="right", gap=0)
    for i, k in enumerate(("hcp", "ccp", "bcc")):
        c.circle((9.9, 3.2 - 0.6 * i), 0.1, fill=FILL[k], color="ink", width=0.6)
        words(c, 10.1, 3.2 - 0.6 * i, NAME[k], pos="right", gap=0, size="small")


@figure("m2-03-check-which-metal", size=(FULL, 1.5), kind="drawing",
        alt="Three cards with numbers. First: edge 404.94 pm, 26.98 grams per mole, 2.70 grams per cubic centimetre. Second: 330.58 pm, 180.95 grams per mole, 16.65 grams per cubic centimetre. Third: 334.5 pm, 209 grams per mole, "
            "9.27 grams per cubic centimetre. Below each stands: balls in the cell, with a question mark.")
def which(c):
    page(c, FULL, 1.5)
    for k, (name, a, m, d, n) in enumerate((("first", "404.94", "26.98", "2.70", 4), ("second", "330.58", "180.95", "16.65", 2), ("third", "334.5", "209", "9.27", 1))):
        assert round(float(d) * (float(a) * 1e-10) ** 3 * 6.02214076e23 / float(m), 1) == n
        x = 0.1 + 4.5 * k
        c.rounded_rect(x, 0.15, x + 4.2, 3.65, 0.12, color=GREY, width=0.8, fill="#FBF8F1")
        words(c, x + 2.1, 3.2, name)
        for i, (t, v) in enumerate((("edge", f"{a} pm"), ("molar mass", f"{m} g/mol"), ("density", f"{d} g/cm³"), ("balls in the cell", "?"))):
            words(c, x + 0.25, 2.6 - 0.6 * i, t, pos="right", gap=0, colour="mutedtext")
            words(c, x + 4.0, 2.6 - 0.6 * i, v, pos="left", gap=0)
