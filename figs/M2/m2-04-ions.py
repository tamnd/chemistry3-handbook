"""M2, Chapter 4: radii of ions, the limits of the radius ratio, and what 5000 oxides say. Numbers from data/M2/distances-and-radii."""

import csv
from pathlib import Path

from _m2_04 import *  # noqa: F403
from _m2_04 import FULL, GREY, LARGE, NIGHT, ONE, RIGHT, SMALL, THREE, TWO, W, WRONG, cross, el, even, hook, lines, np, page, panel, panels, tint, words
from chb.figlib import figure
from chb.figlib import physics as pl

HERE = Path(__file__).resolve().parents[2] / "data/M2/distances-and-radii/extract"
RADII = {}
for row in csv.DictReader((HERE / "radii.csv").open()):
    RADII.setdefault(row["ion"], {})[int(row["neighbours"])] = float(row["radius_pm"])
ROWS = {r["solid"]: r for r in csv.DictReader((HERE / "distances.csv").open())}


def fits(name):
    """Measured mean distance, and the sum of the radii with the right numbers of neighbours."""
    r = ROWS[name]
    return float(r["mean_pm"]), RADII[r["metal"]][int(r["neighbours"])] + RADII[r["other"]].get(int(r["back"]), RADII[r["other"]][6])


@figure("m2-04-radius-changes-with-company", size=(FULL, 2.9), kind="graph",
        alt="A graph with the number of neighbours from 4 to 12 to the right and the radius in picometres upwards. Four rising lines: potassium from 137 to 164, sodium from 99 to 139, calcium from 100 at six neighbours to 134 at twelve, and oxide, nearly flat, from 138 to 142.")
def company_line(c):
    page(c, FULL, 2.9)
    f = pl.Frame(c, (3.5, 12.5), (90, 170), box=(1.5, 1.15, W - 2.6, 6.6))
    f.axes(x="", y="", xticks=[4, 6, 8, 10, 12], yticks=[100, 120, 140, 160])
    for ion, col, name, dy in (("K", THREE, r"K$^+$", 0), ("Na", ONE, r"Na$^+$", 0.12), ("Ca", TWO, r"Ca$^{2+}$", -0.14), ("O", "#C30503", r"O$^{2-}$", 0)):
        pts = [(n, r) for n, r in sorted(RADII[ion].items()) if n >= 4]
        c.path([f(*p) for p in pts], color=col, width=1.5)
        for p in pts:
            c.point(f(*p), color=col, r=2.6)
        q = f(*pts[-1])
        words(c, q[0] + 0.25, q[1] + dy, name, col, pos="right")
    words(c, (1.5 + W - 2.6) / 2, 0.3, "number of neighbours")
    words(c, 1.0, 7.05, "radius in pm", pos="right")


SALTS = [("ZnS", "Zn", "S", 4), (r"TiO$_2$", "Ti", "O", 6), ("MgO", "Mg", "O", 6), ("AgI", "Ag", "I", 4), ("NaCl", "Na", "Cl", 6), ("CaO", "Ca", "O", 6),
         (r"CaF$_2$", "Ca", "F", 8), ("KCl", "K", "Cl", 6), ("CsCl", "Cs", "Cl", 8), ("KF", "K", "F", 6)]


def says(q):
    return 3 if q < 0.2247 else 4 if q < 0.4142 else 6 if q < 0.7321 else 8


@figure("m2-04-limits-on-a-line", size=(FULL, 3.3), kind="graph",
        alt="Ten salts in ten rows, each with a dot at its ratio of radii on a line from 0.1 to 1. Upright lines at 0.155, 0.225, 0.414 and 0.732 cut the picture in fields for 3, 4, 6 and 8 neighbours. Seven dots lie in the field of their true number: ZnS, TiO2, MgO, NaCl, CaO, CaF2 and CsCl. Three do not: AgI, KCl and KF.")
