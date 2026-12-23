"""I1, Chapter 1, Section 5: the first members, room, double bonds, 24 forecasts, and astatine."""

import math

from chb.figlib import FULL, figure, models, molecules

from _i1_01 import MARK, PRICE, RADIUS, ROWS, SERIES, WRONG, Graph, balls, box, ce, mark, page, rect, say, words

COLOURS = "real"   # the element colours stay the same in the dark mode

SINGLE = {"N": 158, "O": 144, "F": 158, "P": 200, "S": 266, "Cl": 243}      # kJ/mol, wagman1968


@figure("i1-01-first-members-are-odd", size=(FULL, 2.9), kind="drawing",
        alt="Two bands with three columns. Upper band, row 2: nitrogen, N2, a gas, at most NF3, single bond 158; oxygen, O2, a gas, OF2, 144; fluorine, F2, a gas, one "
            "atom F, 158. Lower band, row 3: phosphorus, P4, a solid, PF5, 200; sulfur, S8, a solid, SF6, 266; chlorine, Cl2, a gas, ClF5, 243.")
def odd(c):
    page(c, FULL, 2.9)
    rows = ((2, (("N", "N2", "gas", "NF3"), ("O", "O2", "gas", "OF2"), ("F", "F2", "gas", "F2"))),
            (3, (("P", "P4", "solid", "PF5"), ("S", "S8", "solid", "SF6"), ("Cl", "Cl2", "gas", "ClF5"))))
    for n, (row, line) in enumerate(rows):
        top = 7.25 - 3.65 * n
        box(c, 0.05, top - 3.45, 13.4, top, fill="#F9E3C2" if n == 0 else "#F4F6F8")
        for j, what in enumerate(("the element", "most fluorine", "single bond")):
            words(c, 0.25, top - 1.15 - 0.78 * j, what, pos="right", color="mutedtext")
        words(c, 0.25, top - 0.42, f"row {row}", pos="right", color="mutedtext")
        for i, (s, itself, state, fluoride) in enumerate(line):
            x = 3.2 + 3.45 * i
            c.label((x, top - 0.42), rf"\mathbf{{{s}}}", pos="right", gap=0, size="large")
            c.label((x, top - 1.15), ce(itself) + rf"\text{{, a {state}}}", pos="right", gap=0)
            c.label((x, top - 1.93), ce(fluoride), pos="right", gap=0)
            y = top - 2.71
            rect(c, x, y - 0.2, x + 0.0085 * SINGLE[s], y + 0.2, fill="#8FB6D6", width=0.8)
            words(c, x + 0.0085 * SINGLE[s] + 0.12, y, str(SINGLE[s]), pos="right")


@figure("i1-01-more-room-around", size=(0.95 * FULL, 2.5), kind="molecule-3d",
        alt="Two groups of balls at one scale. Left, a small carbon atom with four fluorine atoms that nearly touch each other. Right, a larger silicon atom with six fluorine "
            "atoms around it.")
