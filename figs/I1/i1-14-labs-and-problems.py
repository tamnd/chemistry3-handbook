"""I1, Chapter 14, Section 14.5 and the exercises. Labels on a table, two orders of twelve, two labels, fourteen neighbours, a claim, a ladder with a gap, three graphs of a newspaper."""

from _i1_14 import (BLUE, BROWN, DOWN, FULL, GREEN, GREY, INK, LITHIUM, MARK, RED, UNDER, UP, box, card, dot, frame, label, level, lines, main_groups, math, order, page, step, text, tint)

from chb.figlib import figure

PACKS = (("biscuits", "#F3E3C3", (("sodium hydrogencarbonate", ("Na",)), ("salt", ("Na", "Cl")))), ("soft cheese", "#FBF3C9", (("sodium phosphate", ("Na", "P")), ("calcium chloride", ("Ca", "Cl")))),
         ("dried apricots", "#F7D3AE", (("sodium disulfite", ("Na", "S")),)), ("table salt", "#E3EEF8", (("sodium chloride", ("Na", "Cl")), ("potassium iodate", ("K", "I")))))


@figure("i1-14-lab-labels-on-a-table", size=(FULL, 2.9), kind="drawing",
        alt="Four invented labels. Biscuits: sodium hydrogencarbonate, salt. Soft cheese: sodium phosphate, calcium chloride. Dried apricots: sodium disulfite. Table salt: sodium chloride, potassium iodate. "
            "Beside them the main groups with the squares of Na, K, Ca, P, S, Cl and I coloured. Sodium was met five times and chlorine three times.")
def labels(c):
    page(c, FULL, 2.9)
    met = {}
    for i, (name, fill, salts) in enumerate(PACKS):
        y = 7.15 - 1.75 * i
        card(c, 0.1, y - 1.6, 5.5, y, "ink", fill, width=1.0)
        label(c, 0.35, y - 0.36, rf"\strut\textbf{{{name}}}", "ink")
        for k, (salt, who) in enumerate(salts):
            v = y - 0.8 - 0.44 * k
            label(c, 0.35, v, rf"\strut {salt}", BLUE)
            for s in who:
                met[s] = met.get(s, 0) + 1
    assert met["Na"] == 5 and met["Cl"] == 3
    c.arrow((5.65, 3.7), (6.3, 3.7), color=MARK, width=2.0)
    spot = main_groups(c, 6.5, 6.55, 0.82, 0.94, {s: (BLUE, tint(BLUE, 0.88 - 0.07 * n)) for s, n in met.items()})
    for s, n in met.items():
        if n > 1:
            c.circle((spot[s][0] + 0.3, spot[s][1] + 0.36), 0.2, color=RED, fill="white", width=0.8)
            label(c, spot[s][0] + 0.3, spot[s][1] + 0.36, str(n), RED, "center", size="scriptsize")
    label(c, 9.9, 0.4, "a red number: met more than once", RED, "center")


@figure("i1-14-data-who-digs", size=(5.03, 3.4), kind="graph",
        alt="Two columns with twelve elements and lines between them. List A from the top: gallium, sulfur, iodine, helium, indium, phosphorus, potassium, antimony, fluorine, lithium, aluminium, tin. "
            "List B: gallium, iodine, phosphorus, potassium, sulfur, helium, indium, fluorine, lithium, antimony, aluminium, tin. The line of sulfur falls and that of phosphorus climbs.")
def two_orders(c):
    page(c, 5.03, 3.4)
    a, b = order(1, 1, 1), order(1, 0, 1)
    hue = {"S": RED, "P": MARK, "Ga": BLUE}
    y = lambda i: 7.5 - 0.6 * i
    k = 0.3
    place = {s: i for i, (s, _) in enumerate(b)}
    for i, (s, m) in enumerate(a):
        col = hue.get(s, GREY)
        c.segment((4.75, y(i)), (8.05, y(place[s])), color=col, width=2.2 if s in hue else 0.9)
        text(c, 4.4, y(i), s, col if s in hue else INK)
        box(c, 3.95 - k * m, y(i) - 0.19, 3.95, y(i) + 0.19, col, tint(col, 0.6), 0.6)
        label(c, 3.85 - k * m, y(i), f"{m:.1f}", INK, "left")
    for i, (s, m) in enumerate(b):
        col = hue.get(s, GREY)
        text(c, 8.4, y(i), s, col if s in hue else INK)
        box(c, 8.85, y(i) - 0.19, 8.85 + k * m, y(i) + 0.19, col, tint(col, 0.6), 0.6)
        label(c, 8.95 + k * m, y(i), f"{m:.1f}", INK)
    text(c, 3.0, 8.2, r"\strut list A: $H$, $C$ and $R$")
    text(c, 9.9, 8.2, r"\strut list B: $H$ and $R$")


