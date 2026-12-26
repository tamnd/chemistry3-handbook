"""B1, Introduction, fig:b1-four-families. The small parts of four families and what they become: three chains and one sheet."""

import numpy as np
from _b1 import DNA, LIPID, PROTEIN, STRUT, WATER, badge, chain, page
from _b1_10 import ALPHA, arrow, tile
from _b1_11 import lipid, sheet
from chb.figlib import FULL, figure, tint

W, H = 13.46, 1.72
BEADS = ("oily", "plus", "polar", "oily", "minus", "none", "oily", "polar", "plus", "oily", "minus", "oily")
LETTERS = "GATTACA"


def drop(c, x, y, words):
    """One molecule of water for each bond, on its way out."""
    c.circle((x, y), 0.14, fill=WATER, color="#2B6CB0", width=0.8)
    c.text((x + 0.2, y), STRUT + words, pos="right", size="small", color="mutedtext", gap=0)


def unit(c, x, y, letter):
    """A nucleotide as three signs: phosphate, sugar and base."""
    c.circle((x, y), 0.15, fill="#F59E0B", color="#92400E", width=0.8)
    c.segment((x + 0.15, y), (x + 0.32, y), color=DNA, width=1.2)
    c.polygon([(x + 0.32, y + 0.02), (x + 0.47, y + 0.17), (x + 0.64, y + 0.09), (x + 0.64, y - 0.09), (x + 0.47, y - 0.17)], fill="white", color=DNA, width=1.0)
    c.segment((x + 0.48, y + 0.17), (x + 0.48, y + 0.42), color=DNA, width=1.2)
    c.polygon([(x + 0.29, y + 0.42), (x + 0.67, y + 0.42), (x + 0.67, y + 0.8), (x + 0.29, y + 0.8)], fill=tint(DNA, 0.82), color=DNA, width=0.9)
    c.text((x + 0.48, y + 0.61), letter, size="small", gap=0)


@figure("b1-00-four-families", size=(FULL, 3.05), kind="drawing",
        alt="Four rows, each with small parts on the left and what they become on the right. Proteins: loose beads, the amino acids, become a chain of beads. Carbohydrates: loose rings with six corners, the simple sugars, become a chain of rings. "
            "Nucleic acids: loose nucleotides, each with a phosphate, a sugar and a letter, become a chain with the letters G, A, T, T, A, C, A. In these three rows one molecule of water leaves for each bond. "
            "Lipids: loose signs with a head and two tails become a sheet with two layers, and no bond ties one lipid to the next.")
def families(c):
    page(c, FULL, 3.05)
    ys = [6.75 - H * k for k in range(4)]
    names = (("proteins", PROTEIN, "amino acids", "a chain of beads"), ("carbohydrates", ALPHA, "simple sugars", "a chain of rings"),
             ("nucleic acids", DNA, "nucleotides", "a chain of letters"), ("lipids", "#92660A", "head and tails", "a sheet, no chain"))
    for k, (y, (name, ink, part, whole)) in enumerate(zip(ys, names, strict=True)):
        if k % 2 == 0:
            c.polygon([(0.05, y - H / 2), (W - 0.05, y - H / 2), (W - 0.05, y + H / 2), (0.05, y + H / 2)], fill=tint(ink, 0.94), color=None)
        c.text((0.2, y + 0.42), STRUT + r"\textbf{" + name + "}", pos="right", color=ink, gap=0)
        c.text((0.2, y - 0.02), STRUT + part, pos="right", size="small", color="mutedtext", gap=0)
        c.text((0.2, y - 0.42), STRUT + "to " + whole, pos="right", size="small", color="mutedtext", gap=0)
        arrow(c, (5.95, y - 0.12), (7.5, y - 0.12), ink, 1.4)
        if k < 3:
            drop(c, 5.95, y + 0.3, "water leaves")
        else:
            c.text((6.75, y + 0.3), STRUT + "in water", size="small", color="mutedtext")
    y = ys[0]
    for (dx, dy), kind in zip(((3.5, 0.3), (4.25, -0.35), (4.75, 0.38), (5.4, -0.1), (3.75, -0.42)), BEADS, strict=False):
        badge(c, kind, dx, y + dy, 0.2)
    x = np.linspace(8.25, 13.1, len(BEADS))
    chain(c, np.stack([x, y + 0.27 * np.sin(1.35 * (x - 8))], axis=1), BEADS, 0.2, line=PROTEIN, width=2.4)
    y = ys[1]
    for dx, dy in ((3.55, 0.3), (4.4, -0.3), (5.25, 0.25)):
        tile(c, (dx, y + dy), 0.3, 0, "#4B5563", o=1)
    xs = np.linspace(8.4, 12.95, 7)
    for a, b in zip(xs, xs[1:], strict=False):
        c.segment((a + 0.3, y), (b - 0.3, y), color=ALPHA, width=1.4)
        c.circle(((a + b) / 2, y), 0.06, fill=ALPHA, color=None)
    for a in xs:
        tile(c, (a, y), 0.29, 0, "#4B5563", o=1)
    y = ys[2] - 0.33
    for dx, dy, letter in ((3.55, 0.0, "A"), (4.35, 0.12, "C"), (5.12, -0.1, "T")):
        unit(c, dx, y + dy, letter)
    for k in range(6):
        c.segment((8.12 + 0.72 * k + 0.6, y), (8.12 + 0.72 * k + 0.72, y), color=DNA, width=1.2)
    for k, letter in enumerate(LETTERS):
        unit(c, 8.12 + 0.72 * k, y, letter)
    y = ys[3]
    for dx, dy, along, seed in ((3.6, 0.42, -80, 3), (4.35, -0.3, 80, 4), (5.0, 0.35, -110, 5)):
        lipid(c, (dx, y + dy), along, length=0.62, r=0.14, seed=seed)
    sheet(c, 8.2, 13.1, y, half=0.6, step=0.34, r=0.14, width=1.0)
