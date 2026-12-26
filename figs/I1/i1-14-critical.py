"""I1, Chapter 14, Section 14.2. Rock against mine, who digs, two axes, three orders, the ones that come along, four lists, Viet Nam."""

from _i1_14 import (BLUE, BROWN, COMES, FULL, GREY, H, HARD, INK, LAND, MARK, RED, ROCK, SHARE, UNDER, VIOLET, box, dot, frame, label, math, np, order, page, tag,
                    text, tint)

from chb.figlib import figure

# tonnes of the element made in 2024: helium and fluorine are left out, lead comes in. Potash counts K2O, phosphate rock counts P2O5.
YEAR = {"Al": 72e6, "P": 28e6, "S": 85e6, "Li": 240e3, "Ga": 760, "F": 9.5e6 * 0.97 * 0.4867, "Sb": 100e3, "Sn": 300e3, "In": 1080, "I": 33e3, "K": 48e6 * 0.8301, "Pb": 4.3e6}


@figure("i1-14-common-and-still-critical", size=(FULL, 3.5), kind="graph",
        alt="Twelve elements as points. To the right, grams in a tonne of rock, from 0.1 to 100,000. Upward, tonnes made in a year, from 100 to 100 million. Gallium, 15 g and 760 t, stands far below lead, 12.5 g and 4.3 million t. "
            "Sulfur, with 260 g, is made nearly as much as aluminium with 82,300 g.")
def common(c):
    page(c, FULL, 3.5)
    f = frame(c, (-1.5, 5.5), (2, 8.3), (1.75, 1.2, 12.9, 7.9))
    f.axes("", "", xticks=[-1, 0, 1, 2, 3, 4, 5], xticklabels=["0.1", "1", "10", "100", "1000", "10,000", "100,000"], yticks=[2, 3, 4, 5, 6, 7, 8],
           yticklabels=["100", "1000", "10,000", "100,000", r"\text{1 million}", r"\text{10 million}", r"\text{100 million}"])
    side = {"Al": (0, 0.36), "K": (0, -0.36), "P": (0, 0.36), "S": (0, -0.36), "F": (0.36, 0), "Pb": (-0.05, 0.36), "Li": (0.33, 0), "Sn": (0, 0.36), "Sb": (0, 0.36), "I": (0.28, 0), "In": (0.33, 0), "Ga": (0.38, 0)}
    a, b = f(math.log10(ROCK["Ga"]), math.log10(YEAR["Ga"])), f(math.log10(ROCK["Pb"]), math.log10(YEAR["Pb"]))
    c.arrow((b[0] + 0.05, b[1] - 0.15), (a[0], a[1] + 0.17), color=RED, width=1.2, dash="dashed")
    label(c, a[0] + 0.15, 3.75, "as common,", RED)
    label(c, a[0] + 0.15, 3.33, "5000 times less made", RED)
    for x, t in YEAR.items():
        p = f(math.log10(ROCK[x]), math.log10(t))
        col = RED if x in ("Ga", "Pb") else BLUE
        dot(c, p, col, 0.11)
        text(c, p[0] + side[x][0], p[1] + side[x][1], x, col)
    label(c, 0.05, 8.55, "tonnes made in 2024", "muted")
    label(c, 13.35, 0.3, "grams in a tonne of rock", "muted", "left")


@figure("i1-14-who-digs-what", size=(FULL, 3.5), kind="graph",
        alt="Twelve bars, the share of the largest country in 2024: gallium China 98 percent, indium China 71, iodine Chile 67, fluorine China 62, aluminium China 60, antimony China 58, phosphorus China 46, helium United States 44, "
            "lithium Australia 37, potassium Canada 31, tin China 23, sulfur China 22. Beside each bar stands H, from 0.97 for gallium to 0.09 for sulfur.")
