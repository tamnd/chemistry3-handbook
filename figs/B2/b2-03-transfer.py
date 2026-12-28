"""B2, Chapter 3: how the last phosphate goes to a partner, the pocket that shuts, four drawings for a check, and the page of the summary."""

import math

from _b2_03 import (
    CELLS,
    FULL,
    GIBBS,
    GREY,
    HEAT,
    INK,
    METAL,
    PHOSPHATE,
    PRICES,
    REST,
    RIGHT,
    STANDARD,
    STORE,
    Plot,
    adp,
    atom,
    atp,
    bent,
    bond,
    card,
    drop,
    figure,
    minus,
    near,
    page,
    pair,
    phosphate,
    quotient,
    rect,
    tint,
    words,
)

PARTNER = "#0F766E"


def sugar(c, x, y, r=0.38, loaded=False):
    """The partner glucose as a ring, with or without a phosphate."""
    c.polygon([(x + r * math.cos(math.radians(60 * k)), y + r * math.sin(math.radians(60 * k))) for k in range(6)], fill=tint(PARTNER, 0.8), color=PARTNER, width=1.3)
    if loaded:
        c.segment((x + 0.5 * r, y + 0.87 * r), (x + 0.95 * r, y + 1.5 * r), color=PARTNER, width=1.2)
        c.circle((x + 1.1 * r, y + 1.72 * r), 0.12, fill=PHOSPHATE, color=PHOSPHATE, width=0.8)


def wave(c, x, y, h=0.7):
    """Heat that goes up."""
    for k in range(3):
        c.path([(x + 0.28 * k + 0.08 * math.sin(2 * math.pi * t / 12), y + h * t / 24) for t in range(25)], color=HEAT, width=1.4, arrow="->")


@figure("b2-03-not-to-water", size=(FULL, 2.7), kind="drawing",
        alt="Two rows. Above: ATP and a molecule of water give ADP and phosphate, and a bar shows that the whole 30.5 kilojoules for one mole become heat. Below: ATP and a sugar "
            "give ADP and the sugar with a phosphate. Its bar has 13.8 kept in the new molecule and 16.7 that become heat.")
def two_ways(c):
    page(c, FULL, 2.7)
    kept = -PRICES["glucose 6-phosphate"]
    near(-STANDARD - kept, 16.7, 1)
    unit = 4.0 / 30.5
    for k, y in enumerate((5.15, 1.8)):
        ink = GREY if k == 0 else RIGHT
        words(c, 0.2, y + 1.2, "to water: hardly ever in a cell" if k == 0 else "to a partner: the way of the cell", ink, pos="right")
        atp(c, 0.8, y, 0.38, "")
        words(c, 1.55, y, "+")
        if k == 0:
            drop(c, 2.25, y, 60, 0.22)
        else:
            sugar(c, 2.3, y)
        c.arrow((3.0, y), (4.3, y), color=ink, width=1.8, dash="dashed" if k == 0 else "solid")
        adp(c, 5.0, y, 0.38, "")
        words(c, 5.75, y, "+")
        if k == 0:
            phosphate(c, 6.4, y, 0.14, "")
        else:
            sugar(c, 6.45, y, loaded=True)
        x = 8.4
        if k == 0:
            rect(c, x, y - 0.35, x + 30.5 * unit, y + 0.35, tint(HEAT, 0.75), HEAT, 0.9)
            words(c, x + 15.25 * unit, y, "30.5")
            words(c, x, y - 0.68, "all of it is heat, kJ/mol", HEAT, pos="right")
        else:
            rect(c, x, y - 0.35, x + kept * unit, y + 0.35, tint(PHOSPHATE, 0.6), PHOSPHATE, 0.9)
            rect(c, x + kept * unit, y - 0.35, x + 30.5 * unit, y + 0.35, tint(HEAT, 0.75), HEAT, 0.9)
            words(c, x + kept * unit / 2, y, f"{kept:g}")
            words(c, x + (kept + 30.5) * unit / 2, y, "16.7")
            words(c, x, y - 0.68, "kept", PHOSPHATE, pos="right")
            words(c, x + kept * unit + 0.05, y - 0.68, "heat", HEAT, pos="right")
        wave(c, x + 3.1, y + 0.5)


