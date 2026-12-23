"""E1, Chapter 6, fig:pan-copper. A copper pan with a lining, in section."""

from _e1 import page
from _e1_06 import COPPER, HOT, STEEL, flame, quad, tint

from chb.figlib import FILL, FULL, figure


@figure("e1-06-copper-with-a-lining", size=(0.95 * FULL, 2.0), kind="drawing",
        alt="The floor and the walls of a copper pan, cut open. The copper is thick and brown. A thin grey lining covers it on the inside, and red "
            "sauce lies on the lining. Two flames burn below, and arrows show the heat that runs sideways in the copper.")
def copper(c):
    page(c, 0.95 * FULL, 2.0)
    x0, x1, y = 0.9, 7.5, 1.6
    c.path([(x0 - 0.5, y + 2.4), (x0, y), (x1, y), (x1 + 0.5, y + 2.4), (x1 + 0.12, y + 2.4), (x1 - 0.32, y + 0.55), (x0 + 0.32, y + 0.55), (x0 - 0.12, y + 2.4)], closed=True, color=COPPER,
           width=0.8, fill=tint(COPPER, 0.45), layer=FILL)
    c.path([(x0 - 0.12, y + 2.4), (x0 + 0.32, y + 0.55), (x1 - 0.32, y + 0.55), (x1 + 0.12, y + 2.4), (x1 - 0.02, y + 2.4), (x1 - 0.42, y + 0.68), (x0 + 0.42, y + 0.68), (x0 + 0.02, y + 2.4)],
           closed=True, color=STEEL, width=0.6, fill=tint(STEEL, 0.4), layer=FILL)
    c.path([(x0 + 0.42, y + 0.68), (x1 - 0.42, y + 0.68), (x1 - 0.18, y + 1.72), (x0 + 0.18, y + 1.72)], closed=True, color=None, fill=tint(HOT, 0.6), layer=FILL)
    c.text(((x0 + x1) / 2, y + 1.2), "sour sauce", pos="center")
    for x in (2.5, 5.9):
        flame(c, x, 0.45, 0.6)
        c.arrow((x + 0.15, y + 0.28), (x + 1.15, y + 0.28), color=HOT, width=1.3)
        c.arrow((x - 0.15, y + 0.28), (x - 1.15, y + 0.28), color=HOT, width=1.3)
    c.segment((x1 - 0.05, y + 1.95), (8.6, y + 2.3), color=STEEL, width=0.7)
    c.text((8.65, y + 2.3), "a lining of tin or steel", pos="right")
    c.text((8.65, y + 1.85), "touches the food", pos="right")
    c.segment((x1 - 0.05, y + 0.3), (8.6, y + 0.6), color=COPPER, width=0.7)
    c.text((8.65, y + 0.6), "copper leads the", pos="right")
    c.text((8.65, y + 0.15), "heat to all sides", pos="right")
    quad(c, 0.9, 0.35, 7.5, 0.42, color=None, fill=tint(STEEL, 0.5), layer=FILL)
