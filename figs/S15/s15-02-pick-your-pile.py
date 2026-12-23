"""S15, Chapter 2, fig:doz-pick-your-pile. One mole of four things: the number stays, the mass and the size change. The still picture of
interactive/pick-your-pile."""

import math

from _s15 import MARK, STRUT, page
from _s15_02 import N_A, STEEL, egg, sci, sheets, tumbler, words

from chb.figlib import FULL, figure, tint

EGG_G, SHEET_G, SHEET_KM = 60, 5, 1e-7
EGGS = N_A * EGG_G / 1000
SHEETS = N_A * SHEET_G / 1000
BALL = (6 * EGGS / 1000 / math.pi) ** (1 / 3) / 1000        # km across, if the eggs were one lump with 1 g/cm3
IRON = 55.85 / 7.87                                         # cm3
assert round(EGGS / 1e22, 1) == 3.6 and round(SHEETS / 1e21, 1) == 3.0 and round(BALL, -2) == 4100 and round(IRON, 1) == 7.1
W = 2.54 * FULL / 4


@figure("s15-02-pick-your-pile", size=(FULL, 2.7), kind="drawing",
        alt="Four columns, each with one mole of a thing. Eggs, sheets of paper, atoms of iron, molecules of water. The first row has 6.02 times ten to the 23 in each column. "
            "The masses are 3.6 times ten to the 22 kg, 3.0 times ten to the 21 kg, 55.8 g and 18.0 g. The sizes are a ball 4,100 km wide, a stack 6.0 times ten to the 16 km high, "
            "7.1 cubic centimetres, less than a spoon, and 18 mL, a small sip.")
def pile(c):
    page(c, FULL, 2.7)
    c.rounded_rect(0.05, 3.0, 4 * W - 0.05, 3.85, 0.08, color=MARK, width=1.4, fill=tint(MARK, 0.9))
    things = ((["eggs"], sci(EGGS, 2) + r"\ \mathrm{kg}", ["a ball", "4,100 km wide"]),
              (["sheets of paper"], sci(SHEETS, 2) + r"\ \mathrm{kg}", ["a stack", None]),
              (["atoms of iron"], r"55.8\ \mathrm{g}", ["7.1 cm³,", "half a spoon"]),
              (["molecules of water"], r"18.0\ \mathrm{g}", ["18 mL,", "a small sip"]))
    for k, (name, mass, size) in enumerate(things):
        x = (k + 0.5) * W
        if k:
            c.segment((k * W, 0.1), (k * W, 6.7), color="muted", width=0.5)
        if k == 0:
            egg(c, x, 5.5, 0.5)
        elif k == 1:
            sheets(c, x - 0.9, 5.3, 1.35, 6, step=0.07, slant=0.45)
        elif k == 2:
            c.rounded_rect(x - 0.55, 5.1, x + 0.55, 6.2, 0.05, width=0.9, fill=tint(STEEL, 0.45))
        else:
            tumbler(c, x, 4.95, 1.0, 1.35, 0.3)
        words(c, x, 4.35, name, pos="center")
        c.label((x, 3.42), sci(N_A), pos="center")
        c.label((x, 2.4), mass, pos="center")
        c.text((x, 1.4), STRUT + size[0], pos="center")
        if size[1]:
            c.text((x, 0.92), STRUT + size[1], pos="center")
        else:
            c.label((x, 0.92), sci(N_A * SHEET_KM, 2) + r"\ \mathrm{km}", pos="center")
