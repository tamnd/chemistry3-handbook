"""B2, Chapter 8, Section 2: the door of the mitochondrion, the four acts, the same acts in the cycle, and the mark at the end of a chain."""

from _b2_08 import (ACCENT, COA, FAT, FULL, LABEL, RIGHT, SMALL, WATER, chain, cut_line, figure, mol, page, panel, say, tint, tray)
from chb.figlib import BACK


def membrane(c, y, words, gate=None):
    """A membrane across the page: two rows of heads with tails between them, and an open place at gate."""
    c.polygon([(0.15, y - 0.27), (13.3, y - 0.27), (13.3, y + 0.27), (0.15, y + 0.27)], fill=tint(FAT, 0.9), color=None, layer=BACK)
    for k in range(66):
        x = 0.25 + 0.2 * k
        if gate and abs(x - gate) < 0.88:
            continue
        for s in (-1, 1):
            c.circle((x, y + 0.24 * s), 0.07, fill=tint(FAT, 0.5), color=FAT, width=0.4)
    if gate:
        for s in (-1, 1):
            c.rounded_rect(gate + 0.8 * s - 0.17, y - 0.42, gate + 0.8 * s + 0.17, y + 0.42, 0.12, fill=tint(ACCENT, 0.7), color=ACCENT, width=1.1)
    say(c, 0.2, y + 0.55, words, "right", "mutedtext", SMALL)


@figure("b2-08-door-of-the-mitochondrion", size=(FULL, 3.4), kind="mechanism",
        alt="A long chain with coenzyme A stands above the outer membrane. Between the two membranes it is on carnitine. It passes a gate in the inner membrane with it. Inside it has coenzyme A again. A dashed arrow leads carnitine back out through the same gate.")
def door(c):
    page(c, FULL, 3.4)
    x = 6.6
    membrane(c, 6.0, "outer membrane")
    membrane(c, 3.05, "inner membrane", 7.95)
    say(c, 0.2, 8.3, "in the water of the cell", "right", "mutedtext", SMALL)
    say(c, 0.2, 2.2, "in the mitochondrion", "right", "mutedtext", SMALL)
    chain(c, x, 7.65, 12, b=0.5, size="")
    chain(c, x, 4.65, 12, b=0.5, size="", end="carnitine")
    chain(c, x, 1.2, 12, b=0.5, size="")
    c.arrow((7.6, 6.95), (7.6, 5.1), color=ACCENT, width=1.8)
    c.arrow((7.6, 4.1), (7.6, 1.6), color=ACCENT, width=1.8)
    say(c, 8.0, 6.62, COA + " goes, carnitine comes", "right", size=SMALL)
    say(c, 8.75, 2.3, "carnitine goes, " + COA + " comes", "right", size=SMALL)
    c.path([(8.35, 1.95), (8.35, 4.15)], color=ACCENT, width=1.5, dash="dashed", arrow="->")
    say(c, 9.1, 3.75, "carnitine goes out again", "right", ACCENT, SMALL)
    say(c, 7.4, 0.45, "ready for the four acts", "right", "mutedtext", SMALL)


@figure("b2-08-four-acts", size=(FULL, 2.6), kind="mechanism",
        alt="Five pictures of a chain on coenzyme A. At the start all carbon atoms after the C=O are CH2. Act 1: a trans double bond between carbon atoms 2 and 3, and a square tray is full. Act 2: OH at carbon atom 3, water has come. Act 3: a C=O at carbon atom 3, and a round tray is full. Act 4: acetyl coenzyme A and a chain that is two carbon atoms shorter and sits on a new coenzyme A.")
