"""I2, Chapter 13, Section 5: from water into oil. fig:wrk-two-layers, fig:wrk-hands, fig:wrk-who-goes, fig:wrk-gap-decides, fig:wrk-cycle,
fig:wrk-iron-catcher, fig:wrk-no-table."""

import math

from _i2 import STRUT, cross, hook, page
from _i2_10 import FULLNAME, METALS, Frame
from _i2_13 import CATCHER, CATCHER_BONDS, CATCHER_HANDS, COPPER_GAP, HALF, in_oil
from _i2_13_draw import ATOM, EDGE, WATER_HUE, crystal, curl, disc, turned

from chb.figlib import FULL, figure, tint

OIL, SEA_BLUE, GREASE, HAND = "#FBF0D0", "#DCEBF2", "#94A3B8", "#1D4ED8"
ACID = "#BE123C"


def tail(c, p, way, long=1.0, n=6, hue=GREASE, width=2.2):
    """A greasy tail as a zigzag. It is cut at its end: the drawing says no length."""
    a = math.radians(way)
    u, v = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
    pts = [(p[0] + long * k / n * u[0] + 0.09 * (-1) ** k * v[0] * (k > 0), p[1] + long * k / n * u[1] + 0.09 * (-1) ** k * v[1] * (k > 0)) for k in range(n + 1)]
    c.path(pts, color=hue, width=width)
    q = pts[-1]
    c.segment((q[0] - 0.13 * v[0], q[1] - 0.13 * v[1]), (q[0] + 0.13 * v[0], q[1] + 0.13 * v[1]), color=hue, width=1.0)


def ligand(c, p, way, h=True, r=0.2, long=0.9):
    """The extractant as a hand with a tail; with H it is free, without H it holds."""
    a = math.radians(way)
    tail(c, (p[0] + r * math.cos(a), p[1] + r * math.sin(a)), way, long)
    c.circle(p, r, fill=tint(HAND, 0.72), color=HAND, width=1.1)
    c.text(p, STRUT + "L", gap=0, color=HAND, size="scriptsize")
    if h:
        q = (p[0] - 1.75 * r * math.cos(a), p[1] - 1.75 * r * math.sin(a))
        disc(c, q, "H", 0.15, fill="white", hue=ACID, size="scriptsize")


def held(c, p, word, hue, long=0.9):
    """The metal with two extractants: two charges paid, grease outside."""
    ligand(c, (p[0] - 0.52, p[1]), 180, h=False, long=long)
    ligand(c, (p[0] + 0.52, p[1]), 0, h=False, long=long)
    disc(c, p, word, 0.31, fill=tint(hue, 0.7), hue=hue, size="scriptsize")


@figure("i2-13-two-layers", size=(FULL, 2.7), aspect="auto", kind="particles",
        alt="A wide vessel with blue water below and yellow oil above. In the oil hands with tails, each with an H. At the border a metal ion comes up from the water, "
            "two H plus go down. In the oil above, one metal between two hands, the tails outside.")
