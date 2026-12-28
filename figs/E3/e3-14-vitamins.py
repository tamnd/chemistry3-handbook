"""E3, Chapter 14: small amounts that matter. The electrons of ascorbic acid, the ropes of collagen, the thirteen vitamins, the curve of
the amount, and the four substances of the check."""

from _e3_14 import (
    CALM,
    FULL,
    GREY,
    INK,
    AMBER,
    MORE,
    PROTEIN,
    SUGAR,
    W,
    WATER,

    arrow,
    bold,
    figure,
    graph,
    grid,
    hook,
    lines,
    molecules,
    np,
    page,
    panel,
    record,
    tint,
    words,)

FATTY = "#A16207"


@figure("e3-14-ascorbic-acid-gives-electrons", size=(FULL, 2.4), aspect="auto", kind="structure",
        alt="Left, the structure of ascorbic acid: a ring of five with one oxygen, a C=O group, a double bond with two OH groups, and a side "
            "chain with two OH groups. An arrow to the right with minus two electrons and minus two hydrogen ions. Right, dehydroascorbic "
            "acid: the double bond in the ring has gone and three C=O groups stand side by side. Under them the formulas C6H8O6 and C6H6O6.")
def electrons(c):
    page(c, FULL, 2.4)
    for x, name, t, formula in ((3.3, "ascorbic-acid", "ascorbic acid", r"$\mathrm{C_6H_8O_6}$"), (10.9, "dehydroascorbic-acid", "dehydroascorbic acid", r"$\mathrm{C_6H_6O_6}$")):
        molecules.skeletal(c, record(name), at=(x - 1.1, 3.5), bond=0.7)
        words(c, x, 1.0, bold(t))
        c.text((x, 0.4), formula, pos="center", gap=0)
    arrow(c, (6.1, 3.4), (8.1, 3.4), INK, 2.0)
    c.text((7.1, 3.85), r"$-\,2\,\mathrm{e^-}$", pos="center", gap=0)
    c.text((7.1, 2.95), r"$-\,2\,\mathrm{H^+}$", pos="center", gap=0)


@figure("e3-14-collagen-needs-it", size=(FULL, 2.75), aspect="auto", kind="particles",
        alt="Two rows. Above, an enzyme with an iron ion two plus and beside it three chains wound around each other, with many small red OH "
            "marks; the rope is tight. Below, an enzyme with an iron ion three plus and a stop mark, and beside it three chains without "
            "marks that lie loose and apart.")
def collagen(c):
    page(c, FULL, 2.75)
    for y, iron, ok in ((5.25, r"$\mathrm{Fe^{2+}}$", True), (1.75, r"$\mathrm{Fe^{3+}}$", False)):
        col = CALM if ok else MORE
        c.circle((1.75, y), 1.1, fill=tint(PROTEIN, 0.8), color=PROTEIN, width=1.4)
        c.circle((1.75, y), 0.47, fill="#D97706" if not ok else "#0F766E", color=INK, width=1.0)
        c.text((1.75, y), iron, pos="center", gap=0, color="white")
        words(c, 1.75, y - 1.45, "the enzyme works" if ok else "the enzyme stands still", color=col)
        arrow(c, (3.25, y), (4.35, y), GREY, 1.8)
        xs = np.linspace(4.9, 12.9, 240)
        for k in range(3):
            a = 0.42 if ok else 0.24
            f = 2 * np.pi / (2.3 if ok else 3.6)
            off = 0.0 if ok else 0.7 * (k - 1)
            ys = y + off + a * np.sin(f * xs + (2 * np.pi * k / 3 if ok else 1.7 * k))
            shade = ("#7F1D1D", "#B91C1C", "#DC7A7A")[k]
            c.path(list(zip(xs, ys, strict=True)), color=shade, width=3.4)
            if ok:
                for j in range(5):
                    i = 14 + 46 * j + 13 * k
                    up = 1 if ys[i] >= y else -1
                    p, q = (xs[i], ys[i]), (xs[i], ys[i] + 0.36 * up)
                    c.segment(p, q, color=INK, width=1.1)
                    c.circle(q, 0.12, fill=WATER, color=INK, width=0.8)
        words(c, 8.9, y - 1.45, "OH groups on the chains: a firm rope" if ok else "no OH groups: a weak rope", color=col)
    c.circle((11.95, 6.75), 0.12, fill=WATER, color=INK, width=0.8)
    words(c, 12.2, 6.75, "OH", pos="right")


# (year, letter, dissolves in fat), from the table in the article "Vitamin" of Wikipedia
FOUND = ((1906, "B1", 0), (1907, "C", 0), (1915, "A", 1), (1919, "D", 1), (1922, "E", 1), (1926, "B3", 0), (1926, "B7", 0), (1926, "B12", 0),
         (1929, "K", 1), (1931, "B5", 0), (1931, "B9", 0), (1933, "B2", 0), (1934, "B6", 0))