def pill(c, x, y, said, ink=GREY):
    """A piece of a molecule as a word; its left end is at x."""
    w = 0.17 * len(said) + 0.3
    c.rounded_rect(x, y - 0.27, x + w, y + 0.27, 0.13, fill=tint(ink, 0.84), color=ink, width=0.9)
    words(c, x + w / 2, y, said)
    return x + w


@figure("b2-03-in-line-transfer", size=(FULL, 3.6), kind="mechanism",
        alt="Three stages. Before: a base B, the partner R-O-H with a free pair, the last phosphate of ATP with a magnesium ion, and ADP at its right. One curved arrow goes from the "
            "free pair to phosphorus, one from the bond P-O to the oxygen of ADP, one from the base to the hydrogen, one from the bond O-H back to the oxygen. In the middle phosphorus has five partners, two of them on one "
            "line with dashed bonds. After: the partner has the phosphate, and ADP is alone.")
def in_line(c):
    page(c, FULL, 3.6)
    # before
    y = 7.0
    words(c, 0.2, 8.95, "before", GREY, pos="right")
    r, o, p, q = (1.6, y), (2.7, y), (5.2, y), (6.7, y)
    bond(c, r, o, a=0.25)
    atom(c, *r, "R", PARTNER, 0.22)
    h = (2.7, y - 0.85)
    bond(c, o, h, b=0.18)
    atom(c, *o, "O", PARTNER)
    atom(c, *h, "H", r=0.17)
    pair(c, 3.02, y, 0)
    words(c, 2.7, y - 1.85, "B", METAL)
    pair(c, 2.7, y - 1.52, 90)
    bent(c, (2.55, y - 1.5), (2.52, y - 0.95), 0.18)
    bent(c, (2.76, y - 0.52), (2.93, y - 0.2), -0.3)
    bond(c, p, q, width=1.3)
    for v in (0.82, -0.82):
        bond(c, p, (p[0], y + v), 2 if v > 0 else 1)
        atom(c, p[0], y + v, "O")
    minus(c, p[0] - 0.27, y - 0.97)
    t = (p[0] + 0.62, y + 0.62)
    bond(c, p, t)
    atom(c, *t, "O")
    minus(c, t[0] + 0.05, t[1] + 0.32)
    atom(c, *p, "P")
    c.segment((q[0] + 0.2, y), (q[0] + 0.45, y), color=INK, width=1.1)
    pill(c, q[0] + 0.45, y, "ADP", PHOSPHATE)
    atom(c, *q, "O")
    bent(c, (3.2, y + 0.12), (4.92, y + 0.1), 0.42)
    bent(c, (5.98, y - 0.1), (6.62, y - 0.3), -0.34)
    m = (6.15, y - 1.45)
    c.circle(m, 0.42, fill=tint(METAL, 0.65), color=METAL, width=1.1)
    words(c, *m, r"$\mathrm{Mg^{2+}}$", size="footnotesize")
    c.segment((p[0] + 0.2, y - 0.92), (m[0] - 0.42, m[1] + 0.15), color=METAL, width=1.0, dash="dashed")
    c.segment((7.35, y - 0.3), (m[0] + 0.36, m[1] + 0.28), color=METAL, width=1.0, dash="dashed")
    c.arrow((8.35, y), (9.05, y), color=INK, width=1.4)
    # in the middle
    words(c, 9.2, 8.95, "in the middle: five partners", GREY, pos="right")
    r, o, p, q = (9.4, y), (10.0, y), (11.05, y), (12.1, y)
    bond(c, r, o, a=0.2, b=0.18)
    bond(c, o, p, dash="dashed")
    bond(c, p, q, dash="dashed")
    for u, v in ((0.0, 0.86), (-0.42, -0.72), (0.42, -0.72)):
        bond(c, p, (p[0] + u, y + v))
        atom(c, p[0] + u, y + v, "O")
    atom(c, *r, "R", PARTNER, 0.2)
    atom(c, *o, "O", PARTNER)
    atom(c, *p, "P")
    atom(c, *q, "O")
    c.segment((q[0] + 0.2, y), (q[0] + 0.32, y), color=INK, width=1.1)
    pill(c, q[0] + 0.32, y, "ADP", PHOSPHATE)
    # after
    c.arrow((11.05, 5.45), (9.6, 3.55), color=INK, width=1.4)
    y = 2.3
    words(c, 0.2, 4.2, "after", GREY, pos="right")
    r, o, p = (2.6, y), (3.7, y), (4.95, y)
    bond(c, r, o, a=0.25)
    bond(c, o, p)
    for u, v, n in ((0.0, 0.82, 2), (0.0, -0.82, 1), (0.82, 0.0, 1)):
        bond(c, p, (p[0] + u, y + v), n)
        atom(c, p[0] + u, y + v, "O")
    minus(c, p[0] + 0.27, y - 0.97)
    minus(c, p[0] + 1.09, y + 0.17)
    atom(c, *r, "R", PARTNER, 0.22)
    atom(c, *o, "O", PARTNER)
    atom(c, *p, "P")
    words(c, 6.9, y, "+")
    q = (7.9, y)
    minus(c, q[0] - 0.28, y + 0.17)
    c.segment((q[0] + 0.2, y), (q[0] + 0.45, y), color=INK, width=1.1)
    pill(c, q[0] + 0.45, y, "ADP", PHOSPHATE)
    atom(c, *q, "O")
    words(c, 9.95, y, "+")
    words(c, 10.95, y, "B", METAL)
    bond(c, (10.95, y), (11.7, y), b=0.18)
    atom(c, 11.7, y, "H", r=0.17)


