"""A1, Chapter 2, fig:sep-two-answer. The partner takes calcium and magnesium alike: 5 and 2 ions, 7 partners used."""

import math

from _a1_02 import ANALYTE, MATRIX, STRUT, TITRANT, WATER, box, go, lines, page, tint

from chb.figlib import FULL, figure

H = 2.35
CA, MG = 5, 2
assert CA / MG == 2.5 == 2.0 / 0.8                      # as in the text: 2.0 and 0.8 mmol/L


def claw(c, x, y, r=0.34, turn=0.0, colour=TITRANT):
    """The partner: a ring that is open on one side."""
    c.arc((x, y), r, 35 + turn, 325 + turn, color=colour, width=3.0)


def metal(c, x, y, name):
    colour, r = (ANALYTE, 0.2) if name == "Ca" else (MATRIX, 0.17)
    if name == "Ca":
        c.circle((x, y), r, n=28, fill=colour, color=None)
    else:
        c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill=colour, color=None)


@figure("a1-02-two-answer-one-asks", size=(FULL, H), aspect="auto", kind="particles",
        alt="Left: a solution with five blue balls, calcium, and two grey squares, magnesium, and seven open rings, the partner. Right: each ring holds one ion, five a calcium and two a "
            "magnesium. The count of the rings says seven, and the question was about the five.")
def answer(c):
    page(c, FULL, H)
    names = ("Ca", "Ca", "Mg", "Ca", "Ca", "Mg", "Ca")
    assert names.count("Ca") == CA and names.count("Mg") == MG
    for x0 in (0.3, 7.0):
        box(c, x0, 1.45, x0 + 5.0, 5.2, fill=WATER, color="#5B86B8", width=1.0)
    for k, n in enumerate(names):
        x, y = 0.95 + 1.2 * (k % 4) + (0.6 if k > 3 else 0), 4.4 if k < 4 else 3.35
        metal(c, x, y, n)
        x, y = 7.75 + 1.2 * (k % 4) + (0.6 if k > 3 else 0), 4.3 if k < 4 else 2.7
        metal(c, x, y, n)
        claw(c, x, y, turn=40 * k)
        claw(c, 0.75 + 0.67 * k, 2.15 + 0.12 * math.sin(3 * k), r=0.26, turn=75 * k)
    go(c, (5.55, 3.3), (6.75, 3.3))
    lines(c, 2.8, 0.7, ("5 calcium, 2 magnesium,", "7 partners"), color="mutedtext")
    lines(c, 9.5, 0.7, ("the partner says \\textbf{7},", "and the question was: 5"), color=TITRANT)
    metal(c, 12.35, 4.3, "Ca")
    metal(c, 12.35, 3.5, "Mg")
    c.text((12.65, 4.3), STRUT + "Ca", pos="right")
    c.text((12.65, 3.5), STRUT + "Mg", pos="right")
    assert tint
