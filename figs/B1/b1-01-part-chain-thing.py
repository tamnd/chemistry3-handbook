"""B1, Chapter 1, fig:cel-chain. Small part, larger molecule, finished thing, in four rows for the four families."""

import math

from _b1 import DNA, LIPID, PROTEIN, STRUT, blob, page, tint
from _b1_01 import lipid

from chb.figlib import FULL, figure

SUGAR = "#4D7C0F"
X = (3.35, 7.2, 11.7)                                   # the middles of the three columns
ROW = (7.75, 5.65, 3.55, 1.45)


def hexagon(c, x, y, r=0.24):
    c.polygon([(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(0, 360, 60)], fill=tint(SUGAR, 0.6),
              color=SUGAR, width=1.0)


def nucleotide(c, x, y, letter):
    """A base on a link of the chain."""
    c.rounded_rect(x - 0.17, y - 0.02, x + 0.17, y + 0.42, 0.05, fill=tint(DNA, 0.7), color=DNA, width=0.9)
    c.text((x, y + 0.2), letter, pos="center", size="footnotesize")
    c.circle((x, y - 0.17), 0.13, n=24, fill=DNA, color=None)


def joined(c, x, y, n, step, part, y0=0.0):
    """n parts in a row with a line between neighbours and a dot on it, where one water left."""
    for k in range(n - 1):
        a = x + (k - (n - 1) / 2) * step
        c.segment((a, y + y0), (a + step, y + y0), color="muted", width=1.3)
    for k in range(n):
        part(x + (k - (n - 1) / 2) * step, y, k)
    for k in range(n - 1):
        c.circle((x + (k + 0.5 - (n - 1) / 2) * step, y + y0), 0.055, n=16, fill="#BE123C", color=None)


@figure("b1-01-part-chain-thing", size=(FULL, 3.65), kind="drawing",
        alt="A table of four rows and three columns. Proteins: an amino acid, a chain of six, a folded body. Nucleic acids: a nucleotide, a chain of six with letters, a double helix. Carbohydrates: a sugar ring, a chain of six rings, a grain of starch. Lipids: a head with two tails, a row of lipids side by side, a closed double sheet. In the first three rows a red dot sits between neighbours of a chain.")
def f(c):
    page(c, FULL, 3.65)
    for x, words in zip(X, ("small part", "larger molecule", "finished thing"), strict=True):
        c.text((x, 9.0), STRUT + words, pos="center", color="mutedtext")
    for y, name, colour in zip(ROW, ("proteins", "nucleic acids", "carbohydrates", "lipids"), (PROTEIN, DNA, SUGAR, LIPID), strict=True):
        c.segment((0.05, y + 1.0), (13.4, y + 1.0), color="light", width=0.7)
        c.polygon([(0.05, y - 0.75), (0.17, y - 0.75), (0.17, y + 0.7), (0.05, y + 0.7)], fill=colour, color=None)
        c.text((0.25, y), STRUT + name, pos="right", gap=0)
    under = (("amino acid", "six amino acids", "folded protein"), ("nucleotide", "six nucleotides", "double helix of DNA"),
             ("sugar", "six sugars", "grain of starch"), ("lipid", "side by side, not joined", "skin of a cell, cut open"))
    for y, words in zip(ROW, under, strict=True):
        for x, w in zip(X, words, strict=True):
            c.text((x, y - 0.68), STRUT + w, pos="center")

    def bead(x, y, k):
        c.circle((x, y), 0.2, n=30, fill=tint(PROTEIN, (0.75, 0.35, 0.6, 0.15, 0.85, 0.5)[k]), color=PROTEIN, width=1.0)

    y = ROW[0] + 0.15
    bead(X[0], y, 0)
    joined(c, X[1], y, 6, 0.62, bead)
    blob(c, X[2], y + 0.02, 0.52, seed=5)
    y = ROW[1] + 0.05
    nucleotide(c, X[0], y, "A")
    joined(c, X[1], y, 6, 0.62, lambda x, y, k: nucleotide(c, x, y, "ATGCAG"[k]), -0.17)
    n, wide = 80, 2.9
    for k in range(1, 24):                                # the two strands of the helix, with the pairs between them
        u = X[2] - wide / 2 + wide * k / 24
        a = 2 * math.pi * 2 * k / 24
        c.segment((u, y + 0.1 + 0.34 * math.sin(a)), (u, y + 0.1 - 0.34 * math.sin(a)), color=tint(DNA, 0.5), width=0.9)
    for s in (1, -1):
        c.path([(X[2] - wide / 2 + wide * k / n, y + 0.1 + s * 0.34 * math.sin(4 * math.pi * k / n)) for k in range(n + 1)], color=DNA, width=2.0)
    y = ROW[2] + 0.12
    hexagon(c, X[0], y)
    joined(c, X[1], y, 6, 0.68, lambda x, y, k: hexagon(c, x, y))
    for k, r in enumerate((1.0, 0.76, 0.52, 0.28)):
        c.polygon([(X[2] + 0.12 * (1 - r) + 0.78 * r * math.cos(t), y + 0.5 * r * math.sin(t)) for t in [2 * math.pi * j / 60 for j in range(60)]],
                  fill=tint(SUGAR, 0.85 - 0.1 * k), color=SUGAR, width=0.8)
    y = ROW[3] + 0.3
    lipid(c, X[0], y, head=0.13, tail=0.55, width=1.4)
    for k in range(9):
        lipid(c, X[1] + (k - 4) * 0.32, y, head=0.13, tail=0.55, width=1.3)
    m = 46
    for k in range(m):                                    # a closed double sheet: heads outside and inside, tails between them
        a = 2 * math.pi * k / m
        for r, s, h in ((0.62, -1, 0.042), (0.3, 1, 0.032)):
            if s == 1 and k % 2:
                continue
            p = (X[2] + r * math.cos(a), y - 0.17 + r * math.sin(a))
            q = (X[2] + (r + s * 0.14) * math.cos(a), y - 0.17 + (r + s * 0.14) * math.sin(a))
            c.segment(p, q, color="#B45309", width=0.9)
            c.circle(p, h, n=14, fill=LIPID, color=None)
