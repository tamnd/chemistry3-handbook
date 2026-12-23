"""F5, Chapter 11, Section 5: one molecule from many lines, numbers that spread, and what they do not find."""

import math

import numpy as np
from _f5_11 import (BAD, CHOSEN, FINE, GOOD, LOST, RAW, STRUT, Graph, bare, beside, card, code, cross, layout, lines, net, page, put, ring, row, strip, tags, tick,
                    tint, tt)

from chb.figlib import FULL, figure, molecules

BRANCH = Graph("CC(C)CC")
WINGS = layout(BRANCH, molecules.structure("structures/2-methylbutane.yaml"))
assert BRANCH.formula() == "C5H12"


@figure("f5-11-four-lines-one-molecule", size=(FULL, 1.8), kind="drawing",
        alt="Four cards with four lines for ethanol: CCO, OCC, C(O)C and C(C)O. Under each line stands the same chain of carbon, carbon and oxygen, with other numbers: 1 2 3, then 3 2 1, then 3 1 2, then 2 1 3.")
def four(c):
    page(c, FULL, 1.8)
    for k, line in enumerate(("CCO", "OCC", "C(O)C", "C(C)O")):
        g = Graph(line)
        x = 0.08 + 3.36 * k
        card(c, x, 0.1, x + 3.22, 4.4, fill="#FBFCFD")
        w = 0.5
        strip(c, x + 1.61 - w * len(line) / 2, 3.45, line, w=w, h=0.6)
        middle = next(j for j in (1, 2, 3) if len(g.near(j)) == 2)
        oxygen = g.atoms.index("O") + 1
        end = 6 - middle - oxygen
        at = [None] * 3
        for j, p in ((end, (x + 0.6, 1.55)), (middle, (x + 1.61, 2.15)), (oxygen, (x + 2.62, 1.55))):
            at[j - 1] = np.array(p)
        net(c, g, at, r=0.27, numbers={end: (str(end), 270), middle: (str(middle), 270), oxygen: (str(oxygen), 270)})
        c.text((x + 1.61, 0.45), STRUT + ("the numbers are others" if k else "atoms from left to right"), size=FINE, color=RAW)


@figure("f5-11-work-grows", size=(0.95 * FULL, 2.7), kind="plot",
        alt="A plot. To the right the number of atoms n from 0 to 30, upwards the number of ways to pair them on a scale with the lines 1, 10 to the 12, 10 to the 24 and 10 to the 36. The points rise ever more steeply: 3.6 million at 10 atoms, about 2 times "
            "10 to the 18 at 20, about 3 times 10 to the 29 at 28, the size of cholesterol.")
def grows(c):
    w = 2.54 * 0.95 * FULL
    page(c, 0.95 * FULL, 2.7)
    x0, y0, ax, ay = 1.7, 1.15, (w - 2.5) / 30, 4.9 / 36

    def at(n, v):
        return x0 + ax * n, y0 + ay * math.log10(v)

    for e in (0, 12, 24, 36):
        y = y0 + ay * e
        c.segment((x0, y), (x0 + 30 * ax, y), color="light" if e else "ink", width=0.9)
        c.label((x0 - 0.15, y), "1" if e == 0 else rf"10^{{{e}}}", pos="left", gap=0)
    for n in range(0, 31, 5):
        c.segment((x0 + ax * n, y0), (x0 + ax * n, y0 - 0.1), color="ink", width=0.9)
        c.label((x0 + ax * n, y0 - 0.38), str(n), pos="center")
    c.segment((x0, y0), (x0, y0 + 36 * ay), color="ink", width=0.9)
    c.label((x0 + 15 * ax, 0.25), r"\mathrm{atoms\ in\ each\ molecule,}\ n", pos="center")
    c.text((x0 + 0.15, y0 + 36 * ay + 0.35), STRUT + "ways to pair the atoms", pos="right", gap=0)
    pts = [at(n, math.factorial(n)) for n in range(1, 31)]
    for p in pts:
        c.circle(p, 0.06, n=20, fill=CHOSEN, color=CHOSEN)
    assert math.factorial(10) == 3628800 and f"{math.factorial(20):.1e}" == "2.4e+18" and f"{math.factorial(28):.0e}" == "3e+29"
    for n, words, dx, dy in ((3, r"3\ \mathrm{atoms:}\ 6", 0.1, 1.1), (10, r"10\ \mathrm{atoms:}\ 3{,}628{,}800", -0.3, 1.25), (20, r"20\ \mathrm{atoms:}\ 2 \times 10^{18}", 0.6, -1.0),
                             (28, r"\mathrm{cholesterol,}\ 28{:}\ 3 \times 10^{29}", -3.1, 0.75)):
        p = at(n, math.factorial(n))
        q = (p[0] + dx, p[1] + dy)
        c.segment(p, (q[0], q[1] + (0.22 if dy < 0 else -0.22)), color=LOST, width=1.0)
        c.circle(p, 0.11, n=24, fill="white", color=LOST, width=1.6)
        c.label(q, words, pos="center", color=LOST)