def lobe(c, x, y, side, open_by):
    """One half of the enzyme with its hinge at (x, y). side is 1 for the upper half; open_by is the angle of its lower face."""
    t = math.radians(side * open_by)
    pts = []
    for k in range(61):
        a = math.pi * k / 60
        u, v = 1.75 - 1.95 * math.cos(a), 1.75 * math.sin(a) ** 0.8
        pts.append((u, side * v))
    for u, d in ((3.3, 0.0), (2.9, 0.0), (2.55, 0.42), (1.35, 0.42), (1.0, 0.0), (0.2, 0.0)):
        pts.append((u, side * d))
    c.polygon([(x + u * math.cos(t) - v * math.sin(t), y + u * math.sin(t) + v * math.cos(t)) for u, v in pts], fill=tint("#A16207", 0.8), color="#A16207", width=1.4)


@figure("b2-03-pocket-shuts-out-water", size=(FULL, 2.7), kind="drawing",
        alt="Left: an enzyme of two halves with an open cleft like a mouth. ATP sits at the upper half, and molecules of water stand in the cleft and around. Right: a sugar has come, "
            "the two halves are shut around ATP and the sugar, and all the water is outside.")
def pocket(c):
    page(c, FULL, 2.7)
    for x, angle in ((0.75, 24), (7.9, 1.5)):
        y = 3.3
        for s in (-1, 1):
            lobe(c, x, y, s, angle)
    words(c, 2.9, 6.5, "open: no partner")
    words(c, 10.1, 6.5, "shut: the partner is in")
    t = math.radians(24)
    atp(c, 0.75 + 1.95 * math.cos(t) - 0.12 * math.sin(t), 3.3 + 1.95 * math.sin(t) + 0.0, 0.3, "")
    for u, v, w in ((2.0, 3.1, 20), (2.75, 3.35, 200), (3.4, 2.75, 100), (3.95, 3.5, -60), (2.95, 2.5, 60), (4.7, 2.9, 30), (4.8, 4.0, 160), (5.3, 3.4, 250)):
        drop(c, u, v, w, 0.14)
    c.arrow((5.7, 3.3), (4.2, 3.15), color=GREY, width=1.2, both=True)
    words(c, 5.0, 2.35, "water", GREY, pos="right")
    atp(c, 7.9 + 1.95, 3.55, 0.27, "")
    sugar(c, 7.9 + 1.95, 2.98, 0.24)
    for u, v, w in ((12.3, 3.3, 180), (12.7, 4.3, 160), (12.5, 2.3, 200), (11.9, 5.1, 230), (12.0, 1.4, 120), (13.1, 3.4, 170), (12.95, 1.5, 100)):
        drop(c, u, v, w, 0.14)
    c.arrow((6.0, 5.2), (7.2, 5.2), color=INK, width=1.6)
    words(c, 6.6, 5.55, "a sugar comes")
    words(c, 0.2, 0.45, "ATP", PHOSPHATE, pos="right")
    words(c, 13.2, 0.45, "ATP and sugar side by side", PARTNER, pos="left")


