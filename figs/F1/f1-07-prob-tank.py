"""F1, Chapter 7, fig:req-prob-tank. Two stirred tanks in a row, for exr:req-two-tanks."""

from _f1_07 import A, B

from chb.figlib import FULL, figure, tint

WATER = "#E4EEF5"
DYE = tint(B, 0.45)
PALE = tint(B, 0.86)


def tank(c, x, y, fill, last):
    """One tank, 5 wide and 5 high, with its lower left corner at (x, y), a stirrer and a pipe on the right."""
    c.path([(x, y), (x + 5, y), (x + 5, y + 3.7), (x, y + 3.7)], closed=True, color=None, fill=fill)
    end = x + 8.0
    c.path([(x + 5, y + 3.7), (end, y + 3.7), (end, y + 3.3), (x + 5, y + 3.3)], closed=True, color=None, fill=fill)
    c.path([(x, y + 3.7), (x + 5, y + 3.7)], color=B if fill == DYE else A, width=0.8)
    c.path([(x + 5, y + 4.9), (x + 5, y + 4.2), (end, y + 4.2)], width=1.5)
    c.path([(end, y + 3.3), (x + 5, y + 3.3), (x + 5, y), (x, y), (x, y + 4.9)], width=1.5)
    c.segment((x + 2.5, y + 6.0), (x + 2.5, y + 0.9), width=1.4)
    c.polygon([(x + 1.6, y + 0.7), (x + 2.5, y + 0.85), (x + 3.4, y + 0.7), (x + 3.4, y + 1.2), (x + 2.5, y + 1.05), (x + 1.6, y + 1.2)], fill="#9AA0A6", width=0.8)


@figure("f1-07-prob-tank", size=(FULL, 3.3), kind="apparatus",
        alt="Two tanks in section, each with a stirrer. Clean water runs into the left tank, which holds a dark dye. A pipe leads from it into the right tank, which stands lower and is pale, "
            "and from there a pipe leads out.")
def prob_tank(c):
    c.path([(0.2, 9.0), (3.9, 9.0), (3.9, 8.5), (3.5, 8.5), (3.5, 8.6), (0.2, 8.6)], closed=True, color=None, fill=WATER)
    c.path([(3.55, 8.5), (3.85, 8.5), (3.82, 6.7), (3.58, 6.7)], closed=True, color=None, fill=WATER)
    c.path([(0.2, 9.0), (3.9, 9.0), (3.9, 8.5)], width=1.2)
    c.path([(0.2, 8.6), (3.5, 8.6), (3.5, 8.5)], width=1.2)
    c.path([(10.72, 6.3), (11.0, 6.3), (11.35, 3.72), (11.1, 3.72)], closed=True, color=None, fill=DYE)
    tank(c, 2.7, 3.0, DYE, False)
    tank(c, 10.2, 0.0, PALE, True)
    c.arrow((0.4, 9.6), (3.0, 9.6), color=A, width=1.6)
    c.text((3.4, 9.6), "clean water, 5.0 L/min", pos="right", gap=0, color=A)
    c.text((3.9, 5.4), "100 L", pos="center")
    c.text((11.6, 2.3), "100 L", pos="center")
    c.text((2.3, 4.3), "20 g", pos="left", gap=0, color=B)
    c.text((2.3, 3.6), "of dye", pos="left", gap=0, color=B)
    c.arrow((16.2, 2.6), (18.2, 2.6), color=B, width=1.6)
    c.text((15.6, 1.9), "how dark?", pos="right", gap=0, color=B)
    c.view(0, 20.4, -0.3, 10.0)
