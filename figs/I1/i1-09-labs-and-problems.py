"""I1, Chapter 9: the figures of the two labs, of the summary and of the problems."""


import numpy as np
from chb.figlib import FULL, figure, table
from chb.figlib import physics as ph

from _i1_09 import (
    DATA,
    FINE,
    MARK,
    ROCK,
    P,
    ball_cage,
    ce,
    flat,
    page,
    pair,
    panel,
    rect,
    tint,
)

COLOURS = "real"   # dark mode of the site keeps them

p_, o_, h_, n_ = (r"\mathrm{%s}" % s for s in "POHN")


@figure("i1-09-lab-clay-tetrahedron", size=(FULL, 2.6), kind="drawing",
        alt="Three models of clay balls and sticks. Left, a finished tetrahedron of four balls with six sticks. Middle, a triangle that lies "
            "flat on the table, and above it a fourth ball with three sticks that point down, with an arrow. Right, the cage of the oxide: four "
            "large balls and, on the six edges, six small ones.")
def clay(c):
    page(c, FULL, 2.6)
    for x0, x1 in ((0.1, 4.0), (4.2, 8.9), (9.1, 13.36)):
        panel(c, x0, 0.1, x1, 6.5)
    ball_cage(c, (2.05, 3.2), 0.0125, "P4", rp=0.5, turn=24, tilt=17, stick=3.0)
    base = [np.array(q) for q in ((5.15, 1.25), (7.95, 1.25), (6.85, 2.35))]
    top = np.array([6.6, 5.0])
    for i, j in ((0, 1), (1, 2), (0, 2)):
        c.segment(base[i], base[j], color="#A9825A", width=3.0)
    for i in (2, 0, 1):
        c.circle(base[i], 0.46, fill=tint(P, 0.8), width=0.9)
        u = base[i] - top
        u = u / np.linalg.norm(u)
        c.segment(top + 0.3 * u, top + 1.55 * u, color="#A9825A", width=3.0)
    c.circle(top, 0.46, fill=tint(P, 0.8), width=0.9)
    c.arrow((8.3, 5.2), (8.3, 3.4), color=MARK, width=2.2)
    ball_cage(c, (11.23, 3.2), 0.0098, "P4O6", rp=0.45, ro=0.3, turn=24, tilt=17, stick=3.0)


@figure("i1-09-data-phosphate-label", size=(0.75 * FULL, 2.6), kind="drawing",
        alt="A white sack with a printed label. Large: 16-16-8. Below, a list: total nitrogen, N, 16 percent; available phosphate, P2O5, 16 "
            "percent; soluble potash, K2O, 8 percent. Net weight 50 kg.")
def label(c):
    w = 2.54 * 0.75 * FULL
    page(c, 0.75 * FULL, 2.6)
    c.polygon([(0.5, 0.15), (w - 0.5, 0.15), (w - 0.25, 3.2), (w - 0.5, 6.1), (w - 0.35, 6.45), (0.35, 6.45), (0.5, 6.1), (0.25, 3.2)], fill="#F6F3EA", width=1.1)
    c.segment((0.5, 6.1), (w - 0.5, 6.1), color="muted", width=0.9, dash="dashed")
    rect(c, 1.1, 0.5, w - 1.1, 5.8, fill="white", color="ink", width=0.9)
    rect(c, 1.1, 4.2, w - 1.1, 5.8, fill="#2F6B3A", color="ink", width=0.9)
    c.label((w / 2, 5.0), r"\mathbf{16\text{-}16\text{-}8}", pos="center", gap=0, size="Large", color="white")
    for i, (name, sign, v) in enumerate((("total nitrogen", r"\mathrm{N}", 16), ("available phosphate", ce("P2O5"), 16), ("soluble potash", ce("K2O"), 8))):
        y = 3.65 - 0.72 * i
        c.text((1.35, y), name, pos="right", gap=0, size="small")
        c.label((5.9, y), sign, pos="center", gap=0, size="small")
        c.label((w - 1.35, y), rf"{v}\,\%", pos="left", gap=0, size="small")
        c.segment((1.35, y - 0.36), (w - 1.35, y - 0.36), color="muted", width=0.5)
    c.text((1.35, 1.1), "net weight", pos="right", gap=0, size="small")
    c.label((w - 1.35, 1.1), r"50\text{ kg}", pos="left", gap=0, size="small")