def layers(c):
    page(c, FULL, 2.7)
    x0, x1, low, mid, top = 0.5, 9.3, 0.5, 3.2, 6.4
    c.polygon([(x0, low), (x1, low), (x1, mid), (x0, mid)], fill=SEA_BLUE, color="light", width=0.5)
    c.polygon([(x0, mid), (x1, mid), (x1, top), (x0, top)], fill=OIL, color="light", width=0.5)
    c.path([(x0, top + 0.3), (x0, low), (x1, low), (x1, top + 0.3)], color=EDGE, width=2.2)
    c.segment((x0, mid), (x1, mid), color=EDGE, width=1.0)
    c.text((x1 + 0.3, 5.9), STRUT + r"\textbf{oil}", pos="right", gap=0)
    c.text((x1 + 0.3, 2.7), STRUT + r"\textbf{water}", pos="right", gap=0)
    # free extractant in the oil
    ligand(c, (1.5, 5.4), 20)
    ligand(c, (6.4, 5.7), 10)
    ligand(c, (3.1, 4.55), 75, long=0.8)
    ligand(c, (4.2, 4.55), 75, long=0.8)
    # the metal comes up
    for p in ((3.65, 2.2), (1.4, 1.5), (6.2, 1.25)):
        for k in range(6):
            t = math.radians(60 * k + 30)
            c.circle((p[0] + 0.47 * math.cos(t), p[1] + 0.47 * math.sin(t)), 0.13, fill="white", color=WATER_HUE, width=0.9)
        disc(c, p, "M^{2+}", 0.31, size="scriptsize")
    c.arrow((3.65, 2.85), (3.65, 3.75), color="ink", width=1.6)
    held(c, (7.0, 4.35), "M", "#475569", long=0.85)
    curl(c, (4.65, 4.05), (5.5, 4.25), 0.2)
    for x in (4.9, 5.6):
        c.arrow((x, 3.55), (x, 2.45), color=ACID, width=1.2)
        disc(c, (x, 2.1), "H^+", 0.26, fill="white", hue=ACID, size="scriptsize")
    y = 4.9
    ligand(c, (x1 + 0.75, y), 0, long=0.7)
    c.text((x1 + 2.0, y), STRUT + "HL", pos="right", gap=0)
    c.circle((x1 + 0.55, 1.75), 0.13, fill="white", color=WATER_HUE, width=0.9)
    c.text((x1 + 0.8, 1.75), STRUT + "water on the metal", pos="right", gap=0, color="mutedtext")
    c.text((x1 + 0.3, 4.2), STRUT + "hand with H, tail cut", pos="right", gap=0, color="mutedtext")


@figure("i2-13-oily-hands", size=(FULL, 2.1), aspect="auto", kind="structure",
        alt="Three hands. A: phosphorus with a double bond to oxygen, an OH and two tails on carbon. B: the same, but the tails hang on oxygen atoms. C: a ring with an OH, "
            "and beside it a carbon with a double bond to nitrogen that carries another OH.")
def hands(c):
    page(c, FULL, 2.1)
    atom = lambda p, word, hue, r=0.26: disc(c, p, word, r, fill=tint(hue, 0.74), hue=hue, size="footnotesize")

    def double(p, q):
        d = math.dist(p, q)
        n = (-(q[1] - p[1]) / d * 0.06, (q[0] - p[0]) / d * 0.06)
        for s in (1, -1):
            c.segment((p[0] + s * n[0], p[1] + s * n[1]), (q[0] + s * n[0], q[1] + s * n[1]), color="ink", width=1.2)

    for x, name, oxygen in ((2.2, "A", False), (6.7, "B", True)):
        p = (x, 2.9)
        up, down = (x - 0.75, 3.75), (x - 0.75, 2.05)
        double(p, up)
        c.segment(p, down, color="ink", width=1.2)
        c.segment(down, (down[0] - 0.65, down[1]), color="ink", width=1.2)
        for s in (1, -1):
            way = 40 * s
            if oxygen:
                q = (x + 0.72 * math.cos(math.radians(way)), 2.9 + 0.72 * math.sin(math.radians(way)))
                c.segment(p, q, color="ink", width=1.2)
                tail(c, q, way, 1.25)
                atom(q, "O", ATOM["O"], 0.22)
            else:
                tail(c, p, way, 1.95, n=9)
        atom(p, "P", ATOM["P"], 0.3)
        atom(up, "O", ATOM["O"])
        atom(down, "O", ATOM["O"])
        atom((down[0] - 0.65, down[1]), "H", ACID, 0.18)
        c.text((x - 1.7, 4.75), STRUT + rf"\textbf{{{name}}}", gap=0)
    c.text((2.2, 0.65), STRUT + "tails on phosphorus", gap=0)
    c.text((6.7, 0.65), STRUT + "tails on oxygen", gap=0)
    # C: a ring with OH, C=N-OH
    o, s = (11.7, 2.75), 0.62
    corner = [(o[0] + s * math.cos(math.radians(30 + 60 * k)), o[1] + s * math.sin(math.radians(30 + 60 * k))) for k in range(6)]
    c.polygon(corner, fill="#EEF2F7", color="ink", width=1.2)
    c.circle(o, 0.33, fill=None, color="ink", width=0.7)
    low, high = corner[3], corner[2]                         # the two left corners
    oh = (low[0] - 0.55, low[1] - 0.35)
    c.segment(low, oh, color="ink", width=1.2)
    c.segment(oh, (oh[0] - 0.6, oh[1]), color="ink", width=1.2)
    cx = (high[0] - 0.1, high[1] + 0.72)
    c.segment(high, cx, color="ink", width=1.2)
    n = (cx[0] - 0.8, cx[1] - 0.18)
    double(cx, n)
    on = (n[0] - 0.62, n[1] + 0.42)
    c.segment(n, on, color="ink", width=1.2)
    c.segment(on, (on[0] - 0.55, on[1]), color="ink", width=1.2)
    tail(c, cx, 25, 0.95, n=5)
    tail(c, corner[5], -30, 0.8, n=4)
    c.circle(cx, 0.07, fill="ink", color="ink", width=0.5)
    atom(oh, "O", ATOM["O"])
    atom((oh[0] - 0.6, oh[1]), "H", ACID, 0.18)
    atom(n, "N", ATOM["N"])
    atom(on, "O", ATOM["O"], 0.22)
    atom((on[0] - 0.55, on[1]), "H", ACID, 0.18)
    c.text((9.5, 4.75), STRUT + r"\textbf{C}", gap=0)
    c.text((11.5, 0.65), STRUT + "oxygen and nitrogen", gap=0)


