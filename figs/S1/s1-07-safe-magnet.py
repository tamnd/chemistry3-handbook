"""S1, Chapter 7, fig:stk-safe-magnet. The right magnet, and the small ones with a cross."""

from _s1 import INK, Art, box, oval, page
from _s1_07 import held

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-07-safe-magnet", size=(FULL, 2.1), kind="drawing",
        alt="Left: a large dark grey magnet in the hand of a grown-up, with a green tick. Right: small shining balls, small discs and a small flower for a refrigerator door, all under a big red cross.")
def safe_magnet(c):
    page(c, FULL, 2.1)
    a = Art(c)
    a.shape(box(0.05, 0.05, 6.55, 5.28, 0.3), "#E9F4E4", "#A9C79B", 1.0)
    a.shape(box(6.9, 0.05, 13.41, 5.28, 0.3), "#FBE6E2", "#D9A69C", 1.0)
    held(Art(c, (2.6, 2.1), 1.5), arm=(2.45, 1.75))
    a.stroke([(0.45, 4.35), (0.8, 3.95), (1.5, 4.85)], "#2E7D43", 5.0, soft=False)
    b = Art(c, (10.15, 2.65))
    for x, y in ((-2.2, 1.0), (-1.75, 1.15), (-1.35, 0.95), (-2.0, 0.6), (-1.55, 0.58)):
        b.dot((x, y), 0.22, "#C9D1D9", INK, 1.0)
        b.dot((x - 0.07, y + 0.07), 0.05, "#FFFFFF")
    for x, y in ((1.3, 0.75), (1.75, 1.1), (2.1, 0.7)):
        b.shape(oval((x, y - 0.1), 0.32, 0.16), "#9AA3AF", INK, 1.0)
        b.shape(oval((x, y), 0.32, 0.16), "#DDE3E9", INK, 1.0)
    for k in range(5):
        b.shape(oval((0.0 + 0.36 * [1, 0.31, -0.81, -0.81, 0.31][k], -1.2 + 0.36 * [0, 0.95, 0.59, -0.59, -0.95][k]), 0.27, 0.27), "#F2A3B7", INK, 1.0)
    b.dot((0, -1.2), 0.2, "#F2C230", INK, 1.0)
    for x in (-1, 1):
        b.stroke([(-2.6 * x, -2.1), (2.6 * x, 2.1)], "#C0392B", 6.0, soft=False)