@figure("f5-11-numbers-that-spread", size=(FULL, 2.35), kind="drawing",
        alt="2-Methylbutane four times, with a number in each of its five discs. Start: 1, 3, 1, 2, 1. After one round: 3, 4, 3, 4, 2. After two rounds: 4, 10, 4, 6, 4. After three rounds: 10, 14, 10, 14, 6. The two ends beside the branch, atoms 1 and 3, have the "
            "same number each time and a blue ring.")
def spread(c):
    page(c, FULL, 2.35)
    rounds = BRANCH.rounds(3)
    assert rounds == [[1, 3, 1, 2, 1], [3, 4, 3, 4, 2], [4, 10, 4, 6, 4], [10, 14, 10, 14, 6]]
    for k, numbers in enumerate(rounds):
        x, y = 3.4 + 6.7 * (k % 2), 4.55 - 2.95 * (k // 2)
        at = put(WINGS, (x + 0.55, y), 1.15)
        for a, b, _ in BRANCH.bonds:
            c.segment(at[a - 1], at[b - 1], color=RAW, width=1.8)
        for j, p in enumerate(at, 1):
            twin = j in (1, 3)
            c.circle(p, 0.33, fill=tint(CHOSEN, 0.8) if twin else "white", color=CHOSEN if twin else "ink", width=1.6 if twin else 1.0)
            c.text(p, STRUT + str(numbers[j - 1]))
        c.text((x - 3.2, y + 0.85), STRUT + ("start" if not k else f"round {k}"), pos="right", gap=0, color=RAW)
    at = put(WINGS, (3.95, 4.55), 1.15)
    for j, a in ((1, 90), (3, 270), (2, 90), (4, 270), (5, 90)):
        c.text(beside(at[j - 1], outside(at, j, a), 0.56), STRUT + f"atom {j}" if j in (1, 3) else "", size=FINE, color=CHOSEN)
    c.segment((6.73, 0.2), (6.73, 5.8), color="light", width=1.0)
    c.segment((0.2, 3.02), (13.26, 3.02), color="light", width=1.0)


def outside(at, j, angle):
    return angle


@figure("f5-11-same-numbers-other-molecule", size=(FULL, 2.45), kind="drawing",
        alt="Left, two rings of six carbons that share a side. Right, two rings of five carbons joined by one bond. Both have ten atoms and eleven bonds, and in both the two atoms with three neighbours carry a 3 and the others a 2. Bonds in rings are blue; the "
            "bond between the two rings on the right is grey and broken.")
def same_numbers(c):
    page(c, FULL, 2.45)
    a, b = Graph("C1CCC2CCCCC2C1"), Graph("C1CCCC1C1CCCC1")
    for n in range(1, 11):
        assert sorted(a.rounds(n)[-1]) == sorted(b.rounds(n)[-1])
    assert (a.formula(), b.formula(), len(a.in_ring()), len(b.in_ring())) == ("C10H18", "C10H18", 11, 10)
    p = layout(a, molecules.structure("structures/decalin.yaml"))
    right, left = ring(5, (8.55, 3.55), 1.0, start=0), ring(5, (11.65, 3.55), 1.0, start=180)
    q = [*right[1:], right[0], *left]
    for g, at, words in ((a, put(p, (3.3, 3.55), 1.12), "11 bonds in rings"), (b, q, "10 bonds in rings, 1 between them")):
        inside = g.in_ring()
        net(c, g, at, r=0.25, letters=False, colours={k: CHOSEN if k in inside else LOST for k in range(11)}, widths={k: 2.8 for k in range(11)}, dashes={k: "dashed" for k in range(11) if k not in inside})
        for k, spot in enumerate(at, 1):
            n = len(g.near(k))
            c.text(spot, STRUT + str(n), size=FINE)
        x = 3.3 if g is a else 10.1
        c.text((x, 1.35), STRUT + words)
        c.label((x, 0.8), r"\mathrm{C_{10}H_{18}}", pos="center")
    c.text((6.73, 0.25), STRUT + "In each disc stands the number of neighbours.", size=FINE, color=RAW)


@figure("f5-11-same-formula-other-graph", size=(FULL, 2.1), kind="drawing",
        alt="Ethanol and dimethyl ether as chains of three discs with the numbers of their neighbours, 1, 2 and 1. Three rows compare them. Formula: C2H6O and C2H6O, no difference. Numbers: 1, 1, 2 and 1, 1, 2, no difference. Symbols with numbers: C1, C2, O1 and C1, C1, O2, "
            "different.")
def same_formula(c):
    page(c, FULL, 2.1)
    a, b = Graph("CCO"), Graph("COC")
    label = [sorted(s + str(n) for s, n in zip(g.atoms, g.rounds(0)[0], strict=True)) for g in (a, b)]
    assert label == [["C1", "C2", "O1"], ["C1", "C1", "O2"]] and a.formula() == b.formula() == "C2H6O"
    for x, g, name in ((5.35, a, "ethanol"), (9.35, b, "dimethyl ether")):
        at = [np.array(p) for p in ((x - 1.05, 3.9), (x, 4.4), (x + 1.05, 3.9))]
        net(c, g, at, r=0.28, numbers={1: ("1", 270), 2: ("2", 270), 3: ("1", 270)})
        c.text((x, 5.0), STRUT + name)
    rows = (("formula", r"\mathrm{C_2H_6O}", r"\mathrm{C_2H_6O}", False), ("numbers, sorted", "1,\\ 1,\\ 2", "1,\\ 1,\\ 2", False),
            ("symbols with numbers", ",\\ ".join(r"\mathrm{" + s + "}" for s in label[0]), ",\\ ".join(r"\mathrm{" + s + "}" for s in label[1]), True))
    for k, (what, left, right, differ) in enumerate(rows):
        y = 2.55 - 0.85 * k
        colour = BAD if differ else RAW
        c.segment((0.2, y + 0.42), (13.26, y + 0.42), color="light", width=0.9)
        c.text((0.3, y), STRUT + what, pos="right", gap=0)
        c.label((5.35, y), left, pos="center")
        c.label((7.35, y), r"\neq" if differ else "=", pos="center", color=colour)
        c.label((9.35, y), right, pos="center")
        c.text((11.35, y), STRUT + ("different" if differ else "no difference"), pos="right", gap=0, color=colour)


@figure("f5-11-error-one-line-one-molecule", size=(0.95 * FULL, 2.2), kind="drawing",
        alt="Two texts, CCO and OCC. Above, a program compares the letters and says: different. A cross stands beside it. Below, both texts go through the reader into one graph of carbon, carbon and oxygen, and the comparison says: the same. A tick stands beside it.")
def one_line(c):
    w = 2.54 * 0.95 * FULL
    page(c, 0.95 * FULL, 2.2)
    for y, line in ((4.45, "CCO"), (1.35, "OCC")):
        strip(c, 0.35, y - 0.3, line, w=0.6, h=0.7)
    c.path([(1.25, 4.0), (1.25, 2.0)], color=BAD, width=1.8, arrow="<->")
    lines(c, 1.5, 3.2, ["The texts differ:", "two molecules?"], step=0.45, color=BAD)
    cross(c, 4.75, 2.98, r=0.2)
    c.path([(2.4, 4.5), (5.3, 4.5), (6.35, 3.65)], color=GOOD, width=1.8, arrow="->")
    c.path([(2.4, 1.4), (5.3, 1.4), (6.35, 2.25)], color=GOOD, width=1.8, arrow="->")
    c.text((3.85, 4.8), STRUT + "read it", color=GOOD)
    c.text((3.85, 1.7), STRUT + "read it", color=GOOD)
    card(c, 6.5, 1.75, 10.3, 4.15, color=GOOD, width=1.4)
    g = Graph("CCO")
    net(c, g, [np.array(p) for p in ((7.35, 2.7), (8.4, 3.25), (9.45, 2.7))], r=0.3)
    c.text((8.4, 1.35), STRUT + "one graph")
    tick(c, 11.6, 3.4, r=0.24)
    c.text((11.6, 2.75), STRUT + "the same", color=GOOD)
    assert sorted(Graph("OCC").atoms) == sorted(g.atoms) and w > 12.5


@figure("f5-11-check-same", size=(0.95 * FULL, 2.75), kind="drawing",
        alt="Three pairs of drawings of points and lines. A: a chain with a branch at its left end, and a chain with a branch at its right end, five carbons each. B: a chain of five with a branch at the second carbon, and a chain of five with a branch at the third. C: a ring of "
            "six with a methyl group and an OH group, one corner between them, and the same ring with the two groups on the other side.")
def check(c):
    w = 2.54 * 0.95 * FULL
    page(c, 0.95 * FULL, 2.75)
    s, h = 0.85, 0.48

    def chain(n, branch, x, y, down=1):
        g = Graph("C" * branch + "(C)" + "C" * (n - branch))
        at, k = [None] * len(g.atoms), 0
        for j in range(1, len(g.atoms) + 1):
            if j != branch + 1:
                at[j - 1] = np.array([x + s * k, y + (h if k % 2 else 0) * down])
                k += 1
        up = 90 if (branch - 1) % 2 == (0 if down < 0 else 1) else 270
        at[branch] = beside(at[branch - 1], up, 0.95)
        return g, at

    xs = (w / 6 - 0.2, w / 2 - 0.2, 5 * w / 6 - 0.1)
    a1, p1 = chain(4, 2, xs[0] - 1.3, 5.0)
    a2, p2 = chain(4, 3, xs[0] - 1.3, 1.75, -1)
    b1, q1 = chain(5, 2, xs[1] - 1.7, 5.0)
    b2, q2 = chain(5, 3, xs[1] - 1.7, 1.75, -1)
    assert [g.formula() for g in (a1, a2, b1, b2)] == ["C5H12", "C5H12", "C6H14", "C6H14"]
    for r in range(1):
        assert sorted(a1.rounds(2)[2]) == sorted(a2.rounds(2)[2]) and sorted(b1.rounds(1)[1]) != sorted(b2.rounds(1)[1])
    for g, at in ((a1, p1), (a2, p2), (b1, q1), (b2, q2)):
        net(c, g, at, r=0.13, letters=False)
    ring_ = Graph("CC1CCCC(O)C1")
    for y, start, way, methyl, oxygen in ((5.05, 150, -1, 150, 30), (1.95, 330, -1, 330, 210)):
        hexa = ring(6, (xs[2], y), 0.78, start=start, way=way)
        at = [beside(hexa[0], methyl, 0.8), *hexa[:5], beside(hexa[4], oxygen, 0.8), hexa[5]]
        bare(c, ring_, at)
    for x, name in zip(xs, "ABC", strict=True):
        c.text((x, 0.35), STRUT + name)
    for x in (w / 3 - 0.1, 2 * w / 3 - 0.1):
        c.segment((x, 0.3), (x, 6.7), color="light", width=1.0)