@figure("i2-13-who-goes-into-oil", size=(FULL, 3.5), aspect="auto", kind="graph",
        alt="Two graphs, one above the other: the share in the oil against pH from 0 to 9. With extractant A the curves rise at 2.75 for zinc, 3.3 for copper, 5.0 for cobalt and "
            "6.7 for nickel. With B at 1.8, 3.1, 3.6 and 4.2, much closer together.")
def goes(c):
    page(c, FULL, 3.5)
    assert abs(in_oil(5.85, HALF["A"]["Co"]) - 0.98) < 0.001 and abs(in_oil(3.9, HALF["B"]["Co"]) - 0.80) < 0.005
    for name, low, high in (("A", 5.15, 8.05), ("B", 1.25, 4.15)):
        f = Frame(c, 1.6, low, 11.6, high, (0, 9), (0, 1))
        f.axes(range(10), (0, 0.5, 1), "pH" if name == "B" else "", "share in the oil" if name == "A" else "", yl=[r"0\,\%", r"50\,\%", r"100\,\%"])
        for metal, half in HALF[name].items():
            f.curve(lambda p, h=half: in_oil(p, h), color=METALS[metal], width=2.0)
            c.circle(f.at(half, 0.5), 0.08, fill="white", color=METALS[metal], width=1.2)
        for metal, half in HALF[name].items():
            if name == "B" and metal in ("Cu", "Co"):
                continue
            v = {"A": {"Zn": 0.8, "Cu": 0.32, "Co": 0.8, "Ni": 0.32}, "B": {"Zn": 0.8, "Ni": 0.32}}[name][metal]
            u = half + 0.5 * math.log10(v / (1 - v))
            left = metal in ("Zn", "Co") if name == "A" else metal in ("Zn", "Cu")
            c.text((f.x(u) + (-0.14 if left else 0.14), f.y(v)), STRUT + FULLNAME[metal], pos="left" if left else "right", gap=0, color=METALS[metal], halo=True)
        if name == "B":
            for metal, v in (("Cu", 0.86), ("Co", 0.62)):
                u = HALF[name][metal] + 0.5 * math.log10(v / (1 - v))
                c.segment(f.at(u, v), (f.x(5.05), f.y(v)), color=METALS[metal], width=0.8, dash="dotted")
                c.text((f.x(5.1), f.y(v)), STRUT + FULLNAME[metal], pos="right", gap=0, color=METALS[metal])
        c.text((11.95, (low + high) / 2), STRUT + rf"\textbf{{{name}}}", pos="right", gap=0)


@figure("i2-13-gap-turns-the-order", size=(FULL, 2.05), aspect="auto", kind="graph",
        alt="A line of gaps from 11,000 to 16,000 per centimetre with three marks for copper: B 11,600, water 12,400, C 15,200. From water an arrow goes to the left with the word "
            "loses, another to the right with the word gains.")
