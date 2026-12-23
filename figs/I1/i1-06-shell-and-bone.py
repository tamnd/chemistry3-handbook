"""I1, Chapter 6, Section 4: a bone in three steps, one box of apatite, tooth and pH, fluoride in the channel, calcium in a cell and a table with gaps."""

import itertools

from _i1_06 import (CATION, DOWN, FULL, HYD, MARK, NARROW, PUSH, STRUT, WATER, card, frame, math, np, page, phosphate, step, tint, words)

from chb.figlib import figure

CA, PO4, OH, FLUORIDE = CATION["Ca"], "#B45309", "#8FA8EE", "#5CB377"
A, C = 9.4166, 6.8745                                                                 # angstroms, cod9001233, P 63/m
CORNERS = ((0, 0), (1, 0), (1, 1), (0, 1))


def orbit(x, y, z):
    """All places in one cell that the symmetry of the crystal makes from one."""
    six = [(x, y, z), (-y, x - y, z), (y - x, -x, z), (-x, -y, z + 0.5), (y, y - x, z + 0.5), (x - y, x, z + 0.5)]
    out = []
    for q in six + [tuple(-u for u in p) for p in six]:
        q = tuple(0.0 if u % 1 > 0.9995 else u % 1 for u in q)
        if not any(all(min(abs(u - v), 1 - abs(u - v)) < 2e-3 for u, v in zip(q, o, strict=True)) for o in out):
            out.append(q)
    return out


place = lambda q: (A * (q[0] - q[1] / 2), A * q[1] * math.sqrt(3) / 2, C * q[2])
gap = lambda p, q: math.dist(place(p), place(q))
around = lambda qs: [(q[0] + i, q[1] + j, q[2] + k) for q in qs for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1)]
COLUMN, TRIANGLE = orbit(2 / 3, 1 / 3, 0.00144), orbit(-0.00657, 0.24706, 0.25)
PHOSPHORUS = orbit(0.3686, 0.39866, 0.25)
OXYGEN = [q for p in ((0.485, 0.3289, 0.25), (0.4649, 0.5871, 0.25), (0.258, 0.3435, 0.0703)) for q in orbit(*p)]
assert (len(COLUMN), len(TRIANGLE), len(PHOSPHORUS), len(OXYGEN)) == (4, 6, 6, 24)
MASS = 10 * 40.078 + 6 * 94.971 + 2 * 17.007
assert round(MASS, 1) == 1004.6


def apatite(ph):
    """Calcium in mmol/L over hydroxyapatite in pure water at 37 °C, K = 2.35e-59 (mcdowell1977), calcium and phosphate as 5 to 3."""
    h, k1, k2, k3 = 10**-ph, 10**-2.15, 10**-7.20, 10**-12.35
    share = k1 * k2 * k3 / (h**3 + k1 * h * h + k1 * k2 * h + k1 * k2 * k3)
    return 1e3 * (2.35e-59 * (5 / 3) ** 3 * h / (2.4e-14 * share**3)) ** 0.125


def calcite(ph):
    """The same over calcite in open air at 25 °C, with 4.2e-4 bar of carbon dioxide."""
    return 1e3 * 5.0e-9 * 10 ** (-2 * ph) / (10**-1.47 * 4.2e-4 * 10**-6.35 * 10**-10.33)


assert round(apatite(7.4), 4) == 0.0294 and round(calcite(7.4), 1) == 26.7


@figure("i1-06-bone-in-three-scales", size=(FULL, 2.7), kind="drawing",
        alt="Three pictures joined by lines. First a whole long bone. Then long wavy fibres of protein with small flat plates of mineral between them. Then a lattice of calcium "
            "ions, phosphate ions and hydroxide ions in one plate.")