@figure("i1-09-summary-n-and-p", size=(FULL, 2.75), kind="drawing",
        alt="A table with two columns, nitrogen and phosphorus. Bonds of the atom: one triple bond, 945 kJ/mol; three single bonds, 200 each. "
            "The element: a gas of pairs; cages, nets and sheets. Reacts with oxygen: hardly, and takes in heat; easily, and gives off heat. "
            "Oxides: small molecules, NO and NO2; cages, P4O6 and P4O10. The acid: HNO3, one proton, takes electrons; H3PO4, three protons, "
            "hardly takes any. Where it comes from: air; rock.")
def summary(c):
    page(c, FULL, 2.75)
    num = DATA.numbers()
    assert round(num["N#N"]) == 945 and round(num["P-P in P4"]) == 200 and num["NO"] > 0 > num["burn P4"]
    rows = [["one triple bond, $945$ kJ/mol", "three single bonds, $200$ each"], ["a gas of pairs", "cages, nets and sheets"],
            ["hardly, and takes in heat", "easily, and gives off heat"],
            [f"small molecules, ${ce('NO')}$, ${ce('NO2')}$", f"cages, ${ce('P4O6')}$, ${ce('P4O10')}$"],
            [f"${ce('HNO3')}$, one proton", f"${ce('H3PO4')}$, three protons"], ["air", "rock"]]
    left = ["the atom likes", "the element", "with oxygen", "the oxides", "the acid", "comes from"]
    t = table.Table(c, rows, at=(3.0, 6.65), head=["nitrogen", "phosphorus"], left=left, widths=[5.15, 5.15], height=0.92)
    assert t.bottom > 0.1


@figure("i1-09-problem-four-acids", size=(FULL, 3.4), kind="structure",
        alt="Four formulas. a: N in the middle with one double bond to O, one single bond to O and one group O-H. b: P with one double bond to "
            "O, two groups O-H and one H. c: P with one double bond to O and three groups O-H. d: two P joined by one O, each with one double "
            "bond to O and two groups O-H.")
def acids(c):
    page(c, FULL, 3.4)
    k = 1.0

    def unit(x, y, hands):
        atoms, bonds = {"p": (x, y, p_), "o": (x, y + 1.05 * k, o_)}, [("p", "o", 2)]
        for i, (what, (dx, dy)) in enumerate(zip(hands, ((-1.05, 0), (0, -1.05), (1.05, 0)), strict=True)):
            q = (x + dx, y + dy)
            atoms[f"q{i}"] = (*q, h_ if what == "H" else o_)
            bonds.append(("p", f"q{i}", 1))
            if what == "OH":
                s = -1 if dx < 0 else 1
                atoms[f"h{i}"] = (q[0] + 0.85 * s, q[1], h_)
                bonds.append((f"q{i}", f"h{i}", 1))
        flat(c, atoms, bonds)

    for name, at in (("a", (0.3, 8.2)), ("b", (6.6, 8.2)), ("c", (0.3, 3.65)), ("d", (5.6, 3.65))):
        c.label(at, name, pos="center", gap=0, size="large")
    x, y = 2.9, 6.5
    flat(c, {"n": (x, y, n_ + r"^{+}"), "o": (x, y + 1.05, o_), "m": (x - 0.95, y - 0.65, o_ + r"^{-}"), "q": (x + 0.95, y - 0.65, o_), "h": (x + 1.8, y - 0.65, h_)},
         [("n", "o", 2), ("n", "m", 1), ("n", "q", 1), ("q", "h", 1)], back=0.27)
    unit(9.4, 6.5, ("OH", "OH", "H"))
    unit(2.9, 2.0, ("OH", "OH", "OH"))
    unit(8.2, 2.0, ("OH", "OH", "O"))
    x = 10.3
    flat(c, {"b": (x - 1.05, 2.0, ""), "p": (x, 2.0, p_), "o": (x, 3.05, o_), "d": (x, 0.95, o_), "e": (x + 0.85, 0.95, h_), "r": (x + 1.05, 2.0, o_),
             "s": (x + 1.9, 2.0, h_)}, [("b", "p", 1), ("p", "o", 2), ("p", "d", 1), ("d", "e", 1), ("p", "r", 1), ("r", "s", 1)])


@figure("i1-09-problem-p4-and-n2", size=(0.85 * FULL, 1.9), kind="structure",
        alt="Two ball models. Left, P4: four orange balls at the corners of a tetrahedron, joined by six sticks. Right, N2: two blue balls joined "
            "by three sticks side by side.")