def who_digs(c):
    page(c, FULL, 3.5)
    x0, k, dy = 3.6, 7.6, 0.6
    for v in (0, 0.25, 0.5, 0.75, 1):
        c.segment((x0 + k * v, 0.85), (x0 + k * v, 8.0), color="muted", width=0.9 if v == 0 else 0.35, dash="solid" if v == 0 else "dotted", layer=UNDER)
        label(c, x0 + k * v, 0.5, rf"{round(100 * v)}\,\%", "ink", "center")
    rows = sorted(SHARE, key=lambda x: -SHARE[x])
    for i, x in enumerate(rows):
        y = 7.72 - dy * i
        col = RED if LAND[x] == "China" else BLUE
        box(c, x0, y - 0.2, x0 + k * SHARE[x], y + 0.2, col, tint(col, 0.6), 0.8)
        text(c, 0.4, y, x, INK)
        label(c, x0 - 0.15, y, LAND[x], col, "left")
        label(c, x0 + k * SHARE[x] + 0.12, y, f"{100 * SHARE[x]:.0f}", col)
        label(c, 13.2, y, f"{H[x]:.2f}", MARK, "left")
    text(c, 12.85, 8.45, "$H$", MARK)
    label(c, x0, 8.45, "share of the largest country, 2024", "muted")


@figure("i1-14-criticality-map", size=(FULL, 3.4), kind="graph",
        alt="A map with two axes from 0 to 10. To the right the supply fails more easily, upward the element is harder to replace. Gallium is far to the right at 6.7. Iodine, sulfur, phosphorus and potassium are at the top, "
            "sulfur and iodine to the right of the other two. Tin and aluminium are at the bottom left.")
def the_map(c):
    page(c, FULL, 3.4)
    f = frame(c, (0, 10), (0, 10), (1.6, 1.15, 12.6, 7.6))
    f.axes("", "", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 3.333, 6.667, 10], yticklabels=["0", "3.3", "6.7", "10"])
    for a, b, col in ((0, 0, MARK), (5, 5, RED)):
        p, q = f(a, b), f(a + 5, b + 5)
        box(c, p[0], p[1], q[0], q[1], None, tint(col, 0.9), 0, layer=UNDER)
    for x in H:
        p = f((10 * H[x] + 10 * COMES[x]) / 2, 10 * HARD[x] / 3)
        col = RED if x == "Ga" else BLUE
        dot(c, p, col, 0.11)
        up = -0.36 if HARD[x] == 3 else 0.36
        dx = {"K": -0.22, "P": 0.22}.get(x, 0)
        text(c, p[0] + dx, p[1] + up, x, col)
    label(c, 0.05, 8.3, "hard to replace", "muted")
    label(c, 13.35, 0.3, "the supply fails easily: concentration and coming along", "muted", "left")


@figure("i1-14-make-your-own-list", size=(FULL, 3.5), kind="graph",
        alt="Three columns with the same twelve elements in three orders. Weights 1, 0, 0: gallium, indium, iodine, fluorine, antimony, aluminium, helium, phosphorus, lithium, potassium, tin, sulfur. "
            "Weights 1, 1, 1: gallium, sulfur, iodine, helium, indium, phosphorus, potassium, antimony, fluorine, lithium, aluminium, tin. Weights 1, 1, 3: sulfur, iodine, gallium, helium, phosphorus, potassium, indium, "
            "fluorine, lithium, antimony, aluminium, tin. A line for sulfur goes from the last place to the first.")