@figure("i1-14-problem-salt-label", size=(4.25, 2.0), kind="drawing",
        alt="Two invented labels. Soup: sodium 1.2 g in 100 g, one portion is 250 g. Bread: salt 1.3 g in 100 g, one portion is two slices, 80 g.")
def salt_label(c):
    page(c, 4.25, 2.0)
    for x, name, fill, what, amount, part in ((0.15, "soup", "#FBE6D4", "sodium", "1.2", r"one portion: 250\,g"), (5.55, "bread", "#F3E3C3", "salt", "1.3", r"two slices: 80\,g")):
        card(c, x, 0.2, x + 5.05, 4.9, "ink", fill, width=1.1)
        text(c, x + 2.52, 4.3, rf"\strut\textbf{{{name}}}")
        c.segment((x + 0.3, 3.75), (x + 4.75, 3.75), color="ink", width=1.4)
        label(c, x + 0.35, 3.25, r"\strut in 100\,g", "muted")
        c.segment((x + 0.3, 2.8), (x + 4.75, 2.8), color="ink", width=0.5)
        text(c, x + 0.35, 2.25, rf"\strut {what}", pos="right")
        text(c, x + 4.7, 2.25, rf"\strut {amount}\,g", pos="left")
        c.segment((x + 0.3, 1.65), (x + 4.75, 1.65), color="ink", width=0.5)
        text(c, x + 0.35, 1.05, rf"\strut {part}", pos="right")


LANTH = ((57, 30), (58, 60), (59, 8.2), (60, 28), (62, 6), (63, 1.2), (64, 5.4), (65, 0.9), (66, 3), (67, 1.2), (68, 2.8), (69, 0.48), (70, 3), (71, 0.5))


@figure("i1-14-problem-crust-graph", size=(5.03, 3.0), kind="graph",
        alt="Grams in a tonne of rock against the atomic number from 57 to 71, on an axis with steps of ten. The points go up and down in a zigzag: 30, 60, 8.2, 28, a gap at 61, 6, 1.2, 5.4, 0.9, 3, 1.2, 2.8, 0.48, 3, 0.5. The points with even numbers lie above their neighbours.")
def crust(c):
    page(c, 5.03, 3.0)
    f = frame(c, (56.4, 71.6), (-0.7, 2.05), (1.5, 1.15, 12.3, 6.85))
    f.axes("", "", xticks=list(range(57, 72, 2)), xticklabels=[str(v) for v in range(57, 72, 2)], yticks=[-0.301, 0, 1, 2], yticklabels=["0.5", "1", "10", "100"])
    for part in (LANTH[:4], LANTH[4:]):
        f.curve(([z for z, _ in part], [math.log10(v) for _, v in part]), color=GREY, width=1.1)
    for z, v in LANTH:
        dot(c, f(z, math.log10(v)), BLUE if z % 2 == 0 else BROWN, 0.12)
    label(c, 0.05, 7.3, "grams in a tonne of rock", "muted")
    label(c, 12.7, 0.3, "atomic number", "muted", "left")


@figure("i1-14-problem-recycling-claim", size=(3.71, 1.75), kind="drawing",
        alt="An invented green label on a bottle of aluminium. It says: 80 percent recycled aluminium. Good for the planet.")
def claim(c):
    page(c, 3.71, 1.75)
    box(c, 0.6, 0.35, 8.8, 3.95, None, "#D7DEE6", 0, layer=UNDER)
    for x in (0.6, 8.8):
        c.segment((x, 0.2), (x, 4.2), color="ink", width=1.4)
    c.rounded_rect(1.4, 0.7, 8.0, 3.6, 0.3, color=GREEN, fill=tint(GREEN, 0.88), width=1.8)
    text(c, 4.7, 2.75, r"\strut\textbf{80 percent}", GREEN)
    text(c, 4.7, 2.1, r"\strut\textbf{recycled aluminium}", GREEN)
    label(c, 4.7, 1.3, r"\strut good for the planet", "ink", "center")


@figure("i1-14-problem-cycle-gap", size=(5.03, 3.3), kind="energy-profile",
        alt="A ladder for one mole of QX2. From the elements at 0 up by 150 to the metal as a gas, up by 1700 to its ion with two charges, up by 200 for the halogen atoms, down by 660 for two electrons, then an empty box, and at the end the crystal at minus 745.")