def scales(c):
    page(c, FULL, 2.7)
    t = [(1.0, 1.35), (0.72, 1.75), (0.95, 2.15), (1.35, 2.45), (1.42, 3.4), (1.35, 4.5), (0.9, 4.9), (0.75, 5.4), (1.15, 5.85), (1.62, 5.65), (2.05, 5.85), (2.5, 5.45), (2.35, 4.95),
         (1.95, 4.5), (1.9, 3.4), (1.98, 2.45), (2.4, 2.15), (2.6, 1.75), (2.3, 1.35), (1.65, 1.6)]
    t = t[4:] + t[:5]
    c.path(t, closed=True, smooth=True, fill="#F3EAD3", width=1.2)
    c.text((1.65, 0.6), STRUT + "a bone", size="footnotesize")
    c.circle((1.75, 3.5), 0.2, color=MARK, width=1.1)
    boxes = ((3.7, 7.9), (9.1, 13.3))
    c.segment((1.8, 3.69), (3.7, 6.2), color=MARK, width=0.7)
    c.segment((1.8, 3.31), (3.7, 1.3), color=MARK, width=0.7)
    for x0, x1 in boxes:
        card(c, x0, 1.2, x1, 6.3, fill="#FFFFFF", color=MARK, width=1.0)
    for i in range(5):
        y = 1.75 + 1.0 * i
        c.path([(3.85 + 0.2 * j, y + 0.09 * math.sin(0.9 * j + i)) for j in range(20)], color="#D98B6A", width=4.5)
    for i in range(4):
        for j in range(3):
            x, y = 4.25 + 1.25 * j + 0.35 * (i % 2), 2.25 + 1.0 * i
            c.polygon([(x - 0.35, y - 0.14), (x + 0.3, y - 0.14), (x + 0.42, y + 0.14), (x - 0.23, y + 0.14)], fill="#DCE8F2", width=0.8)
    c.text((5.8, 0.6), STRUT + "fibres of protein, plates of mineral", size="footnotesize")
    c.circle((7.2, 4.25), 0.2, color=MARK, width=1.1)
    c.segment((7.25, 4.44), (9.1, 6.2), color=MARK, width=0.7)
    c.segment((7.25, 4.06), (9.1, 1.3), color=MARK, width=0.7)
    for i, j in itertools.product(range(4), range(5)):
        x, y = 9.7 + 1.0 * i, 1.75 + 1.0 * j
        if (i + j) % 2:
            phosphate(c, x, y, 0.3, 20 + 35 * ((2 * i + j) % 3))
        elif (i, j) in ((0, 2), (3, 1)):
            c.circle((x, y), 0.27, fill=OH, width=0.8)
        else:
            c.circle((x, y), 0.3, fill=tint(CA, 0.25), width=0.8)
    c.text((11.2, 0.6), STRUT + "ions in one plate", size="footnotesize")


@figure("i1-06-apatite-3d", size=(FULL, 2.75), kind="crystal",
        alt="One box of hydroxyapatite from above, a rhombus with an edge of 941.7 pm. At each corner a channel with hydroxide ions, and around it two triangles of calcium ions, one "
            "turned against the other. More calcium ions and six phosphate groups lie between. Beside it the count: ten calcium, six phosphate, two hydroxide.")
def box(c):
    page(c, FULL, 2.75)
    s = 0.5
    at = lambda q: (3.8 + s * place(q)[0], 1.45 + s * place(q)[1])
    inside = lambda q: all(-0.02 <= u <= 1.02 for u in q)
    c.path([at((*q, 0)) for q in CORNERS], closed=True, color="ink", width=1.0)
    oxygen = around(OXYGEN)
    for q in sorted(around(PHOSPHORUS), key=lambda q: q[2]):
        if inside(q):
            near = [r for r in oxygen if gap(q, r) < 1.7]
            assert len(near) == 4
            for r in near:
                c.segment(at(q), at(r), color=PO4, width=1.8)
            for r in near:
                c.circle(at(r), 0.12, n=30, fill="#F3E3CF", color=PO4, width=0.8)
            c.circle(at(q), 0.15, n=30, fill=PO4, color="ink", width=0.6)
    for q in COLUMN:
        if q[2] < 0.4 or q[2] > 0.6:                                                    # two columns, the ions of each one behind the other
            c.circle(at(q), 0.21, n=40, fill=tint(CA, 0.25), width=0.8)
    rings = around(TRIANGLE)
    for x, y in CORNERS:
        for z in (0.25, 0.75):
            three = [q for q in rings if abs(q[2] - z) < 1e-6 and gap((q[0], q[1], 0), (x, y, 0)) < 2.6]
            assert len(three) == 3
            c.path([at(q) for q in three], closed=True, color=CA, width=1.0, dash="solid" if z > 0.5 else "dashed")
            for q in three:
                c.circle(at(q), 0.21, n=40, fill=tint(CA, 0.25), width=0.8)
        c.circle(at((x, y, 0)), 0.22, n=40, fill=OH, width=0.8)
    c.text((10.1, 6.4), STRUT + "inside one box", pos="right", gap=0, size="footnotesize", color="muted")
    for i, (n, f, colour) in enumerate(((10, r"Ca^{2+}", tint(CA, 0.25)), (6, r"PO_4^{3-}", PO4), (2, "OH^-", OH))):
        y = 5.55 - 0.85 * i
        c.circle((10.4, y), 0.22, n=40, fill=colour, width=0.8)
        c.label((11.4, y), str(n), pos="left", gap=0, size="large")
        c.label((11.65, y), rf"\mathrm{{{f}}}", pos="right", gap=0)
    c.text((10.1, 3.0), STRUT + "each side 941.7 pm", pos="right", gap=0, size="footnotesize")
    words(c, 10.1, 2.25, ("The channel goes", "straight to the back,", "with the hydroxide", "ions one behind", "the other."), color="muted")