def own_list(c):
    page(c, FULL, 3.5)
    cols = ((1.0, (1, 0, 0), "only concentration"), (5.6, (1, 1, 1), "all three the same"), (10.2, (1, 1, 3), "replacing three times"))
    hue = {"S": RED, "Ga": BLUE, "I": VIOLET, "Al": BROWN}
    where, k, dy = {}, 0.19, 0.555
    for n, (x, w, name) in enumerate(cols):
        label(c, x + 1.2, 8.55, name, "ink", "center")
        label(c, x + 1.2, 8.1, "weights " + ", ".join(str(v) for v in w), "muted", "center")
        for i, (s, m) in enumerate(order(*w)):
            y = 7.5 - dy * i
            col = hue.get(s, GREY)
            text(c, x, y, s, col if s in hue else INK)
            box(c, x + 0.4, y - 0.17, x + 0.4 + max(k * m, 0.02), y + 0.17, col, tint(col, 0.6), 0.6)
            label(c, x + 0.5 + k * m, y, f"{m:.1f}", col if s in hue else INK)
            where[n, s] = (x, y)
    for s, col in hue.items():
        for n in (0, 1):
            (a, y), (b, z) = where[n, s], where[n + 1, s]
            c.segment((a + 3.15, y), (b - 0.35, z), color=col, width=1.3)


@figure("i1-14-companions", size=(5.03, 3.4), kind="drawing",
        alt="Four large squares with the main metals and beside each the elements that come along. Aluminium: gallium. Zinc: indium and germanium. Copper: selenium and tellurium. Lead: antimony and bismuth.")
def companions(c):
    page(c, 5.03, 3.4)
    rows = (("Al", "bauxite", ("Ga",)), ("Zn", "zinc ore", ("In", "Ge")), ("Cu", "copper ore", ("Se", "Te")), ("Pb", "lead ore", ("Sb", "Bi")))
    for i, (m, ore, ride) in enumerate(rows):
        y = 6.75 - 1.8 * i
        box(c, 2.9, y - 0.65, 4.7, y + 0.65, "ink", "#E2E8F0", 1.2)
        text(c, 3.8, y, rf"\textbf{{{m}}}")
        label(c, 2.65, y, ore, "muted", "left")
        for j, s in enumerate(ride):
            x = 6.7 + 1.9 * j
            c.segment((4.7 if j == 0 else x - 1.45, y), (x - 0.45, y), color="ink", width=1.6)
            tag(c, x, y, s, BLUE, 0.45)
    label(c, 3.8, 8.0, "pays for the mine", "ink", "center")
    label(c, 7.65, 8.0, "rides along", BLUE, "center")
    label(c, 12.7, 6.75, "much of it stays", RED, "left")
    label(c, 12.7, 6.33, "in the waste", RED, "left")


# which list has the element: 1 yes, 0.5 on the second list of Australia, 0 no
LISTS = (("Li", 1, 1, 1, 1), ("Be", 1, 1, 0, 1), ("Mg", 1, 1, 1, 1), ("B", 0, 1, 1, 0), ("Al", 1, 1, 1, 1), ("Ga", 1, 1, 1, 1), ("In", 1, 0, 1, 1), ("Ge", 1, 1, 1, 1), ("Sn", 1, 0, 1, 0.5),
         ("P", 0, 1, 1, 0.5), ("As", 1, 1, 0, 1), ("Sb", 1, 1, 1, 1), ("Bi", 1, 1, 1, 1), ("Te", 1, 0, 1, 1), ("He", 0, 1, 1, 0))


@figure("i1-14-lists-differ", size=(FULL, 2.35), kind="periodic-table",
        alt="Fifteen elements in a row and four lists below them. All four lists have Li, Mg, Al, Ga, Ge, Sb and Bi. Boron and helium are on the lists of the European Union and the United Kingdom only. Tin, indium and tellurium are not on that of the "
            "European Union. Beryllium and arsenic are not on that of the United Kingdom.")
