"""E1, Chapter 11, fig:led-points-of-a-screen. Two photographs of screens from near, and a drawing of the two patterns of points."""

from _e1 import page
from _e1_11 import LIGHT, box, words

from chb.figlib import FULL, figure, photo, tint


@figure("e1-11-points-of-a-screen", size=(FULL, 2.1), kind="photograph",
        alt="Left: a photograph of a white place of a screen from near, with red, green and blue points that all shine, and a drawing of three bright points R, G, B. "
            "Right: a photograph of a yellow place, with red and green points, and a drawing in which R and G are bright and B is dark.")
def points(c):
    page(c, FULL, 2.1)
    for x, name, wide, word, on, low in ((0.3, "photos/screen-white", 3.9, "white", "RGB", 1.1), (6.95, "photos/screen-yellow", 3.9, "yellow", "RG", 0.6)):
        words(c, x + wide / 2, 4.98, word)
        picture = photo.read(name)
        photo.show(c, picture, width=wide, at=(x, 4.7), credit=False)
        c.text((0.3, low), r"\strut " + ("left: " if x < 1 else "right: ") + picture.credit, pos="right", gap=0, size="footnotesize")
        for k, (letter, colour) in enumerate((("R", "red"), ("G", "green"), ("B", "blue"))):
            a, lit = x + 4.25 + 0.62 * k, letter in on
            box(c, a, 2.3, a + 0.5, 4.6, fill=tint(LIGHT[colour], 0.35) if lit else "#27272A", color="ink")
            c.text((a + 0.25, 3.45), letter, color="ink" if lit else "white")
            words(c, a + 0.25, 1.95, "on" if lit else "off", size="footnotesize")