def order(c):
    page(c, FULL, 2.05)
    x = lambda v: 1.0 + (v - 11000) / 5000 * 11.4
    y = 1.65
    c.segment((x(11000), y), (x(16000), y), color="ink", width=1.3)
    for v in range(11000, 16001, 1000):
        c.segment((x(v), y), (x(v), y - 0.12), color="ink", width=1.0)
        c.text((x(v), y - 0.42), STRUT + f"{v // 1000},000", gap=0)
    c.label((x(13500), y - 1.0), r"\text{gap of copper(II), }\mathrm{cm^{-1}}", pos="center", gap=0)
    for name, words, hue in (("B", "extractant B", HAND), ("water", "water", WATER_HUE), ("C", "extractant C", "#7C3AED")):
        v = COPPER_GAP[name]
        c.segment((x(v), y), (x(v), y + 1.05), color=hue, width=1.6)
        c.circle((x(v), y), 0.14, fill=tint(hue, 0.5), color=hue, width=1.3)
        c.text((x(v) - (0.25 if name == "B" else 0), y + 1.78), STRUT + rf"\textbf{{{words}}}", gap=0, color=hue)
        c.text((x(v) - (0.25 if name == "B" else 0), y + 1.33), STRUT + f"{v:,}", gap=0, color=hue)
    w = x(COPPER_GAP["water"])
    c.arrow((w - 0.1, y + 0.45), (x(COPPER_GAP["B"]) + 0.12, y + 0.45), color="#BE123C", width=1.8)
    c.text(((w + x(COPPER_GAP["B"])) / 2, y + 0.77), STRUT + "it loses", gap=0, color="#BE123C")
    c.arrow((w + 0.1, y + 0.45), (x(COPPER_GAP["C"]) - 0.12, y + 0.45), color="#15803D", width=1.8)
    c.text(((w + x(COPPER_GAP["C"])) / 2, y + 0.77), STRUT + "it gains", gap=0, color="#15803D")
    c.text((x(11700), 4.65), STRUT + "nickel last, zinc first", gap=0, color="#BE123C")
    c.text((x(14900), 4.65), STRUT + "copper first, zinc last", gap=0, color="#15803D")


@figure("i2-13-acid-takes-it-back", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Two tanks, each with water below and oil above. In the left one, at pH 5.85, cobalt goes up and two H plus come down. In the right one, with acid, cobalt goes down and two H "
            "plus go up. Above, the loaded oil goes to the right, below it the empty oil comes back to the left.")
def cycle(c):
    page(c, FULL, 2.75)
    pink = METALS["Co"]
    for x0, title, loads in ((0.4, "pH 5.85: it takes", True), (8.0, "acid: it gives", False)):
        x1, low, mid, top = x0 + 5.0, 0.35, 2.3, 4.4
        c.polygon([(x0, low), (x1, low), (x1, mid), (x0, mid)], fill=SEA_BLUE, color="light", width=0.5)
        c.polygon([(x0, mid), (x1, mid), (x1, top), (x0, top)], fill=OIL, color="light", width=0.5)
        c.path([(x0, top + 0.25), (x0, low), (x1, low), (x1, top + 0.25)], color=EDGE, width=2.2)
        c.segment((x0, mid), (x1, mid), color=EDGE, width=1.0)
        a, b = x0 + 1.35, x0 + 3.55
        held(c, (a, 3.65), "Co", pink, long=0.42)
        disc(c, (a, 1.1), "Co^{2+}", 0.36, fill=tint(pink, 0.7), hue=pink, size="scriptsize")
        ligand(c, (b - 0.55, 3.65), 90, long=0.42)
        ligand(c, (b + 0.75, 3.65), 90, long=0.42)
        disc(c, (b - 0.25, 1.1), "H^+", 0.27, fill="white", hue=ACID, size="scriptsize")
        disc(c, (b + 0.45, 1.1), "H^+", 0.27, fill="white", hue=ACID, size="scriptsize")
        up, down = (1.6, 3.15), (3.15, 1.6)
        c.arrow((a, up[0] if loads else down[0]), (a, up[1] if loads else down[1]), color=pink, width=1.8)
        c.arrow((b + 0.1, down[0] if loads else up[0]), (b + 0.1, down[1] if loads else up[1]), color=ACID, width=1.8)
        c.text((x0 + 2.5, 6.6), STRUT + rf"\textbf{{{title}}}", gap=0)
    c.arrow((5.55, 5.7), (7.85, 5.7), color="ink", width=1.8)
    c.text((6.7, 6.02), STRUT + "oil with Co", gap=0)
    c.arrow((7.85, 4.75), (5.55, 4.75), color="ink", width=1.8)
    c.text((6.7, 5.07), STRUT + "oil with HL", gap=0)
    for x in (2.9, 10.5):
        c.text((x, 5.3), STRUT + "oil", gap=0, color="mutedtext")
        c.segment((x, 5.08), (x, 4.2), color="mutedtext", width=0.7, dash="dotted")