@figure("e3-14-list-with-a-history", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="A line of time from 1900 to 1940 with thirteen marks. Open marks, in water: B1 in 1906, C in 1907, B3, B7 and B12 in 1926, B5 and B9 "
            "in 1931, B2 in 1933, B6 in 1934. Filled marks, in fat: A in 1915, D in 1919, E in 1922, K in 1929.")
def letters(c):
    page(c, FULL, 2.2)
    X = lambda year: 0.8 + (year - 1903) * (W - 1.6) / 34
    c.segment((X(1903), 1.2), (X(1937), 1.2), color=INK, width=1.2)
    for year in range(1905, 1937, 5):
        c.segment((X(year), 1.2), (X(year), 1.05), color=INK, width=1.0)
        words(c, X(year), 0.7, str(year))
    level = {"C": 1, "B7": 1, "B12": 2, "B5": 1, "B9": 2, "B6": 1}
    for year, t, fat in FOUND:
        p = (X(year), 1.85 + 0.75 * level.get(t, 0))
        if t not in ("B7", "B12", "B9"):
            c.segment((p[0], 1.2), (p[0], p[1] - 0.31), color=GREY, width=0.8)
        c.circle(p, 0.31, fill=FATTY if fat else "white", color=FATTY if fat else "#2563A8", width=1.6)
        c.text(p, r"$\mathrm{%s}$" % (t if len(t) == 1 else f"B_{{{t[1:]}}}"), pos="center", gap=0, color="white" if fat else INK)
    c.circle((1.2, 4.95), 0.2, fill=FATTY, color=FATTY, width=1.4)
    words(c, 1.6, 4.95, "dissolves in fat", pos="right")
    c.circle((5.2, 4.95), 0.2, fill="white", color="#2563A8", width=1.6)
    words(c, 5.6, 4.95, "dissolves in water", pos="right")


@figure("e3-14-too-little-enough-too-much", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A graph without numbers. How well the body works, against the amount of a vitamin. The line rises from the left, stays flat over a wide "
            "middle, and then splits: one branch stays flat, the other one falls. The three parts are named too little, enough and too much.")
def curve(c):
    page(c, FULL, 2.7)
    x0, y0, x1, y1 = 1.3, 0.95, 12.9, 6.0
    X = lambda t: x0 + (x1 - x0) * t
    Y = lambda t: y0 + (y1 - y0) * t
    for a, b, col, t in ((0, 0.24, MORE, "too little"), (0.24, 0.66, CALM, "enough"), (0.66, 1, AMBER, "too much, for some")):
        c.polygon([(X(a), y0), (X(b), y0), (X(b), y1), (X(a), y1)], fill=tint(col, 0.9), color=None)
        words(c, (X(a) + X(b)) / 2, 5.6, t, color=col)
    c.segment((x0, y0), (x1, y0), color=INK, width=1.1)
    c.segment((x0, y0), (x0, y1), color=INK, width=1.1)
    f = lambda t: 0.8 * (1 - np.exp(-t / 0.075)) / (1 - np.exp(-1 / 0.075))
    ts = np.linspace(0, 1, 200)
    c.path([(X(t), Y(f(t))) for t in ts], color=INK, width=2.4)
    c.path([(X(t), Y(f(t) - 0.62 * ((t - 0.66) / 0.34) ** 2)) for t in ts if t >= 0.66], color=AMBER, width=2.4, dash="dashed")
    words(c, (x0 + x1) / 2, 0.45, "the amount of the vitamin")
    words(c, x0 - 0.35, 6.45, "how well the body works", pos="right")


@figure("e3-14-check-vitamin-or-not", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="A table with four rows, ascorbic acid, iron, glucose and cholesterol, and three columns: is it organic, can people make it, is it a "
            "vitamin. The fields hold question marks, and the formulas stand beside the names.")
def check(c):
    page(c, FULL, 2.2)
    xs, ys = grid(c, 0.4, 5.35, (5.4, 2.4, 2.75, 2.1), (1.05, *[0.95] * 4), SUGAR, GREY, 0.86)
    for x, t in zip(xs[1:], (("is it", "organic?"), ("can people", "make it?"), ("is it", "a vitamin?")), strict=True):
        lines(c, x, ys[0], [bold(q) for q in t])
    for y, name, f in zip(ys[1:], ("ascorbic acid", "iron", "glucose", "cholesterol"), ("C_6H_8O_6", "Fe^{2+}", "C_6H_{12}O_6", "C_{27}H_{46}O"), strict=True):
        words(c, 0.65, y, name, pos="right")
        c.text((4.6, y), rf"$\mathrm{{{f}}}$", pos="center", gap=0, color=GREY)
        for x in xs[1:]:
            words(c, x, y, "?", color=GREY)