def gap(c):
    page(c, 5.03, 3.3)
    y = lambda e: 2.0 + e / 430
    w = 1.75
    at = [0]
    for e in (150, 1700, 200, -660):
        at.append(at[-1] + e)
    assert at[-1] == 1390 and -745 - at[-1] == -2135
    x = [0.2 + 2.05 * i for i in range(6)]
    c.segment((0.1, y(0)), (12.7, y(0)), color="muted", width=0.5, dash="dotted")
    names = (r"\mathrm{Q(s) + X_2(g)}", r"\mathrm{Q(g) + X_2(g)}", r"\mathrm{Q^{2+} + X_2 + 2\,e^-}", r"\mathrm{Q^{2+} + 2\,X + 2\,e^-}", r"\mathrm{Q^{2+} + 2\,X^-}")
    for i, (e, n) in enumerate(zip(at, names)):
        level(c, x[i], y(e), w, n, pos="below" if i in (0, 1, 4) else "above", gap=4 if i != 1 else 14)
    level(c, x[5], y(-745), w, r"\mathrm{QX_2(s)}", pos="below")
    for i, words in enumerate(("+150", "+1700", "+200", "-660")):
        u = x[i + 1] + (0.25 if i != 3 else 0.35)
        c.segment((x[i] + w, y(at[i])), (u, y(at[i])), color="muted", width=0.5, dash="dotted")
        if i == 0:
            c.arrow((u, y(at[0])), (u, y(at[1])), color=UP, width=1.4)
            c.label((u + 0.05, y(at[1]) + 0.05), words, pos="above", gap=4, color=UP, size="footnotesize")
        else:
            step(c, u, y(at[i]), y(at[i + 1]), words, pos="right", color=UP if i != 3 else DOWN)
    u = x[5] + 0.55
    c.segment((x[4] + w, y(1390)), (u, y(1390)), color="muted", width=0.5, dash="dotted")
    c.arrow((u, y(1390)), (u, y(-745)), color=DOWN, width=1.9)
    box(c, u + 0.25, y(330), u + 1.45, y(730), "ink", "white", 1.2)
    label(c, x[5] + w, y(-745) + 0.3, "$-745$", "ink", "left")
    label(c, 0.1, 8.0, r"kJ for one mole of $\mathrm{QX_2}$", "muted")


def cell(c, x, y, k):
    """A battery with its lower left corner at (x, y), k times the first one."""
    box(c, x, y, x + 0.62 * k, y + 1.05 * k, "ink", tint(GREEN, 0.5), 1.0)
    box(c, x + 0.2 * k, y + 1.05 * k, x + 0.42 * k, y + 1.17 * k, "ink", "#3F4A56", 0.8)


@figure("i1-14-problem-three-graphs", size=(FULL, 3.1), kind="graph",
        alt="A page with three graphs. Graph 1: years left, 221, 220 and 125, on an axis that starts at 100, so the line falls nearly to the ground. Graph 2: two batteries, 77 and 240 thousand tonnes, and the second is 3.1 times higher and 3.1 times wider. "
            "Graph 3: the lithium dug and the years left in one frame with two axes, and the two lines cross.")
def newspaper(c):
    page(c, FULL, 3.1)
    card(c, 0.05, 0.1, 13.41, 7.8, "ink", "#FFFDF7", width=1.0)
    text(c, 6.73, 7.25, r"\textbf{Lithium is running out}")
    years, dug, left = [r[0] for r in LITHIUM], [r[1] / 1000 for r in LITHIUM], [r[3] for r in LITHIUM]
    f = frame(c, (2018.6, 2024.8), (100, 232), (0.95, 1.1, 4.3, 5.3))
    f.axes("", "", xticks=[2019, 2024], xticklabels=["2019", "2024"], yticks=[100, 150, 200])
    f.curve((years, left), color=RED, width=2.4)
    for a, b in zip(years, left):
        dot(c, f(a, b), RED, 0.09)
    k = 240 / 77
    assert round(k, 1) == 3.1 and round(k * k, 1) == 9.7
    cell(c, 5.15, 1.1, 1.0)
    cell(c, 6.3, 1.1, k)
    label(c, 5.46, 0.72, "2019", "ink", "center")
    label(c, 6.3 + 0.31 * k, 0.72, "2024", "ink", "center")
    label(c, 5.46, 2.6, "77", "ink", "center")
    text(c, 6.3 + 0.31 * k, 2.75, "240")
    g = frame(c, (2018.6, 2024.8), (60, 250), (9.75, 1.1, 12.5, 5.3))
    g.axes("", "", xticks=[2019, 2024], xticklabels=["2019", "2024"], yticks=[100, 150, 200])
    g.curve((years, dug), color=GREEN, width=2.4)
    h = frame(c, (2018.6, 2024.8), (100, 232), (9.75, 1.1, 12.5, 5.3))
    h.curve((years, left), color=RED, width=2.4)
    c.segment((12.5, 1.1), (12.5, 5.4), color=RED, width=0.9)
    for v in (100, 150, 200):
        p = h(2024.8, v)
        label(c, p[0] + 0.2, p[1], str(v), RED)
    for x, n, words, col in ((0.3, 1, "years left", RED), (4.85, 2, "thousand tonnes", INK), (9.15, 3, "", INK)):
        label(c, x, 6.35, rf"\strut {n}", MARK)
        label(c, x + 0.4, 6.35, rf"\strut {words}", col)
    lines(c, 9.55, 6.35, r"\strut thousand tonnes", color=GREEN)
    label(c, 13.2, 5.85, r"\strut years left", RED, "left")