@figure("i1-06-tooth-and-ph", size=(FULL, 3.1), kind="graph",
        alt="Calcium in the water on a scale of powers of ten over the pH from 4 to 8.3. The line of apatite falls from 19.5 mmol/L at pH 4 to 0.06 at pH 7 and 0.01 at pH 8. The line of "
            "calcite in open air is steeper and lies far higher: 168 at pH 7 and 1.7 at pH 8. Two measured points lie close to the line of apatite.")
def tooth(c):
    page(c, FULL, 3.1)
    X, Y = frame(c, 1.35, 1.35, 10.6, 7.2, (3.8, 8.5), (-2.4, 3), (4, 5, 6, 7, 8), (-2, -1, 0, 1, 2, 3), xname="pH", yname="calcium in the water (mmol/L)",
                 yl=["0.01", "0.1", "1", "10", "100", "1000"])
    for f, a, b, colour in ((apatite, 4, 8.3, MARK), (calcite, 6.65, 8.3, PUSH)):
        c.path([(X(p), Y(math.log10(f(p)))) for p in np.linspace(a, b, 60)], color=colour, width=2.4)
    for p, v in ((5.411, 0.718), (4.365, 7.72)):
        c.circle((X(p), Y(math.log10(v))), 0.11, n=30, fill="white", color="ink", width=1.4)
    c.segment((X(7.4), Y(-2.4)), (X(7.4), Y(math.log10(calcite(7.4)))), color="muted", width=0.8, dash="dashed")
    for f, name, pos in ((calcite, "26.7", "right"), (apatite, "0.029", "above right")):
        q = (X(7.4), Y(math.log10(f(7.4))))
        c.circle(q, 0.08, n=24, fill="ink", color=None)
        c.label(q, name, pos=pos, gap=6, size="footnotesize")
    c.label((X(5.9), Y(math.log10(apatite(5.9)))), r"\text{apatite, a tooth}", pos="above right", gap=5, color=MARK)
    c.label((X(6.7), Y(math.log10(calcite(6.7)))), r"\text{calcite, a shell}", pos="left", gap=8, color=PUSH)
    c.label((X(7.4), Y(-2.4)), "7.4", pos="below", gap=3, size="footnotesize", color="muted")
    c.circle((10.95, 6.9), 0.11, n=30, fill="white", color="ink", width=1.4)
    c.text((11.2, 6.9), STRUT + "measured", pos="right", gap=0, size="footnotesize")
    words(c, 10.85, 6.2, ("to the left: more", "acid in the water"), color="muted")


@figure("i1-06-fluoride-in-the-channel", size=(FULL, 2.7), kind="energy-profile",
        alt="Left a step of 62.9 kJ/mol down from hydroxyapatite and fluoride in water to fluorapatite and hydroxide in water. Right two triangles of calcium ions: the fluoride ion lies in "
            "the plane of the first, and the hydroxide ion stands beside the plane of the second, with its hydrogen pointing away.")
