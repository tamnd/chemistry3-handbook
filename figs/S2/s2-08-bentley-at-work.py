"""S2, Chapter 8, fig:six-bentley-at-work. The farmer with his board and his camera, out in the cold."""

from _s2 import CM, SKY, Art, box, ground, page, person
from _s2_08 import board, camera, farmer, snow

from chb.figlib import FULL, MAIN, figure

COLOURS = "real"


@figure("s2-08-bentley-at-work", size=(FULL, 3.3), kind="drawing",
        alt="A winter day outside. Snow falls on a white field. A farmer with a hat, a scarf and a long coat holds a dark board into the "
            "snow, and a white star lies on it. Next to him an old camera of wood stands on three legs. Behind them is a small shed.")
def bentley_at_work(c):
    page(c, FULL, 3.3)
    a, h = Art(c), CM * 3.3 - 0.05
    ground(c, 0.05, 0.05, 13.41, h, floor=2.6, wall=SKY, under="#FFFFFF")
    a.shape(box(8.7, 2.5, 12.9, 5.7, 0.05), "#A9744A", "#5B3A1E", 1.4)
    for x in (9.4, 10.1, 10.8, 11.5, 12.2):
        a.stroke([(x, 2.55), (x, 5.6)], "#7A4B22", 0.9, soft=False)
    a.shape(box(11.2, 2.5, 12.3, 4.8, 0.05), "#7A4B22", "#5B3A1E", 1.3)
    a.shape([(8.3, 5.6), (13.25, 5.6), (12.3, 7.0), (9.3, 7.0)], "#F4F8FB", "#9AA3AF", 1.3)
    snow(a, ((0.8, 7.6), (1.9, 6.2), (0.7, 4.9), (2.2, 7.9), (3.2, 7.1), (1.4, 3.6), (6.6, 7.8), (7.6, 6.4), (6.9, 5.1), (8.0, 7.6), (9.0, 7.7), (10.6, 7.8), (12.8, 7.5), (2.6, 4.9), (7.8, 4.2)))
    farmer(person(c, "farmer", (5.0, 1.0), 0.72, left=(-2.0, 2.6), right=(1.1, 1.9), look=(-0.9, -0.8)))
    board(Art(c, (2.25, 3.35), 1.15))
    camera(Art(c, (9.0, 0.75), 1.15))
    c.path(box(0.05, 0.05, 13.41, h, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
