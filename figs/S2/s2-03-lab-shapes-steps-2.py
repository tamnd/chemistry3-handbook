"""S2, Chapter 3, fig:bck-lab-shapes-steps-2. Lab, steps 5 and 6: the boxes come off, the ice waits, the blocks lie in the bowl."""

from _s2 import (
    INK,
    PEOPLE,
    TABLE,
    Art,
    box,
    clock,
    ground,
    oval,
    page,
    person,
    strip,
    thing,
    tube,
)
from _s2_03 import bend, frame, ice, plate, pot
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-03-lab-shapes-steps-2", size=(FULL, 2.7), kind="drawing",
        alt="Three pictures. One: the hands of the grown-up take a box off its block of ice on a plate. Two: the plate with the three blocks stands on a high shelf "
            "under a clock, and Mai and the grown-up sit at the table with a book. Three: the three blocks lie in a wide bowl with wet, shiny sides, and the three "
            "empty boxes stand beside it.")
def lab_shapes_steps_2(c):
    page(c, FULL, 2.7)
    bs = strip(c, 3, FULL, 2.7)
    x0, y0, x1, y1 = bs[0]
    x = (x0 + x1) / 2
    ground(c, *bs[0], floor=y0 + 2.4, wall=None, under=TABLE)
    plate(Art(c, (x, y0 + 1.2), 1.1), 1.7, 0.36)
    ice(Art(c, (x - 0.05, y0 + 1.15), 1.0), "box", h=0.75)
    q = Art(c, (x, y0 + 3.35), 1.0, turn=180)
    pot(q, "box", None)
    for s in (-1, 1):
        g = Art(c)
        g.shape(tube([(x + 1.65 * s, y0 + 5.9), (x + 1.7 * s, y0 + 4.4), (x + 1.45 * s, y0 + 3.0)], 0.5, 0.42), PEOPLE["grandfather"]["skin"])
        g.shape(tube([(x + 1.65 * s, y0 + 5.9), (x + 1.7 * s, y0 + 4.5)], 0.72, 0.62, soft=False), PEOPLE["grandfather"]["top"])
        g.dot((x + 1.42 * s, y0 + 2.95), 0.3, PEOPLE["grandfather"]["skin"], INK, 1.1)
    bend(c, (x, y0 + 3.7), (x, y0 + 4.4), (x, y0 + 5.1), "#5B6472")
    x0, y0, x1, y1 = bs[1]
    clock(Art(c, (x0 + 1.45, y1 - 0.6), 0.45), 10, 15, 15)
    Art(c).shape(box(x0 + 2.05, y1 - 1.15, x1 - 0.12, y1 - 1.0, 0.03), "#C98B4E", "#7A4B22", 1.0)
    plate(Art(c, ((x0 + 2.05 + x1 - 0.12) / 2, y1 - 0.9), 0.62), 1.55, 0.14)
    for dx, kind in ((-0.55, "box"), (0.12, "cup"), (0.58, "bowl")):
        ice(Art(c, ((x0 + 2.0 + x1 - 0.12) / 2 + dx, y1 - 0.88), 0.32), kind)
    person(c, "grandfather", (x0 + 1.25, y0 + 0.1), 0.56, left=None, right=(1.35, 2.25), look=(1, -0.8))
    person(c, "mai", (x1 - 1.05, y0 + 0.2), 0.6, left=(-1.3, 2.0), right=None, look=(-1, -0.8))
    ground(c, *bs[1], floor=y0 + 1.6, wall=None, under=TABLE)
    thing(Art(c, ((x0 + x1) / 2 + 0.15, y0 + 1.25), 0.8), "book", "paper")
    x0, y0, x1, _ = bs[2]
    x = (x0 + x1) / 2
    ground(c, *bs[2], floor=y0 + 4.3, wall=None, under=TABLE)
    for dx, kind, s in ((-1.15, "box", 0.56), (0.25, "cup", 0.56), (1.35, "bowl", 0.56)):
        pot(Art(c, (x + dx, y0 + 3.9), s), kind, None)
    big = Art(c, (x, y0 + 1.75), 1.0)
    big.shape(oval((0, -0.3), 2.0, 1.25, n=70), "#DDBE62", "#8A6A1E", 1.4)
    big.shape(oval((0, 0), 2.0, 1.25, n=70), "#FCEBAE", "#8A6A1E", 1.4)
    big.shape(oval((0, -0.05), 1.78, 1.06, n=70), "#FFF7DA", "#8A6A1E", 0.8)
    ice(Art(c, (x - 0.05, y0 + 2.0), 0.62), "box")
    ice(Art(c, (x - 0.75, y0 + 1.0), 0.62), "bowl")
    ice(Art(c, (x + 0.75, y0 + 0.85), 0.62), "cup")
    frame(c, bs)
