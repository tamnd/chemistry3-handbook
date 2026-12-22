"""S13, Chapter 2, fig:foi-eight-thousand. A field of 100 times 80 boxes with one box in colour."""

from _s13 import page
from _s13_02 import BACKWAY

from chb.figlib import WIDE, figure

ACROSS, UP, STEP = 100, 80, 0.085
assert ACROSS * UP == 8000


@figure("s13-02-one-in-8000", size=(WIDE, 2.8), kind="drawing",
        alt="A field of 8000 small boxes, 100 in each row and 80 rows. One box is coloured, and an arrow points to it: this one "
            "came back.")
def one_in_8000(c):
    page(c, WIDE, 2.8)
    x0, y0 = 0.15, 0.15
    for i in range(ACROSS + 1):
        c.segment((x0 + i * STEP, y0), (x0 + i * STEP, y0 + UP * STEP), color="#9CA3AF", width=0.25)
    for j in range(UP + 1):
        c.segment((x0, y0 + j * STEP), (x0 + ACROSS * STEP, y0 + j * STEP), color="#9CA3AF", width=0.25)
    i, j = 71, 46
    x, y = x0 + i * STEP, y0 + j * STEP
    c.polygon([(x, y), (x + STEP, y), (x + STEP, y + STEP), (x, y + STEP)], fill=BACKWAY, color=BACKWAY, width=0.8)
    c.arrow((9.0, y + 1.0), (x + 1.7 * STEP, y + STEP), color=BACKWAY, width=1.0)
    c.text((8.85, y + 1.05), "came back", pos="right", gap=4, color=BACKWAY)