def fluoride(c):
    page(c, FULL, 2.7)
    k, top = 0.055, 5.0
    low = top - k * 62.9
    c.segment((0.2, top), (3.6, top), width=1.8)
    c.segment((2.6, low), (6.4, low), width=1.8)
    c.label((0.2, top + 0.85), r"\mathrm{Ca_{10}(PO_4)_6(OH)_2(s)}", pos="right", gap=0, size="footnotesize")
    c.label((0.2, top + 0.35), r"\mathrm{+\ 2\,F^-(aq)}", pos="right", gap=0, size="footnotesize")
    c.label((2.6, low - 0.35), r"\mathrm{Ca_{10}(PO_4)_6F_2(s)}", pos="right", gap=0, size="footnotesize")
    c.label((2.6, low - 0.85), r"\mathrm{+\ 2\,OH^-(aq)}", pos="right", gap=0, size="footnotesize")
    step(c, 3.1, top, low, r"\Delta G = -62.9", width=3, size="")
    c.text((4.1, low + 0.95), STRUT + "in kJ/mol", size="footnotesize", color="muted", pos="right", gap=0)
    for x, name, colour, up in ((8.25, "fluoride", FLUORIDE, 0), (11.6, "hydroxide", OH, 1)):
        y = 3.3
        pts = [(x - 1.2, y - 0.25), (x + 1.2, y - 0.25), (x + 0.1, y + 0.62)]
        c.segment((x, 1.35), (x, 5.75), color="muted", width=0.8, dash="dashed")
        c.path(pts, closed=True, color=CA, width=1.2, fill=tint(CA, 0.85))
        c.circle(pts[2], 0.3, n=48, fill=tint(CA, 0.4), width=0.8)
        y0 = y + 0.04
        if up:
            c.segment((x, y0 - 0.55), (x, y0 - 1.2), width=2)
            c.circle((x, y0 - 0.55), 0.36, n=48, fill=OH, width=0.9)
            c.circle((x, y0 - 1.2), 0.2, n=36, fill=HYD, width=0.9)
            c.label((x, y0 - 0.55), r"\mathrm{O}", pos="center", size="footnotesize")
            c.label((x, y0 - 1.2), r"\mathrm{H}", pos="center", size="scriptsize", tick=True)
        else:
            c.circle((x, y0), 0.36, n=48, fill=FLUORIDE, width=0.9)
            c.label((x, y0), r"\mathrm{F^-}", pos="center", size="footnotesize")
        for p in pts[:2]:
            c.circle(p, 0.34, n=48, fill=tint(CA, 0.25), width=0.8)
        c.label((pts[1][0], pts[1][1] - 0.35), r"\mathrm{Ca^{2+}}", pos="below", gap=2, size="footnotesize")
        c.text((x, 0.9), STRUT + name)
        c.text((x, 0.45), STRUT + ("beside the plane" if up else "in the plane"), size="footnotesize", color=MARK)
    c.text((9.95, 6.3), STRUT + "dashed: the middle of the channel", size="footnotesize", color="muted")


@figure("i1-06-calcium-in-a-cell", size=(FULL, 2.7), kind="mechanism",
        alt="A wall with the outside above it and the inside of a cell below. Many calcium ions outside, and two inside. A pump pushes a calcium ion out against the crowd and takes energy. "
            "A closed gate beside it, and an open gate through which many calcium ions stream in.")