@figure("i2-13-iron-catcher", size=(FULL, 2.95), aspect="auto", kind="molecule-3d",
        alt="An iron ion with six oxygen atoms round it, two from each of three arms. The arms are chains of carbon with a nitrogen, and all three end on one ring of six links with three "
            "nitrogen atoms.")
def catcher(c):
    page(c, FULL, 2.95)
    import numpy as np

    ring = np.array([p for k, p in CATCHER.items() if k not in CATCHER_HANDS], float)
    up = tuple(-ring.mean(0))
    atoms = turned(CATCHER, up, (0.2, 1.0, 0.1))
    lo, hi = min(p[2] for p in atoms.values()), max(p[2] for p in atoms.values())
    k = min(0.0098, 6.15 / (hi - lo))
    crystal(c, (4.7, 6.75 - k * hi), "Fe", atoms, CATCHER_BONDS, CATCHER_HANDS, 335, 4, k, r=0.17, rm=0.34, small=0.06)
    assert min(CATCHER_HANDS.values()) == 197 and max(CATCHER_HANDS.values()) == 203
    c.text((9.0, 5.9), STRUT + r"\textbf{six oxygens}", pos="right", gap=0, color=ATOM["O"])
    c.text((9.0, 5.45), STRUT + "197 to 203 pm from the iron", pos="right", gap=0)
    c.text((9.0, 4.0), STRUT + r"\textbf{three arms}", pos="right", gap=0, color="ink")
    c.text((9.0, 3.55), STRUT + "each with two of them", pos="right", gap=0)
    c.text((9.0, 2.1), STRUT + r"\textbf{one ring}", pos="right", gap=0, color=ATOM["N"])
    c.text((9.0, 1.65), STRUT + "ties the arms together", pos="right", gap=0)
    c.text((9.0, 0.5), STRUT + "without hydrogen atoms", pos="right", gap=0, color="mutedtext")


@figure("i2-13-what-no-table-foretells", size=(FULL, 2.05), aspect="auto", kind="drawing",
        alt="Two columns. Before the test you can say which atom suits which metal, whether a claw or ring helps, how many single electrons there are, and the direction of the row. You cannot say "
            "the constant to one power of ten, how long the metal stays, whether it dissolves, and what it does in a living thing.")
def table(c):
    page(c, FULL, 2.05)
    for x0, title, mark, hue, rows in ((0.2, "from a drawing", hook, "#15803D", ("which atom for which metal", "whether a claw or a ring helps", "the number of single electrons",
                                                                             "the direction of the row")),
                                       (6.95, "only from an experiment", cross, "#BE123C", ("the constant to a power of ten", "how long the metal stays",
                                                                                         "whether it dissolves in the oil", "what it does in a living thing"))):
        c.rounded_rect(x0, 0.2, x0 + 6.3, 4.95, 0.15, fill=tint(hue, 0.93), color=hue, width=1.2)
        c.text((x0 + 3.15, 4.5), STRUT + rf"\textbf{{{title}}}", gap=0, color=hue)
        for j, row in enumerate(rows):
            y = 3.6 - 0.9 * j
            mark(c, x0 + 0.5, y, 0.16)
            c.text((x0 + 0.95, y), STRUT + row, pos="right", gap=0)
