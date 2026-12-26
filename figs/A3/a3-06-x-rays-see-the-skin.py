"""A3, Chapter 6, fig:flm-skin. A coin with three layers, and the way of the X-rays out of it."""

from _a3 import ANALYTE, DISTURB, cross, page, tint
from _a3_06 import STEEL, atom, wave, words

from chb.figlib import WIDE, figure

H = 2.4


@figure("a3-06-x-rays-see-the-skin", size=(WIDE, H), kind="drawing",
        alt="Three layers on top of each other: a thin layer of copper with nickel, a thick core of nickel and again a thin layer of copper with nickel. An X-ray from an atom in the upper layer comes out. An X-ray from an atom in the core ends inside the metal.")
def skin(c):
    page(c, WIDE, H)
    for y0, y1, ink, k in ((2.95, 3.75, ANALYTE, 0.7), (1.25, 2.95, DISTURB, 0.8), (0.45, 1.25, ANALYTE, 0.7)):
        c.polygon([(0.5, y0), (6.3, y0), (6.3, y1), (0.5, y1)], fill=tint(ink, k), color=STEEL, width=1.0)
    atom(c, 2.3, 3.3, 0.12)
    wave(c, 2.45, 3.5, 3.9, 5.5, color=ANALYTE, width=1.6)
    atom(c, 4.6, 1.9, 0.12, color=DISTURB)
    wave(c, 4.65, 2.1, 4.95, 3.15, color=DISTURB, head=False, width=1.6)
    cross(c, 5.0, 3.35, 0.15)
    c.arrow((0.7, 5.5), (2.1, 3.5), color="muted", width=1.2)
    words(c, 0.2, 5.8, "X-rays go in", pos="right", color="mutedtext")
    words(c, 4.1, 5.5, "comes back", pos="right", color=ANALYTE)
    words(c, 6.5, 3.35, "copper with nickel", pos="right", color=ANALYTE)
    words(c, 6.5, 2.3, "nickel; its rays are", "swallowed on the way", pos="right", color=DISTURB)
    words(c, 6.5, 0.85, "copper with nickel", pos="right", color=ANALYTE)