def acts(c):
    page(c, FULL, 2.6)
    w, h = 4.3, 3.1
    for k, (t, how) in enumerate((("before", {}), ("act 1: take two H", {"double": 2}), ("act 2: add water", {"oh": 3}))):
        x0 = 0.1 + 4.48 * k
        panel(c, x0, 3.4, x0 + w, 3.4 + h, t)
        chain(c, x0 + 2.85, 4.65, 8, b=0.43, numbers=(1, 2, 3), **how)
    tray(c, 5.6, 3.85, True, True, 0.22, "")
    say(c, 5.95, 3.83, r"$\mathrm{FADH_2}$", "right", size=SMALL)
    say(c, 12.75, 5.55, r"$\mathrm{H_2O}$", color=WATER)
    c.arrow((12.35, 5.45), (11.35, 5.35), color=WATER, width=1.1)
    panel(c, 0.1, 0.1, 0.1 + w, 0.1 + h, "act 3: take two H")
    p = chain(c, 2.95, 1.35, 8, b=0.43, keto=3, numbers=(1, 2, 3))
    cut_line(c, p, 2, 0.4)
    tray(c, 1.0, 0.55, True, False, 0.22, "")
    say(c, 1.35, 0.53, "NADH", "right", size=SMALL)
    panel(c, 4.58, 0.1, 13.36, 0.1 + h, "act 4: a new " + COA + " cuts")
    chain(c, 7.75, 1.35, 6, b=0.43, numbers=(1,))
    chain(c, 11.35, 1.35, 2, b=0.43)
    say(c, 9.55, 1.3, "+")
    say(c, 7.4, 0.45, "two carbon atoms shorter", size=SMALL, color="mutedtext")
    say(c, 11.6, 0.45, "acetyl group", size=SMALL, color="mutedtext")
    for x in (4.49, 8.97):
        c.arrow((x - 0.33, 3.75), (x + 0.33, 3.75), color=RIGHT, width=1.6)


@figure("b2-08-same-three-acts", size=(FULL, 2.4), kind="mechanism",
        alt="Two rows of four molecules. Above: succinate, fumarate, malate, oxaloacetate. Below: a chain on coenzyme A, the same chain with a double bond, with an OH, and with a C=O at carbon atom 3. Between the first and the second a square tray fills in both rows, then water comes in, then a round tray fills.")
def same(c):
    page(c, FULL, 2.4)
    xs = (1.75, 5.05, 8.35, 11.65)
    for y0, y1 in ((2.95, 6.0), (0.1, 2.8)):
        panel(c, 0.1, y0, 13.36, y1)
    for x, name in zip(xs, ("succinate", "fumarate", "malate", "oxaloacetate"), strict=True):
        mol(c, name, x, 4.4, bond=0.5)
        say(c, x, 3.2, name, size=SMALL, color="mutedtext")
    for x, how in zip(xs, ({}, {"double": 2}, {"oh": 3}, {"keto": 3}), strict=True):
        chain(c, x + 0.35, 0.8, 6, b=0.42, **how)
    for y in (5.62, 2.45):
        for k in range(3):
            m = (xs[k] + xs[k + 1]) / 2
            if k == 1:
                say(c, m, y + 0.02, r"$\mathrm{H_2O}$", color=WATER)
            else:
                tray(c, m, y, True, k == 0, 0.2, "")
            c.arrow((m - 0.45, y - 0.42), (m + 0.45, y - 0.42), color=RIGHT, width=1.5)


@figure("b2-08-mark-at-the-end", size=(FULL, 2.2), kind="mechanism",
        alt="Above, a chain of five carbon atoms with a benzene ring at the end. Two cuts take the atoms 1 and 2 and the atoms 3 and 4. A ring with one carbon atom as an acid is left. Below, a chain of four with one cut. A ring with two carbon atoms is left.")
def mark(c):
    page(c, FULL, 2.2)
    for k, n in enumerate((5, 4)):
        y0 = 2.85 - 2.75 * k
        panel(c, 0.1, y0, 13.36, y0 + 2.6, ("odd: 5 carbon atoms", "even: 4 carbon atoms")[k])
        p = chain(c, 5.4, y0 + 1.2, n, b=0.6, ring=True, end="acid", numbers=range(1, n + 1), size="")
        for m in range(2, n, 2):
            cut_line(c, p, m, 0.55)
        c.arrow((7.0, y0 + 0.9), (8.2, y0 + 0.9), color=RIGHT, width=1.6)
        chain(c, 10.55 + 0.25 * (1 - k), y0 + 1.2, n - 2 * ((n - 1) // 2), b=0.6, ring=True, end="acid", size="", color=LABEL)
        say(c, 12.35, y0 + 1.9, ("one left", "two left")[k], size=SMALL, color=LABEL)


@figure("b2-08-check-next-cut", size=(FULL, 1.15), kind="structure",
        alt="A chain of six carbon atoms on coenzyme A. The first is the C=O at the sulfur atom, and a benzene ring sits on the sixth.")
def check(c):
    page(c, FULL, 1.15)
    chain(c, 8.6, 1.35, 6, b=0.72, ring=True, size="")
