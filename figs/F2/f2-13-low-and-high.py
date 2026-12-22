"""F2, Chapter 13, fig:was-height. A cabinet beside a person: what stands low, what may stand higher, and what stays empty."""

from _f2_01 import HOT, person
from _f2_13_store import GOOD, SOLID, SOLVENT, STEEL, bottle, pot, tray, words

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-13-low-and-high", size=(0.9 * FULL, 2.95), kind="drawing",
        alt="A person stands beside a cabinet with three boards. A dashed line runs from the eyes to the cabinet. Above it the cabinet has no bottle, and a cross stands over it. Below the eyes "
            "stand two jars with solids, below them two small bottles in a tray, and at the bottom a large bottle in a tray, a hand's width above the floor.")
def heights(c):
    c.view(0, 12.06, 0, 6.44)
    c.segment((0.2, 0.3), (11.9, 0.3), width=1.1)
    person(c, 2.0, 0.32, 5.2, arms=([(0.11, 0.7), (0.2, 0.55), (0.32, 0.5)], [(-0.11, 0.7), (-0.16, 0.55), (-0.13, 0.42)]))
    eye = 0.32 + 5.2 * 0.875
    c.segment((2.6, eye), (7.75, eye), color="muted", width=1.0, dash="dashed")
    x0, x1 = 4.4, 7.7
    c.polygon([(x0, 0.6), (x1, 0.6), (x1, 5.55), (x0, 5.55)], color=STEEL, width=1.8)
    c.polygon([(x0, 0.3), (x0 + 0.2, 0.3), (x0 + 0.2, 0.6), (x0, 0.6)], fill=STEEL, color=None)
    c.polygon([(x1 - 0.2, 0.3), (x1, 0.3), (x1, 0.6), (x1 - 0.2, 0.6)], fill=STEEL, color=None)
    for y in (2.5, 3.95):
        c.segment((x0, y), (x1, y), color=STEEL, width=1.6)
    for x in (5.35, 6.75):
        pot(c, x, 3.98, (), SOLID, w=0.85, h=0.85)
    tray(c, 4.75, 7.35, 2.55, 0.25)
    bottle(c, 5.4, 2.6, (), GOOD, w=0.75, h=1.15)
    bottle(c, 6.7, 2.6, (), GOOD, w=0.75, h=1.15)
    tray(c, 4.9, 7.2, 0.68, 0.3)
    bottle(c, 6.05, 0.74, (), SOLVENT, w=1.25, h=1.65)
    c.path([(5.8, 5.7), (6.3, 6.2)], color=HOT, width=2.4)
    c.path([(5.8, 6.2), (6.3, 5.7)], color=HOT, width=2.4)
    for y, lines, tone in ((5.95, ["nothing above the eyes"], HOT), (4.35, ["solids, above the liquids"], SOLID), (3.2, ["small bottles with liquids,", "in a tray"], GOOD),
                           (1.6, ["large bottles, in a tray,", "and not on the floor"], SOLVENT)):
        words(c, 8.05, y + 0.19 * (len(lines) - 1), lines, pos="right", color=tone, step=0.38)