def models(c):
    page(c, 0.85 * FULL, 1.9)
    ball_cage(c, (3.1, 2.65), 0.0125, "P4", rp=0.42, stick=3.0)
    pair(c, (8.2, 2.65), "N", r=0.48, d=1.9, turn=0, bonds=3, gap=0.2)
    c.label((3.1, 0.35), ce("P4"), pos="center", gap=0)
    c.label((8.2, 0.35), ce("N2"), pos="center", gap=0)


@figure("i1-09-problem-tube-in-ice", size=(0.8 * FULL, 2.2), kind="drawing",
        alt="Three equal closed glass tubes with a brown gas. a is the darkest, b is nearly without colour, and c is between the two.")
def tubes(c):
    page(c, 0.8 * FULL, 2.2)
    for x, name, t in ((1.9, "a", 0.72), (5.38, "b", 0.08), (8.86, "c", 0.3)):
        c.rounded_rect(x - 0.7, 0.95, x + 0.7, 5.35, 0.65, fill=tint("#9A3B12", t), width=1.4)
        c.path([(x - 0.45, 1.75), (x - 0.45, 4.6)], color="white", width=1.8)
        c.label((x, 0.4), name, pos="center", gap=0)


RIVER = ((0, 20), (10, 25), (20, 60), (30, 58), (40, 140), (50, 90))


@figure("i1-09-problem-river-samples", size=(0.95 * FULL, 2.7), kind="graph",
        alt="Six points of the phosphorus in the water of a river in micrograms per litre. At 0 km 20, at 10 km 25, at 20 km 60, at 30 km 58, at "
            "40 km 140, at 50 km 90.")
def river(c):
    page(c, 0.95 * FULL, 2.7)
    f = ph.Frame(c, (0, 54), (0, 160), box=(1.3, 1.15, 12.4, 5.95))
    f.axes("", "", "", "", xticks=range(0, 51, 10), yticks=(0, 50, 100, 150), over=0.2)
    c.label((0.35, 6.45), r"\text{phosphorus in the water }(\text{\textmu g/L})", pos="right", gap=0, size=FINE)
    c.text((6.85, 0.2), "kilometres from the spring", pos="center", gap=0, size=FINE)
    c.path([f(*q) for q in RIVER], color="#5B9BC8", width=1.2, dash="dashed")
    for x, v in RIVER:
        c.circle(f(x, v), 0.13, fill=P, width=0.8)
        c.label(f(x, v), str(v), pos="above", gap=7, size="small", halo=True)


@figure("i1-09-problem-three-graphs", size=(FULL, 2.7), kind="graph",
        alt="Three graphs of years of rock. a: two points, 2009 at 101 and 2010 at 369, and a line through them that goes on steeply upward. b: "
            "nine points from 1999 to 2024 on an axis from 0 to 400, no line. c: points from 2010 to 2024 joined by a line, on an axis from 280 "
            "to 380, so that the line falls from the top nearly to the bottom.")
def graphs(c):
    page(c, FULL, 2.7)
    pts = [(y, left / made) for y, made, left in ROCK]
    assert [round(v) for _, v in pts[2:4]] == [101, 369]
    a = ph.Frame(c, (2008.5, 2012), (0, 900), box=(0.95, 0.95, 4.2, 5.75))
    a.axes("", "", "", "", xticks=(2009, 2010, 2011), yticks=(0, 300, 600, 900), over=0.12)
    two = pts[2:4]
    slope = two[1][1] - two[0][1]
    c.arrow(a(*two[0]), a(2011.9, two[0][1] + 2.9 * slope), color=MARK, width=2.4)
    b = ph.Frame(c, (1997, 2027), (0, 400), box=(5.5, 0.95, 8.75, 5.75))
    b.axes("", "", "", "", xticks=(2000, 2010, 2020), yticks=(0, 100, 200, 300, 400), over=0.12)
    d = ph.Frame(c, (2008.5, 2026), (280, 380), box=(10.05, 0.95, 13.25, 5.75))
    d.axes("", "", "", "", xticks=(2010, 2020), yticks=(280, 300, 320, 340, 360, 380), over=0.12)
    late = pts[3:]
    c.path([d(*q) for q in late], color=MARK, width=2.4)
    for frame, some in ((a, two), (b, pts), (d, late)):
        for q in some:
            c.circle(frame(*q), 0.09, fill=P, width=0.7)
    for x, name in ((0.95, "a"), (5.5, "b"), (10.05, "c")):
        c.label((x + 1.6, 6.45), name, pos="center", gap=0)
