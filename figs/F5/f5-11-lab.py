"""F5, Chapter 11: the lab with paper and string, two problems, and the summary."""

import numpy as np
from _f5_11 import (BAD, CHOSEN, FINE, GOOD, LOST, MENTHOL, RAW, STRUT, SUCROSE, Graph, card, layout, lines, net, page, put, strip, tags, tint, tt)

from chb.figlib import FULL, figure, molecules, table

STRING, WOOD = "#B45309", "#F3E9DC"


def disc(c, p, k, s, coin=False, r=0.36):
    """A circle of paper with its number and its letter. The coin lies beside it."""
    c.circle(p, r, fill="white", color="ink", width=1.1)
    c.label(p, rf"{k}\ \mathrm{{{s}}}", pos="center", size=FINE)
    if coin:
        c.circle((p[0] + 0.36, p[1] - 0.36), 0.19, fill=tint(CHOSEN, 0.5), color=CHOSEN, width=1.5)


def string(c, p, q, bend=0.12):
    """A string between two circles, not quite straight."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.hypot(*(q - p))
    v = np.array([-u[1], u[0]])
    c.path([p + 0.34 * u, p + (q - p) * 0.35 + bend * v, p + (q - p) * 0.65 - bend * v, q - 0.34 * u], color=STRING, width=2.2, smooth=True)


def box(c, x, y, words, digit="1"):
    c.polygon([(x, y), (x + 1.3, y), (x + 1.3, y + 1.0), (x, y + 1.0)], fill="white", color=GOOD, width=1.4)
    c.text((x + 0.22, y + 0.77), tt(digit), size=FINE, color=GOOD)
    if words:
        c.text((x + 0.72, y + 0.42), STRUT + words, size=FINE)


@figure("f5-11-lab-line-to-model", size=(FULL, 2.55), kind="drawing",
        alt="Two looks at a table. Left, after five signs of the line C1CCCC1C: four paper circles in a chain with three strings, a coin beside circle 4, and circle 1 is noted in the box of the digit 1. Right, at the end: six circles, a ring of five "
            "closed by a string from 5 to 1, circle 6 on circle 5, the box empty.")
def lab_line(c):
    page(c, FULL, 2.55)
    g = Graph("C1CCCC1C")
    five = [np.array(p) for p in ((1.3, 3.55), (1.75, 2.1), (3.2, 1.75), (4.0, 3.0), (2.75, 4.0))]
    at = [*five, np.array((3.75, 4.75))]
    for x, n, words in ((0.05, 5, "after five signs"), (6.78, 8, "at the end")):
        _, start, atoms, bonds, last, pile, held = g.steps[n - 1]
        assert not pile and start == n - 1
        card(c, x, 0.7, x + 6.6, 5.6, fill=WOOD, color="muted")
        strip(c, x + 1.3, 5.75, g.line, w=0.5, h=0.55, fills={i: tint(CHOSEN, 0.8) for i in range(n)})
        spots = [p + np.array([x, 0]) for p in at]
        for a, b, _ in g.bonds[:bonds]:
            string(c, spots[a - 1], spots[b - 1])
        for k in range(1, atoms + 1):
            disc(c, spots[k - 1], k, g.atoms[k - 1], coin=k == last)
        box(c, x + 5.05, 3.9, f"circle {held['1']}" if held else "")
        box(c, x + 5.05, 2.7, "", digit="2")
        c.text((x + 3.3, 0.3), STRUT + words)
    assert g.steps[4][2:5] == (4, 3, 4)


@figure("f5-11-lab-string-and-rings", size=(FULL, 2.35), kind="drawing",
        alt="Seven paper circles on a table for the line C1CC2CCC1C2. They hang together on six strings, from 1 to 7 in a row. Two dotted lines show where strings were, from 1 to 6 and from 3 to 7. The two strings lie beside the circles.")
def lab_strings(c):
    page(c, FULL, 2.35)
    g = Graph("C1CC2CCC1C2")
    assert (g.formula(), len(g.atoms), len(g.bonds)) == ("C7H12", 7, 8)
    pairs = [tuple(sorted(b[:2])) for b in g.bonds]
    gone = [pairs.index((1, 6)), pairs.index((3, 7))]
    assert not Graph("CCCCCCC").rings() and all(g.pieces(k) == 1 for k in gone)
    card(c, 0.1, 0.75, 13.36, 5.8, fill=WOOD, color="muted")
    at = [np.array(p) for p in ((3.0, 4.6), (1.4, 3.5), (2.4, 1.75), (5.2, 1.75), (6.7, 3.0), (5.6, 4.6), (4.2, 3.2))]
    for k, (a, b) in enumerate(pairs):
        if k in gone:
            c.segment(at[a - 1], at[b - 1], color=RAW, width=1.4, dash="dotted")
        else:
            string(c, at[a - 1], at[b - 1])
    for k, p in enumerate(at, 1):
        disc(c, p, k, "C")
    for y in (3.9, 3.0):
        c.path([(9.3, y), (9.9, y + 0.22), (10.7, y - 0.2), (11.4, y + 0.05)], color=STRING, width=2.2, smooth=True)
    c.text((10.35, 4.75), STRUT + "two strings beside it")
    c.label((10.35, 2.0), r"8 - 7 + 1 = 2", pos="center")
    c.text((6.73, 0.33), STRUT + "7 circles hang together on 6 strings")


@figure("f5-11-problem-broken-line", size=(FULL, 1.05), kind="drawing",
        alt="The line CC1CCC(C(C)C)C(O)C in 18 boxes with the places 1 to 18 under them.")
def broken(c):
    page(c, FULL, 1.05)
    line = "CC1CCC(C(C)C)C(O)C"
    assert len(line) == 18
    strip(c, 0.23, 1.1, line, w=0.722, h=0.85, places=True)


def sweet():
    g = Graph(SUCROSE)
    return g, layout(g, molecules.structure("structures/sucrose.yaml"))


@figure("f5-11-problem-sugar", size=(0.95 * FULL, 2.9), kind="drawing",
        alt="Sucrose as numbered discs and lines, without hydrogens. A ring of five on one side with the atoms 3, 4, 5, 20 and 22, and a ring of six on the other side with the atoms 9, 10, 11, 14, 16 and 18. The oxygen 8 joins atom 5 to atom 9.")
def sugar(c):
    w = 2.54 * 0.95 * FULL
    page(c, 0.95 * FULL, 2.9)
    g, p = sweet()
    at = put(p, (w / 2, 3.68), 1.13)
    wide, high = np.ptp(np.array(at), axis=0)
    assert wide < w - 1.2 and high < 6.4, (wide, high)
    in_ring = sorted({k for i in g.in_ring() for k in g.bonds[i][:2]})
    assert (len(g.bonds), len(g.in_ring()), len(in_ring)) == (24, 11, 11), in_ring
    net(c, g, at, r=0.25, numbers=tags(g, at, color="ink"))


@figure("f5-11-answer-sugar", size=(0.95 * FULL, 3.0), kind="drawing",
        alt="The table of neighbours of the 23 atoms of sucrose in three columns. For example 5 C has 4, 6 and 8 and one more ring atom, 8 O has 5 and 9, 9 C has 8, 10 and 18. Below stands: 48 entries for 24 bonds.")
def answer(c):
    w = 2.54 * 0.95 * FULL
    page(c, 0.95 * FULL, 3.0)
    g, _ = sweet()
    rows = [[f"{k} {g.atoms[k - 1]}", ", ".join(str(j) for j in sorted(g.near(k)))] for k in range(1, 24)]
    assert sum(len(g.near(k)) for k in range(1, 24)) == 48
    rows.append(["", ""])
    for j in range(3):
        table.Table(c, rows[8 * j:8 * j + 8], head=["atom", "neighbours"], widths=[1.35, 2.5], height=0.69, at=(0.2 + 4.2 * j, 7.35))
    c.text((w / 2, 0.45), STRUT + "48 entries for 24 bonds")


@figure("f5-11-summary-graphs", size=(FULL, 3.1), kind="drawing",
        alt="A map of the chapter. On top the line of menthol. An arrow goes down to two lists, atoms and bonds. From there four arrows go to four cards: the neighbours, the formula with the filled hydrogens, the rings as bonds minus atoms plus pieces, "
            "and the question whether two lines are the same molecule. Each card has the number of its section.")
def summary(c):
    page(c, FULL, 3.1)
    strip(c, 2.94, 6.95, MENTHOL, w=0.446, h=0.6)
    c.arrow((6.73, 6.8), (6.73, 5.95), color=CHOSEN, width=2.0)
    c.text((6.95, 6.38), STRUT + "a finger, a pile, a waiting place (Section 2)", pos="right", gap=0, size=FINE)
    card(c, 3.0, 4.25, 10.46, 5.9, color=CHOSEN, width=1.6, fill=tint(CHOSEN, 0.92))
    g = Graph(MENTHOL)
    c.text((4.75, 5.5), STRUT + "11 atoms")
    c.text((8.7, 5.5), STRUT + "11 bonds")
    c.text((4.75, 4.98), tt("1 C, 2 C, 3 C, ..."), size=FINE)
    c.text((8.7, 4.98), tt("1-2, 2-3, 2-4, ..."), size=FINE)
    c.text((6.73, 4.52), STRUT + "two lists, and no shape", size=FINE, color=RAW)
    assert (len(g.atoms), len(g.bonds), g.formula(), len(g.rings())) == (11, 11, "C10H20O", 1)
    cards = (("Who are my neighbours?", "4 C: 2, 5, 10", "Section 1", CHOSEN), ("Which formula?", r"$\mathrm{C_{10}H_{20}O}$", "Section 3", GOOD), ("How many rings?", "$11 - 11 + 1 = 1$", "Section 4", LOST),
             ("The same molecule?", "no difference found", "Section 5", BAD))
    assert sorted(g.near(4)) == [2, 5, 10]
    for k, (ask, get, where, colour) in enumerate(cards):
        x0 = 0.05 + 3.36 * k
        card(c, x0, 0.15, x0 + 3.28, 2.95, color=colour, width=1.4)
        words = ask.split(" ")
        half = 2 if len(words) > 2 else 1
        lines(c, x0 + 1.64, 2.5, [" ".join(words[:half]), " ".join(words[half:])], pos="center", step=0.44)
        c.text((x0 + 1.64, 1.35), STRUT + get, size=FINE, color=colour)
        c.text((x0 + 1.64, 0.55), STRUT + where, size=FINE, color=RAW)
        c.arrow((4.0 + 1.82 * k, 4.2), (x0 + 1.64, 3.02), color=colour, width=1.8)
