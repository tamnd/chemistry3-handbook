"""S15, Chapter 10, fig:lit-cube-on-the-floor. One mole of a gas beside a chair, 1 cm on the page for 14 cm."""

from _s15 import page
from _s15_10 import WOOD, cube, dimension, words

from chb.figlib import FULL, figure, tint


@figure("s15-10-cube-on-the-floor", size=(0.95 * FULL, 2.95), kind="drawing",
        alt="A chair from the side and a cube on the floor beside it, drawn to one scale. The seat is 45 cm over the floor and the back goes up to 90 cm. The edge of the cube is 29.2 cm, about two thirds of the height of the seat. In the cube: one mole of any gas.")
def draw(c):
    page(c, 0.95 * FULL, 2.95)
    k = 1 / 14                                      # cm on the page for one cm of the room
    y = 0.75
    c.segment((0.3, y), (12.4, y), width=1.4)
    a = 29.2 * k
    cube(c, 2.6, y, a)
    words(c, 2.6 + a / 2, y + a / 2 + 0.21, ["1 mol of", "any gas"])
    dimension(c, (2.6, y - 0.22), (2.6 + a, y - 0.22), "29.2 cm", side=-1)
    x, seat, back = 8.2, 45 * k, 90 * k
    for u in (0, 40 * k):
        c.rounded_rect(x + u - 0.09, y, x + u + 0.09, y + (back if u else seat), 0.03, width=0.8, fill=tint(WOOD, 0.55))
    c.rounded_rect(x - 0.2, y + seat - 0.12, x + 40 * k + 0.12, y + seat + 0.12, 0.05, width=0.9, fill=tint(WOOD, 0.42))
    c.rounded_rect(x + 40 * k - 0.13, y + 62 * k, x + 40 * k + 0.13, y + back + 0.1, 0.05, width=0.9, fill=tint(WOOD, 0.42))
    dimension(c, (x - 0.55, y), (x - 0.55, y + seat), "45 cm")
    words(c, 2.6 + 0.65 * a, y + a + 1.35, "V = 24.79 L")
