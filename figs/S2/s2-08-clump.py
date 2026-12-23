"""S2, Chapter 8, fig:six-clump. A big flake is many crystals."""

from _s2 import CM, INK, SKY, Art, box, ground, lens, oval, page, person
from _s2_08 import LONG, WIDE, flake, hat, hexagon, snow

from chb.figlib import FULL, MAIN, figure

COLOURS = "real"


@figure("s2-08-clump", size=(FULL, 3.0), kind="drawing",
        alt="Left Mai in the snow with a warm hat. A big white flake lies on her red sleeve. Right the flake under a lens: it is many small "
            "crystals, stars and plates, that lie over each other.")
def clump(c):
    page(c, FULL, 3.0)
    a, h = Art(c), CM * 3.0 - 0.05
    ground(c, 0.05, 0.05, 13.41, h, floor=1.0, wall=SKY, under="#FFFFFF")
    snow(a, ((0.6, 6.6), (1.2, 4.9), (4.9, 6.9), (6.2, 6.0), (0.8, 2.6), (5.6, 2.3), (12.8, 6.8), (7.2, 1.7), (12.9, 1.8)), 0.12)
    m = person(c, "mai", (2.6, 0.5), 0.92, left=(-1.0, 2.0), right=(2.3, 3.3), look=(0.9, -0.5), sleeve=0.86)
    hat(m, "mai")
    a.shape(oval((4.0, 3.72), 0.26, 0.17), "#FFFFFF", "#4F9FC4", 1.0)
    a.dot((3.86, 3.84), 0.13, "#FFFFFF", "#4F9FC4", 1.0)
    a.dot((4.12, 3.85), 0.12, "#FFFFFF", "#4F9FC4", 1.0)
    for p, q in (((4.2, 4.0), (6.8, 5.65)), ((4.25, 3.6), (7.3, 2.4))):
        a.stroke([p, q], INK, 1.0)
    z = Art(c, (8.9, 4.3), 0.85)
    z.shape(oval((0, 0), 2.9, 2.9, n=80), "#E4483C", None)
    for x, y, s, t, w in ((-0.9, 0.9, 0.95, 10, LONG), (0.95, 0.85, 1.0, 35, WIDE), (-1.2, -0.75, 0.85, 50, WIDE), (0.3, -1.2, 1.0, 5, LONG), (1.45, -0.55, 0.8, 22, LONG), (-0.05, 1.75, 0.65, 45, LONG), (0.05, 0.1, 0.8, 15, LONG)):
        flake(z.sub((x, y), s, t), w)
    for x, y, s in ((-1.75, 0.2, 0.4), (0.95, 0.1, 0.36), (-0.6, -1.75, 0.38)):
        hexagon(z.sub((x, y), s))
    lens(c, (8.9, 4.3), 0.85 * 2.9, handle=-42)
    c.path(box(0.05, 0.05, 13.41, h, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