def limits(c):
    page(c, FULL, 3.3)
    f = pl.Frame(c, (0.1, 1.0), (0, 10), box=(2.0, 1.2, W - 2.6, 7.3))
    cuts = (0.1, 0.1547, 0.2247, 0.4142, 0.7321, 1.0)
    for a, b, n, col in zip(cuts, cuts[1:], ("", "3", "4", "6", "8"), (GREY, GREY, SMALL, LARGE, "#5B21B6"), strict=False):
        c.polygon([f(a, 0), f(b, 0), f(b, 10), f(a, 10)], fill=tint(col, 0.88), color="white", width=0.3)
        if n:
            words(c, f((a + b) / 2, 0)[0], 7.6, n, col)
        if b < 1:
            c.segment(f(b, 0), f(b, 10), color=col if n else GREY, width=1.0)
            words(c, f(b, 0)[0] + {0.1547: -0.22, 0.2247: 0.22}.get(b, 0), 0.9, f"{b:.3f}")
    good = 0
    for i, (name, m, x, true) in enumerate(SALTS):
        q = RADII[m][6] / RADII[x][6]
        q = min(q, 1 / q)
        y = 9.5 - i
        right = says(q) == true
        good += right
        c.segment(f(0.1, y), f(q, y), color="muted", width=0.5, dash="dotted")
        c.point(f(q, y), color=RIGHT if right else WRONG, r=3.2)
        words(c, 1.85, f(0, y)[1], name, pos="left")
        words(c, W - 1.75, f(0, y)[1], str(true))
        (hook if right else cross)(c, W - 0.95, f(0, y)[1], 0.12, width=1.4)
    assert good == 7
    words(c, W - 1.45, 7.6, "true")
    words(c, 1.85, 7.6, "says", GREY, pos="left")
    words(c, (2.0 + W - 2.6) / 2, 0.3, "smaller radius divided by larger radius, both for six neighbours")


@figure("m2-04-five-thousand-oxides", size=(FULL, 2.6), kind="graph",
        alt="Five bars. Rule 1, the ratio of the radii gives the number of neighbours: 66 percent. Rule 2, each oxygen gets its charge from its neighbours: about 20. Rule 4, ions with a high charge share nothing: 60. Rule 5, few kinds of surroundings: about 70. Rules 2 to 5 at once: 13 percent.")
def oxides(c):
    page(c, FULL, 2.6)
    f = pl.Frame(c, (0, 100), (0, 5), box=(6.4, 0.95, W - 0.6, 6.3))
    f.axes(x="", y="", xticks=[0, 20, 40, 60, 80, 100], yticks=[], over=(0.2, 0))
    rows = [("1", "ratio gives the neighbours", 66, "66", LARGE), ("2", "charges add up at each oxygen", 20, "about 20", LARGE),
            ("4", "high charges keep apart", 60, "60", LARGE), ("5", "few kinds of surroundings", 70, "about 70", LARGE),
            ("2 to 5", "all four at once", 13, "13", WRONG)]
    for i, (rule, what, v, text, col) in enumerate(rows):
        y = 4.5 - i
        c.polygon([f(0, y - 0.3), f(v, y - 0.3), f(v, y + 0.3), f(0, y + 0.3)], fill=tint(col, 0.35), color=col, width=0.7)
        words(c, f(v, y)[0] + 0.15, f(0, y)[1], text, col, pos="right")
        words(c, 6.2, f(0, y)[1], what, pos="left")
        words(c, 0.7, f(0, y)[1], r"\textbf{" + rule + "}", col)
    words(c, f(50, 0)[0], 0.25, "percent that follow the rule")


@figure("m2-04-soft-and-hard-ions", size=(FULL, 2.5), kind="particles",
        alt="Left: a potassium ion and an iodide ion as two round balls that touch, measured 353 picometres, sum of radii 358. Right: a silver ion and an iodide ion, 282 picometres where the sum is 320. The two clouds overlap and the cloud of iodide is drawn out towards silver.")