def room(c):
    page(c, 0.95 * FULL, 2.5)
    k, f = 0.0125, RADIUS["F"]
    a, b = RADIUS["C"] + f, RADIUS["Si"] + f
    t = a / math.sqrt(3)
    four = [((t * x, t * y, t * z), "F", f) for x, y, z in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))]
    six = [(tuple(b * v for v in p), "F", f) for p in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
    balls(c, (3.1, 3.35), k, [((0, 0, 0), "C", RADIUS["C"]), *four], turn=14, tilt=12)
    balls(c, (9.4, 3.35), k, [((0, 0, 0), "Si", RADIUS["Si"]), *six], turn=28, tilt=20)
    c.label((3.1, 0.35), ce("CF4"), pos="center", gap=0)
    c.label((9.4, 0.35), ce("SiF6^2-"), pos="center", gap=0)


@figure("i1-01-first-member-3d", size=(0.9 * FULL, 2.2), kind="molecule-3d",
        alt="Models of two molecules at one scale. Tetrafluoromethane has a dark carbon atom with four fluorine atoms at the corners of a tetrahedron. Sulfur hexafluoride has a "
            "yellow sulfur atom with six, one at each corner of an octahedron.")
def both_models(c):
    page(c, 0.9 * FULL, 2.2)
    models.molecule(c, molecules.structure("structures/tetrafluoromethane.yaml"), turn=20, tilt=12, scale=0.95, at=(3.0, 3.1))
    models.molecule(c, molecules.structure("structures/sulfur-hexafluoride.yaml"), turn=28, tilt=18, scale=0.95, at=(8.9, 3.1))
    c.label((3.0, 0.35), ce("CF4"), pos="center", gap=0)
    c.label((8.9, 0.35), ce("SF6"), pos="center", gap=0)


@figure("i1-01-double-bond-pays-early", size=(0.95 * FULL, 2.7), kind="graph",
        alt="Four pairs of bars in kJ/mol. Nitrogen: one triple bond 945, three single bonds 474. Phosphorus: 485 against 600. Oxygen: one double bond 498, two single bonds "
            "288. Sulfur: 429 against 532. In row 2 the multiple bond is the taller bar, in row 3 the single bonds are.")
def pays(c):
    page(c, 0.95 * FULL, 2.7)
    k, low = 0.0049, 1.0
    c.segment((0.1, low), (12.7, low), width=0.8)
    for i, (s, n, much, one, name) in enumerate((("N", 3, 945, 474, "#"), ("P", 3, 485, 600, "#"), ("O", 2, 498, 288, "="), ("S", 2, 429, 532, "="))):
        x = 0.25 + 3.2 * i
        assert n * SINGLE[s] == one
        for j, (v, sign) in enumerate(((much, ce(f"{s}{name}{s}")), (one, rf"{n}\,\times\," + ce(f"{s}-{s}")))):
            u = x + 1.42 * j
            rect(c, u, low, u + 1.2, low + k * v, fill=("#8FB6D6", "#F0CF7A")[j], width=0.9)
            c.label((u + 0.6, low + k * v), str(v), pos="above", gap=4, color="ink")
            c.label((u + 0.6 + (0.1 if j else 0), low - 0.38), sign, pos="center", gap=0, size="footnotesize")


def forecasts():
    """(row, symbol, forecast, measured) for the 24 elements that have a neighbour above and below in the main groups."""
    out = []
    for row in range(2, 6):
        for i, s in enumerate(ROWS[row].split()):
            a, b = ROWS[row - 1].split()[i], ROWS[row + 1].split()[i]
            if row > 2 and "." not in (a, b):
                out.append((row, s, (PRICE[a][0] + PRICE[b][0]) / 2, PRICE[s][0]))
    return out


@figure("i1-01-guess-and-measure", size=(0.9 * FULL, 3.5), kind="graph",
        alt="Forecast against measured price of the first electron, 400 to 1700 kJ/mol, with a line where both are equal and a band of 5 percent. 15 of 24 points lie in the "
            "band. Seven of the nine misses are orange triangles, row 3: aluminium to argon lie above the band, sodium a little below. Potassium and calcium lie above.")
def guess(c):
    page(c, 0.9 * FULL, 3.5)
    g = Graph(c, 1.4, 1.15, 9.9, 8.1, (350, 1800), (350, 1800))
    g.frame(xs=range(400, 1801, 200), ys=range(400, 1801, 200), xname="measured, kJ/mol", yname="forecast, kJ/mol")
    c.polygon([g.p(350, 350), g.p(350, 367.5), g.p(1800 / 1.05, 1800), g.p(1800, 1800), g.p(1800, 1710), g.p(368.4, 350)], fill="#DCEBEB", color="#DCEBEB", width=0.2)
    g.line([(350, 350), (1800, 1800)], color=MARK, width=1.0)
    rows = forecasts()
    hits = sum(abs(a - b) <= 0.05 * b for _, _, a, b in rows)
    assert len(rows) == 24 and hits == 15, (len(rows), hits)
    for row, s, a, b in rows:
        x, y = g.dot(b, a, SERIES[1] if row == 3 else SERIES[0], r=0.085, shape="triangle" if row == 3 else "disc")
        if abs(a - b) > 0.05 * b:
            c.label((x, y), rf"\mathrm{{{s}}}", pos={"S": "right", "Ca": "right", "Na": "below right"}.get(s, "above left"), gap=4)
    for y, colour, shape, name in ((3.1, SERIES[1], "triangle", "row 3"), (2.45, SERIES[0], "disc", "rows 4, 5")):
        mark(c, 7.3, y, colour, 0.085, shape)
        words(c, 7.55, y, name, pos="right")


@figure("i1-01-data-astatine", size=(0.9 * FULL, 2.6), kind="graph",
        alt="First ionization energies of F, Cl, Br and I against the row. A dashed line through bromine and iodine reaches 877 kJ/mol in row 6. A bar from 875 to 951 shows the window, "
            "and the measured point 899 lies inside it.")
def astatine(c):
    page(c, 0.9 * FULL, 2.6)
    g = Graph(c, 1.4, 1.1, 10.4, 5.85, (1.7, 6.5), (750, 1750))
    g.frame(xs=range(2, 7), ys=range(800, 1701, 200), xname="row", yname="kJ/mol")
    pts = [(2 + i, PRICE[s][0]) for i, s in enumerate(("F", "Cl", "Br", "I"))]
    end = 2 * PRICE["I"][0] - PRICE["Br"][0]
    low, high = PRICE["I"][0] + PRICE["Rn"][0] - PRICE["Xe"][0], PRICE["I"][0] + PRICE["Po"][0] - PRICE["Te"][0]
    say(end, 877), say(low, 875), say(high, 951)
    x, y0 = g.p(6, low)
    _, y1 = g.p(6, high)
    rect(c, x - 0.22, y0, x + 0.22, y1, fill="#F9E3C2", color=SERIES[1], width=1.0)
    g.line(pts, color=SERIES[0], width=1.8)
    g.line([(4, PRICE["Br"][0]), (6, end)], color="#6B7280", dash="dashed", width=1.3)
    for (u, v), s in zip(pts, ("F", "Cl", "Br", "I"), strict=True):
        c.label(g.dot(u, v, SERIES[0]), rf"\mathrm{{{s}}}", pos="above right", gap=5)
    p = g.dot(6, PRICE["At"][0], WRONG, r=0.1, shape="diamond")
    c.label((p[0] + 0.25, p[1]), r"\mathrm{At}\ \ " + say(PRICE["At"][0], 899), pos="right", gap=3, color=WRONG)
    words(c, x - 0.35, y0 - 0.33, "window 875 to 951", color=SERIES[1])
