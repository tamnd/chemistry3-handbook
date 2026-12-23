"""S1, Chapter 5, fig:clr-cat-three-windows. The opening: one cat behind clear glass, cloudy glass and wood."""

from _s1 import Art, box, number, page
from _s1_05 import cat, frame, ghost, shine

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-05-cat-three-windows", size=(FULL, 2.7), kind="drawing",
        alt="A wall with three windows and their numbers. One: a ginger cat behind clear glass, with green eyes and whiskers. Two: a soft grey shape with two pointed ears behind cloudy glass. Three: the window is closed with boards of wood.")
def cat_three_windows(c):
    page(c, FULL, 2.7)
    a = Art(c)
    a.shape(box(0.05, 0.05, 13.41, 6.8, 0.3), "#F3D9C0", "#C9B99C", 1.0)
    for y in (1.0, 2.1, 3.2, 4.3, 5.4, 6.4):                 # some bricks
        for x in (0.35, 4.55, 8.85, 13.0):
            a.stroke([(x - 0.18, y), (x + 0.22, y)], "#D9B595", 1.6, soft=False)
    for k, kind in enumerate(("clear", "cloudy", "wood")):
        x = 0.85 + 4.28 * k
        b = (x, 1.15, x + 3.2, 5.55)
        frame(a, *b, kind)
        if kind == "clear":
            cat(Art(c, (x + 1.36, 1.2), 1.06))
            shine(a, *b)
        elif kind == "cloudy":
            ghost(c, lambda pen, x=x: cat(Art(pen, (x + 1.4, 1.45), 0.92)))
        a.made(box(x - 0.45, 0.7, x + 3.65, 0.95, 0.05), "wood")
        number(c, (x + 0.15, 6.25), k + 1)