@figure("b2-03-check-the-arrows", size=(FULL, 3.6), kind="mechanism",
        alt="Four drawings, A to D, each with the partner R-O-H, a phosphate and ADP at the right. A: an arrow from phosphorus to the oxygen of the partner, and one from the bond to "
            "ADP to its oxygen. B: the partner stands above the bond to ADP, and its arrow ends at phosphorus. C: an arrow from the free pair of the partner at the left to "
            "phosphorus, and one from the bond to ADP to its oxygen. D: only the arrow from the free pair to phosphorus.")
def four(c):
    page(c, FULL, 3.6)
    for k, name in enumerate("ABCD"):
        x0, y0 = 0.15 + 6.65 * (k % 2), 4.65 - 4.55 * (k // 2)
        card(c, x0, y0, x0 + 6.5, y0 + 4.4)
        words(c, x0 + 0.4, y0 + 4.0, name, HEAT)
        y = y0 + 1.75
        p, q = (x0 + 3.5, y), (x0 + 4.75, y)
        bond(c, p, q)
        for u, v, n in ((0.0, 0.8, 2), (0.0, -0.8, 1), (-0.62, -0.62, 1)) if name == "B" else ((0.0, 0.8, 2), (0.0, -0.8, 1), (0.62, 0.62, 1)):
            bond(c, p, (p[0] + u, y + v), n)
            atom(c, p[0] + u, y + v, "O")
            if n == 1:
                minus(c, p[0] + u + (0.27 if u >= 0 else -0.27), y + v + (0.15 if v > 0 else -0.13))
        atom(c, *p, "P")
        c.segment((q[0] + 0.2, y), (q[0] + 0.42, y), color=INK, width=1.1)
        pill(c, q[0] + 0.42, y, "ADP", PHOSPHATE)
        atom(c, *q, "O")
        if name == "B":
            o, r, h = (x0 + 4.75, y + 1.45), (x0 + 5.6, y + 1.45), (x0 + 4.75, y + 2.25)
        else:
            o, r, h = (x0 + 1.4, y), (x0 + 0.55, y), (x0 + 1.4, y - 0.8)
        bond(c, o, r)
        bond(c, o, h, b=0.18)
        atom(c, *o, "O", PARTNER)
        atom(c, *r, "R", PARTNER)
        atom(c, *h, "H", r=0.17)
        if name == "B":
            pair(c, o[0] - 0.24, o[1] - 0.24, 225)
            bent(c, (o[0] - 0.38, o[1] - 0.36), (p[0] + 0.24, y + 0.2), -0.12)
        else:
            pair(c, o[0] + 0.32, y, 0)
            if name == "A":
                bent(c, (p[0] - 0.26, y + 0.14), (o[0] + 0.5, y + 0.16), -0.4)
            else:
                bent(c, (o[0] + 0.5, y + 0.12), (p[0] - 0.27, y + 0.1), 0.4)
        if name != "D":
            bent(c, (x0 + 4.12, y - 0.1), (q[0] - 0.06, y - 0.3), -0.3)


@figure("b2-03-summary-atp", size=(FULL, 3.6), kind="drawing",
        alt="Four fields. 1, why the products lie lower: charges get apart, electrons get more room, water holds two ions, a proton goes into water with nearly none. 2, how the group "
            "moves: from ATP to a partner, and not to water. 3, how far from rest: E. coli stands a factor of ten to the eight from rest. 4, the first seconds: phosphocreatine "
            "turns ADP into ATP.")
def summary(c):
    page(c, FULL, 3.6)
    heads = ("1  why the products lie lower", "2  how the group moves", "3  how far from rest", "4  the first seconds")
    for k, h in enumerate(heads):
        x0, y0 = 0.12 + 6.68 * (k % 2), 4.65 - 4.5 * (k // 2)
        card(c, x0, y0, x0 + 6.55, y0 + 4.3)
        words(c, x0 + 0.25, y0 + 3.9, h, RIGHT, pos="right")
    x, y = 0.45, 7.7
    for k, w in enumerate(("charges get apart", "electrons get more room", "water holds two ions better", "H⁺ goes into a sea at pH 7")):
        v = y - 0.72 * k
        if k == 0:
            minus(c, x + 0.08, v, 0.12)
            minus(c, x + 0.62, v, 0.12)
        elif k == 1:
            pair(c, x + 0.35, v, 90, 0.06, 0.14)
        elif k == 2:
            drop(c, x + 0.3, v, 0, 0.15)
        else:
            c.circle((x + 0.35, v), 0.16, fill="white", color="#C2410C", width=1.1)
            c.segment((x + 0.26, v), (x + 0.44, v), color="#C2410C", width=1.2)
            c.segment((x + 0.35, v - 0.09), (x + 0.35, v + 0.09), color="#C2410C", width=1.2)
        words(c, x + 1.0, v, w, pos="right")
    x, y = 6.8, 7.1
    atp(c, x + 0.75, y, 0.4, "ATP")
    sugar(c, x + 5.4, y - 0.1, 0.4, loaded=True)
    words(c, x + 5.4, y - 0.95, "partner", PARTNER)
    c.arrow((x + 1.45, y), (x + 4.7, y), color=PHOSPHATE, width=2.0)
    c.circle((x + 3.0, y + 0.3), 0.13, fill=PHOSPHATE, color=PHOSPHATE, width=0.8)
    words(c, x + 3.05, y - 0.35, "in line, water shut out", GREY)
    words(c, x + 0.25, y - 1.95, "30.5 = 13.8 kept + 16.7 heat, kJ/mol", pos="right")
    p = Plot(c, (0.6, 1.45, 6.25, 3.1), (1e-4, 1e6), (0, 1), logx=True)
    p.axes([1e-4, 1e-2, 1, 100, 1e4, 1e6], (), "quotient in mol/L", left=False)
    q = quotient(*CELLS["E. coli in glucose"])
    for v, w, ink in ((q, r"\textit{E. coli}", RIGHT), (REST, "rest", GIBBS)):
        c.segment(p.at(v, 0), p.at(v, 0.75), color=ink, width=1.8)
        words(c, p.u(v), p.v(0.75) + 0.22, w, ink)
    c.arrow(p.at(REST, 0.35), p.at(q, 0.35), color=GREY, both=True)
    words(c, p.u(math.sqrt(q * REST)), p.v(0.35) + 0.27, r"$10^8$: 48 kJ/mol")
    x, y = 6.8, 2.35
    rect(c, x + 0.5, y - 0.95, x + 1.7, y + 0.75, "#F8FAFC", STORE, 1.3)
    for k in range(4):
        c.circle((x + 0.85 + 0.5 * (k % 2), y - 0.45 + 0.6 * (k // 2)), 0.13, fill=PHOSPHATE, color=PHOSPHATE, width=0.8)
    words(c, x + 0.25, y - 1.35, "phosphocreatine", STORE, pos="right")
    c.arrow((x + 1.95, y), (x + 3.0, y), color=PHOSPHATE, width=1.8)
    adp(c, x + 3.6, y, 0.36, "ADP")
    c.arrow((x + 4.2, y), (x + 4.95, y), color=INK, width=1.4)
    atp(c, x + 5.6, y, 0.36, "ATP")
    words(c, x + 6.3, y - 1.75, "nearly empty after ten seconds", GREY, pos="left")