def cell(c):
    page(c, FULL, 2.7)
    c.polygon([(0.1, 0.1), (13.45, 0.1), (13.45, 6.7), (0.1, 6.7)], fill="#EAF3FA", color=None)
    a, b = 2.6, 3.4
    c.polygon([(0.1, 0.1), (13.45, 0.1), (13.45, a), (0.1, a)], fill="#FFF6E5", color=None)
    c.polygon([(0.1, a), (13.45, a), (13.45, b), (0.1, b)], fill="#E9D7A8", color="muted", width=0.9)
    dot = lambda x, y, r=0.13: c.circle((x, y), r, n=24, fill=CA, color="ink", width=0.6)
    for i in range(23):
        for j in range(4):
            x, y = 0.6 + 0.55 * i + 0.08 * ((i * 7 + j * 5) % 3), 4.35 + 0.5 * j + 0.12 * ((i * 3 + j) % 3)
            if not (j == 3 and x < 6.4) and not (j == 0 and any(abs(x - u) < 0.75 for u in (2.6, 10.6))):
                dot(x, y)
    for p in ((8.6, 1.25), (0.8, 1.9)):
        dot(*p)
    c.rounded_rect(1.95, a - 0.3, 3.25, b + 0.3, 0.25, fill="#9CC5A1", width=1.0)
    c.arrow((2.6, a - 1.0), (2.6, b + 0.9), width=3, color=DOWN)
    words(c, 3.45, 2.15, ("pump,", "takes energy"))
    for x, open_ in ((7.0, 0), (10.6, 1)):
        w = 0.42 if open_ else 0.06
        c.rounded_rect(x - 0.55 - w, a - 0.2, x - w, b + 0.2, 0.15, fill="#C9B6E4", width=1.0)
        c.rounded_rect(x + w, a - 0.2, x + 0.55 + w, b + 0.2, 0.15, fill="#C9B6E4", width=1.0)
        if open_:
            c.arrow((x, b + 0.75), (x, a - 1.15), width=3, color=PUSH)
            for u, v in ((x - 0.24, 2.95), (x + 0.25, 3.3), (x + 0.3, 2.2), (x - 0.35, 1.7), (x + 0.6, 1.6)):
                dot(u, v)
    c.text((7.0, 1.95), STRUT + "gate, closed", size="footnotesize")
    c.text((10.6, 1.0), STRUT + "gate, open", size="footnotesize")
    c.rounded_rect(0.3, 5.75, 6.15, 6.5, 0.1, fill="white", color="muted", width=0.7)
    c.label((0.45, 6.12), r"\text{outside: about }1.2\times 10^{-3}\ \text{mol/L}", pos="right", gap=0, size="footnotesize")
    c.label((0.45, 0.55), r"\text{inside, at rest: about }10^{-7}\ \text{mol/L}", pos="right", gap=0, size="footnotesize")


@figure("i1-06-check-bone-formula", size=(NARROW, 1.95), kind="drawing",
        alt="A table with gaps. Calcium: 10 in the box, charge open. Phosphate: number open, charge 18 minus. Hydroxide: 2 in the box, charge open. Sum of the charges open. Mass of one "
            "mole of the box open.")
def gaps(c):
    page(c, NARROW, 1.95)
    cols = (0.3, 3.3, 6.5)
    for x, w in zip(cols, ("ion", "how many", "charge together"), strict=True):
        c.text((x, 4.6), STRUT + w, pos="right", gap=0, size="footnotesize", color="muted")
    hole = lambda x, y, w=1.3: card(c, x, y - 0.29, x + w, y + 0.29, fill=WATER)
    for i, (f, n, q) in enumerate(((r"Ca^{2+}", "10", None), (r"PO_4^{3-}", None, "18-"), ("OH^-", "2", None))):
        y = 3.85 - 0.85 * i
        c.segment((0.2, y + 0.42), (8.6, y + 0.42), color="light", width=0.9)
        c.label((cols[0], y), rf"\mathrm{{{f}}}", pos="right", gap=0)
        for x, v in ((cols[1], n), (cols[2], q)):
            if v:
                c.label((x + 0.65, y), v if v[-1] != "-" else "18{-}", pos="center")
            else:
                hole(x, y)
    c.segment((0.2, 1.72), (8.6, 1.72), width=1.0)
    c.text((cols[0], 1.2), STRUT + "one box", pos="right", gap=0)
    hole(cols[2], 1.2)
    c.text((cols[0], 0.42), STRUT + "mass of one mole of the box", pos="right", gap=0, size="footnotesize")
    hole(cols[2], 0.42)
    c.label((cols[2] + 1.45, 0.42), r"\text{g/mol}", pos="right", gap=0, size="footnotesize")
    c.label((9.1, 3.85), r"\mathrm{Ca} = 40.08", pos="right", gap=0, size="footnotesize")
    c.label((9.1, 3.0), r"\mathrm{PO_4} = 94.97", pos="right", gap=0, size="footnotesize")
    c.label((9.1, 2.15), r"\mathrm{OH} = 17.01", pos="right", gap=0, size="footnotesize")