def soft(c):
    page(c, FULL, 2.5)
    x = panels(c, even(2), 0.1, 5.65, ("potassium iodide", "silver iodide"))
    k = 0.0078
    for i, (m, n) in enumerate((("K", 6), ("Ag", 4))):
        d, s = fits(("potassium iodide", "silver iodide")[i])
        r, big = RADII[m][n] * k, 220 * k
        a = np.array([x[i] - (r + d * k + big) / 2 + r, 3.55])
        b = a + (d * k, 0)
        if i == 0:
            c.circle(b, big, fill=tint(el.colour("I"), 0.55), color=el.colour("I"), width=0.9)
        else:
            t = np.linspace(0, 2 * np.pi, 121)
            pts = [b + big * np.array([np.cos(u) * (1 + 0.24 * max(0, -np.cos(u)) ** 3), np.sin(u) * (1 - 0.05 * np.cos(u) ** 2)]) for u in t]
            c.polygon(pts, fill=tint(el.colour("I"), 0.55), color=el.colour("I"), width=0.9)
        c.circle(a, r, fill=el.colour(m), color=NIGHT, width=0.8, opacity=0.85)
        words(c, *a, ("K$^+$", "Ag$^+$")[i])
        words(c, *(b + (0.25, 0)), "I$^-$")
        y = 1.55
        c.arrow(((a + b) / 2)[0] * np.array([1, 0]) + (0, y), (a[0], y), color=NIGHT, width=0.9)
        c.arrow(((a + b) / 2)[0] * np.array([1, 0]) + (0, y), (b[0], y), color=NIGHT, width=0.9)
        for q in (a, b):
            c.segment((q[0], y - 0.12), (q[0], y + 0.12), color=NIGHT, width=0.9)
        lines(c, x[i], 0.75, (f"measured {d:.0f} pm, sum of radii {s:.0f} pm",), (GREY, WRONG)[i])


NAMES = {"lithium oxide": r"Li$_2$O", "magnesium oxide": "MgO", "calcium oxide": "CaO", "rutile": r"TiO$_2$", "sodium fluoride": "NaF", "potassium fluoride": "KF",
         "fluorite": r"CaF$_2$", "sodium chloride": "NaCl", "potassium chloride": "KCl", "potassium iodide": "KI", "sphalerite": "ZnS", "cadmium sulfide": "CdS",
         "silver bromide": "AgBr", "silver iodide": "AgI", "cadmium iodide": r"CdI$_2$"}


@figure("m2-04-lab-line-of-radii", size=(FULL, 3.4), kind="graph",
        alt="Fifteen points: the sum of the radii to the right, the measured distance upwards, both from 180 to 380 picometres. A slanted line shows where both are equal. Ten points of oxides, fluorides, chlorides and potassium iodide lie close to the line. Zinc sulfide, cadmium sulfide, silver bromide, cadmium iodide and silver iodide lie below it, silver iodide farthest.")
def radii_line(c):
    page(c, FULL, 3.4)
    f = pl.Frame(c, (180, 380), (180, 380), box=(1.6, 1.2, W - 1.0, 7.9))
    f.axes(x="", y="", xticks=[200, 250, 300, 350], yticks=[200, 250, 300, 350])
    c.path([f(180, 180), f(378, 378)], color=GREY, width=1.0, dash="dashed")
    low = 0
    for n, short in NAMES.items():
        d, s = fits(n)
        off = (d - s) / s < -0.03
        low += off
        c.point(f(s, d), color=WRONG if off else LARGE, r=3.0)
        dx, dy, pos = {"rutile": (0.15, -0.2, "right"), "lithium oxide": (-0.15, 0.2, "left"), "sphalerite": (0.0, -0.32, "center"), "calcium oxide": (-0.15, 0.2, "left"),
                       "fluorite": (0.05, 0.42, "center"), "silver bromide": (-0.15, -0.05, "left"), "cadmium sulfide": (0.15, -0.15, "right"),
                       "cadmium iodide": (0.15, -0.1, "right"), "silver iodide": (0.15, -0.1, "right")}.get(n, (-0.15, 0.2, "left"))
        q = f(s, d)
        words(c, q[0] + dx, q[1] + dy, short, WRONG if off else LARGE, pos=pos)
    assert low == 5 and len(NAMES) == 15
    words(c, (1.6 + W - 1) / 2, 0.3, "sum of the radii in pm")
    words(c, 1.0, 8.35, "measured distance in pm", pos="right")
    words(c, f(337, 0)[0], f(0, 341)[1], "equal", GREY, pos="left")


_ = panel