def lists(c):
    page(c, FULL, 2.35)
    x = lambda i: 4.0 + 0.655 * i
    names = ("United States, 2022", "European Union, 2023", "United Kingdom, 2024", "Australia, 2024")
    for i, (s, *on) in enumerate(LISTS):
        every = all(v == 1 for v in on)
        tag(c, x(i), 5.2, s, MARK if every else INK, 0.31)
        for j, v in enumerate(on):
            y = 4.15 - 0.95 * j
            col = MARK if every else BLUE
            if v == 0:
                c.circle((x(i), y), 0.13, color="muted", fill="white", width=0.6)
            elif v == 1:
                c.circle((x(i), y), 0.2, color=col, fill=col)
            else:
                t = np.linspace(math.pi / 2, 3 * math.pi / 2, 24)
                c.circle((x(i), y), 0.2, color=col, fill="white", width=0.8)
                c.path([(x(i) + 0.2 * math.cos(a), y + 0.2 * math.sin(a)) for a in t], closed=True, color=col, fill=col)
    for j, n in enumerate(names):
        y = 4.15 - 0.95 * j
        label(c, 0.05, y, n, "ink")
        c.segment((3.6, y - 0.475), (13.4, y - 0.475), color="muted", width=0.3)


VIET = (("bauxite", 4.2 / 450, 3.1 / 29), ("tin", 6.7 / 300, 23 / 4200), ("phosphate rock", 2.6 / 240, 0.030 / 74), ("fluorspar", 110 / 9500, 16 / 320), ("antimony", 0.3 / 100, 54 / 2000))


@figure("i1-14-viet-nam-on-the-map", size=(FULL, 2.8), kind="graph",
        alt="Two bars for each of five materials, as a share of the world. Bauxite: 0.9 percent dug in 2024 and 10.7 percent of the reserves. Tin: 2.2 and 0.5. Phosphate rock: 1.1 and 0.04. Fluorspar: 1.2 and 5.0. Antimony: 0.3 and 2.7.")
def viet_nam(c):
    page(c, FULL, 2.8)
    x0, k = 3.2, 80
    for v in range(0, 13, 2):
        u = x0 + k * v / 100
        c.segment((u, 0.95), (u, 6.3), color="muted", width=0.9 if v == 0 else 0.35, dash="solid" if v == 0 else "dotted", layer=UNDER)
        label(c, u, 0.6, rf"{v}\,\%", "ink", "center")
    for i, (n, a, b) in enumerate(VIET):
        y = 5.75 - 1.06 * i
        text(c, x0 - 0.2, y, n, pos="left")
        box(c, x0, y + 0.03, x0 + k * a, y + 0.35, BLUE, tint(BLUE, 0.6), 0.7)
        label(c, x0 + k * a + 0.1, y + 0.2, f"{100 * a:.1f}", BLUE)
        box(c, x0, y - 0.35, x0 + k * b, y - 0.03, BROWN, tint(BROWN, 0.6), 0.7)
        label(c, x0 + k * b + 0.1, y - 0.2, f"{100 * b:.2f}" if b < 0.001 else f"{100 * b:.1f}", BROWN)
    label(c, x0, 6.75, "share of the world:", "muted")
    label(c, x0 + 3.3, 6.75, "dug in 2024", BLUE)
    label(c, x0 + 5.7, 6.75, "known reserves", BROWN)


@figure("i1-14-check-critical", size=(4.5, 2.8), kind="graph",
        alt="An empty map with two axes. To the right the supply fails more easily, upward it is harder to replace. Place A is at the bottom left, B at the bottom right, C at a middle height and left of the middle, and D at the top left.")
def check(c):
    page(c, 4.5, 2.8)
    f = frame(c, (0, 10), (0, 10), (1.2, 1.0, 10.6, 6.2))
    f.axes("", "", xticks=[0, 5, 10], yticks=[0, 5, 10])
    for s, x, y in (("A", 1.3, 1.4), ("B", 8.2, 1.2), ("C", 3.3, 5.2), ("D", 1.6, 8.8)):
        p = f(x, y)
        c.circle(tuple(p), 0.38, color=BLUE, fill=tint(BLUE, 0.85), width=1.1)
        text(c, p[0], p[1], s, BLUE)
    label(c, 0.05, 6.85, "hard to replace", "muted")
    label(c, 11.35, 0.2, "the supply fails easily", "muted", "left")
