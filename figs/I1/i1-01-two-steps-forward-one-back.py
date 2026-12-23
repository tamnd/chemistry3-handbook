"""I1, Chapter 1, Section 4: gallium, the price of three electrons, ten and fourteen squares, and the perbromate ion."""

import math

from chb.figlib import FULL, figure, photo
from chb.figlib import particles as ch
from chb.figlib.tikz import MAIN

from _i1_01 import ION, MARK, NUMBER, PRICE, RADIUS, SERIES, WRONG, Graph, page, rect, say, words

COLOURS = "real"   # the photograph keeps its colours in the dark mode of the site


@figure("i1-01-three-views-gallium", size=(FULL, 2.2), panels=3, kind="three-views",
        alt="Three views of gallium. What you see: bright silvery crystals. What the particles do: an atom with a nucleus of +31 and shells of 2, 8, 18 and 3 "
            "electrons, the ten new d electrons marked in the third shell. What the symbols say: the square of Ga, 31, between Al and In.")
def three_views_gallium(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    shot = photo.read("photos/gallium-crystals")
    h = 9.4 * shot.height / shot.width
    see._add(MAIN, "image", p=(0.3, 4.9 - h / 2), q=(9.7, 4.9 + h / 2), file=shot.path)
    x, y = 5.0, 4.7
    for n, (r, m) in enumerate(((1.35, 2), (2.3, 8), (3.3, 18), (4.35, 3))):
        do.circle((x, y), r, color="muted", width=0.6)
        for j in range(m):
            t = math.radians(90 + 360 * j / m)
            new = n == 2 and j >= 8
            do.circle((x + r * math.cos(t), y + r * math.sin(t)), 0.2, fill="#F0CF7A" if new else "#1D4ED8", color="ink", width=0.4)
    do.circle((x, y), 0.95, fill="#F2B8A2", width=0.6)
    do.label((x, y), "+31", pos="center", gap=0)
    for s, v, z in (("Al", 7.6, 13), ("Ga", 4.9, 31), ("In", 2.2, 49)):
        rect(symbols, 3.6, v - 1.35, 6.4, v + 1.35, fill="#CFE0F5" if s == "Ga" else "#F4F6F8", width=0.9)
        symbols.label((5.0, v - 0.2), rf"\mathrm{{{s}}}", pos="center", gap=0, size="Large" if s == "Ga" else "normalsize")
        symbols.label((3.6, v + 1.35), str(z), pos="below right", gap=2)


@figure("i1-01-two-steps-forward-one-back", size=(0.95 * FULL, 2.9), kind="graph",
        alt="The sum of three ionization energies against the row. Dark line: B 6887, Al 5139, Ga 5523, In 5085, Tl 5441 kJ/mol, with steps up at rows 4 and 6. Grey "
            "line from Al to Sc 4257, Y 3760 and La 3468, always down.")
def forward_back(c):
    page(c, 0.95 * FULL, 2.9)
    g = Graph(c, 1.35, 1.1, 11.9, 6.7, (1.7, 6.6), (3000, 7200))
    g.frame(xs=range(2, 7), ys=range(3000, 7001, 1000), xname="row", yname="kJ/mol")
    grey = [(3 + i, NUMBER[f"sum of 3 of {s}"]) for i, s in enumerate(("Al", "Sc", "Y", "La"))]
    dark = [(2 + i, NUMBER[f"sum of 3 of {s}"]) for i, s in enumerate(("B", "Al", "Ga", "In", "Tl"))]
    g.line(grey, color="muted", width=1.6)
    for (u, v), s, printed in zip(grey[1:], ("Sc", "Y", "La"), (4257, 3760, 3468), strict=True):
        x, y = g.dot(u, v, "#6B7280", shape="square")
        c.label((x, y), rf"\mathrm{{{s}}}\ " + say(v, printed), pos="above right", gap=4, color="mutedtext")
    for (u, v), (u2, v2) in zip(dark, dark[1:]):
        g.line([(u, v), (u2, v2)], color=WRONG if v2 > v else SERIES[0], width=2.6 if v2 > v else 1.8)
    for (u, v), s, printed in zip(dark, ("B", "Al", "Ga", "In", "Tl"), (6887, 5139, 5523, 5085, 5441), strict=True):
        x, y = g.dot(u, v, SERIES[0])
        c.label((x, y), rf"\mathrm{{{s}}}\ " + say(v, printed), pos="right" if s == "B" else "below" if s in ("Al", "In") else "above", gap=6)


@figure("i1-01-hidden-charge", size=(FULL, 2.25), kind="structure",
        alt="Discs at one scale. The atom of calcium, 176 pm, the atom of zinc, 122 pm, the ion of calcium, 114 pm, and the ion of zinc, 88 pm. Between calcium and "
            "zinc stand ten protons and ten d electrons.")
def hidden(c):
    page(c, FULL, 2.25)
    k = 0.0094
    for x, s, r, fill in ((1.75, "Ca", RADIUS["Ca"], "#CFE0F5"), (5.35, "Zn", RADIUS["Zn"], "#F9E3C2"),
                          (8.6, "Ca^{2+}", ION["Ca"], "#CFE0F5"), (12.05, "Zn^{2+}", ION["Zn"], "#F9E3C2")):
        c.circle((x, 3.3), k * r, fill=fill, width=1.1)
        c.label((x, 3.3), rf"\mathrm{{{s}}}", pos="center", gap=0)
        words(c, x, 1.25, f"{r:.0f} pm")
    for x0, x1, y in ((1.75, 5.35, 5.1), (8.6, 12.05, 5.1)):
        c.arrow((x0 + 0.6, y), (x1 - 0.2, y), color=MARK, width=1.8)
    words(c, 3.75, 5.4, "+10 protons, +10 d electrons", color=MARK)
    c.segment((7.0, 0.3), (7.0, 4.8), color="light", width=0.8)
    words(c, 3.55, 0.45, "atoms")
    words(c, 10.3, 0.45, "ions")


@figure("i1-01-two-f-block-steps", size=(FULL, 2.0), kind="periodic-table",
        alt="The long table with 32 columns. In row 4 the ten squares before gallium are yellow, the first d electrons. In row 6 the fourteen squares after barium are "
            "violet, the first f electrons; ten d squares follow, and then thallium.")
def long_table(c):
    page(c, FULL, 2.0)
    w, h, x0, y0 = 0.4, 0.52, 0.55, 4.55
    blocks = {1: [(0, 1), (31, 32)], 2: [(0, 2), (26, 32)], 3: [(0, 2), (26, 32)], 4: [(0, 2), (16, 32)], 5: [(0, 2), (16, 32)], 6: [(0, 32)], 7: [(0, 32)]}
    for row, parts in blocks.items():
        for a, b in parts:
            for i in range(a, b):
                fill = "#F0CF7A" if row == 4 and 16 <= i < 26 else "#D9B8E3" if row == 6 and 2 <= i < 16 else "white"
                x, y = x0 + w * i, y0 - h * (row - 1)
                rect(c, x, y - h, x + w, y, fill=fill, color="muted", width=0.5)
        c.label((x0, y0 - h * (row - 0.5)), str(row), pos="left", gap=3, size="footnotesize", color="mutedtext", tick=True)
    for s, row in (("B", 2), ("Al", 3), ("Ga", 4), ("In", 5), ("Tl", 6)):
        x, y = x0 + 26 * w, y0 - h * (row - 1)
        rect(c, x, y - h, x + w, y, fill="#CFE0F5", width=1.0)
        c.label((x + w / 2, y - h / 2), rf"\mathrm{{{s}}}", pos="center", gap=0, size="footnotesize", tick=True)
    c.brace((x0 + 16 * w, y0 - 3 * h + 0.06), (x0 + 26 * w, y0 - 3 * h + 0.06), "ten d electrons", math=False)
    c.brace((x0 + 2 * w, y0 - 5 * h + 0.06), (x0 + 16 * w, y0 - 5 * h + 0.06), "fourteen f electrons", math=False)


@figure("i1-01-step-back-in-three-groups", size=(FULL, 2.6), kind="graph",
        alt="Three small graphs, each with its own axis: the price of all outer electrons down the groups 13, 14 and 15. In group 13 rings mark clear steps up at Ga and Tl. In "
            "group 14 Ge lies a little above Si, and Pb above Sn. In group 15 As goes on down by a short step, and Bi is level with Sb.")
def three_groups(c):
    page(c, FULL, 2.6)
    for n, (group, line, count, b, ys) in enumerate(((13, "B Al Ga In Tl", 3, (4.6, 7.2), (5, 6, 7)), (14, "C Si Ge Sn Pb", 4, (7.3, 15), (8, 10, 12, 14)),
                                                     (15, "N P As Sb Bi", 5, (12, 27), (15, 20, 25)))):
        x = 0.75 + 4.55 * n
        g = Graph(c, x, 1.05, x + 3.35, 5.35, (1.6, 6.4), b)
        g.frame(xs=range(2, 7), ys=ys, xname="row" if n == 2 else "")
        pts = [(2 + i, NUMBER[f"sum of {count} of {s}"] / 1000) for i, s in enumerate(line.split())]
        g.line(pts, color=SERIES[n], width=1.8)
        for (u, v), s in zip(pts, line.split(), strict=True):
            p = g.dot(u, v, SERIES[n])
            if u in (4, 6):
                g.ring(u, v)
            c.label(p, rf"\mathrm{{{s}}}", pos="right" if u == 2 else "below" if u in (3, 5) and n < 2 else "above right" if u == 3 else "above", gap=8 if n < 2 or u != 3 else 4)
        words(c, x + 1.8, 6.1, f"group {group}")
        if n == 0:
            words(c, x - 0.65, 5.68, "1000 kJ/mol", pos="right", color="mutedtext")


@figure("i1-01-perbromate-peak", size=(0.9 * FULL, 2.45), kind="graph",
        alt="The standard potential against the row: chlorine 1.23 V, bromine 1.74, iodine 1.59. A dashed line goes from chlorine to iodine and passes far below bromine.")
def perbromate(c):
    page(c, 0.9 * FULL, 2.45)
    g = Graph(c, 1.2, 1.1, 11.2, 5.5, (2.6, 5.5), (1.0, 1.95))
    g.frame(xs=(3, 4, 5), ys=(1.0, 1.2, 1.4, 1.6, 1.8), xname="row", yname="V")
    g.line([(3, 1.23), (5, 1.59)], color="#6B7280", dash="dashed", width=1.4)
    g.line([(3, 1.23), (4, 1.74), (5, 1.59)], color=SERIES[0], width=2.0)
    for u, v, s in ((3, 1.23, "Cl"), (4, 1.74, "Br"), (5, 1.59, "I")):
        p = g.dot(u, v, SERIES[0], r=0.1)
        c.label(p, rf"\mathrm{{{s}O_4^-}}\ \ {v}", pos={"Cl": "below", "Br": "above", "I": "below right"}[s], gap=6)
    a, b = g.p(4, 1.41), g.p(4, 1.70)
    c.arrow(a, b, color=WRONG, width=1.6)


@figure("i1-01-check-find-the-step", size=(0.85 * FULL, 2.3), kind="graph",
        alt="Five points against the rows 2 to 6, without names: about 2430, 1820, 1980, 1820 and 1970 kJ/mol.")
def find_the_step(c):
    page(c, 0.85 * FULL, 2.3)
    g = Graph(c, 1.4, 1.1, 10.7, 5.1, (1.6, 6.4), (1600, 2550))
    g.frame(xs=range(2, 7), ys=range(1600, 2401, 200), xname="row", yname="kJ/mol")
    pts = [(2 + i, PRICE[s][1]) for i, s in enumerate(("B", "Al", "Ga", "In", "Tl"))]
    g.line(pts, color=SERIES[3], width=1.8)
    for u, v in pts:
        g.dot(u, v, SERIES[3], r=0.1)
