"""S2, Chapter 8, fig:six-six-corners. An arm grows at each of the six corners of a plate."""

from _s2 import CM, Art, box, page
from _s2_08 import NIGHT, NIGHT_LINE, bend, flake, hexagon, ray

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-08-six-corners", size=(FULL, 2.9), kind="drawing",
        alt="Left a flat crystal of ice, a plate, with six corners that have the numbers 1 to 6. An arrow goes to the right. There an arm of "
            "ice has grown at each corner, and the six arms have the numbers 1 to 6.")
def six_corners(c):
    page(c, FULL, 2.9)
    h = CM * 2.9 - 0.05
    Art(c).shape(box(0.05, 0.05, 13.41, h, 0.3), NIGHT, NIGHT_LINE, 1.0)
    left, right = Art(c, (3.15, h / 2)), Art(c, (9.75, h / 2))
    hexagon(left, 1.55)
    bend(Art(c), [(5.45, h / 2), (6.1, h / 2 + 0.16), (6.85, h / 2)])
    flake(right, [(0.9, 1.75, 0.2, 0.55), (1.75, 2.2, 0.18, 0.5), (2.2, 2.75, 0.16, 0.0)], plate=1.2)
    for a, r in ((left, 2.1), (right, 3.13)):
        for k in range(6):
            c.text(a.T(ray(r, 90 - 60 * k))[0], rf"\textbf{{{k + 1}}}", size="LARGE", color="#FFD447")
