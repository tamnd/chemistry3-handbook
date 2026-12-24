"""I2, Chapter 5, fig:hue-move. One band at ten places, and the colour that is left in a thin and in a thick layer."""

from _i2_05 import Strip, bite, colour, page, square
from chb.figlib import FULL, figure

COLOURS = "real"
PLACES = (400, 440, 470, 500, 530, 560, 590, 620, 650, 690)


@figure("i2-05-move-the-bite", size=(FULL, 3.0), aspect="auto", kind="spectrum",
        alt="Ten rainbows side by side in columns. In each one a dark place marks one band, from 400 nm in the first to 690 nm in the last. Below each stand two "
            "squares, thin layer and thick layer. The colours go from pale yellow over yellow, orange, pink-red, magenta and violet to blue, blue-green and nearly white.")
def move_the_bite(c):
    page(c, FULL, 3.0)
    for k, nm in enumerate(PLACES):
        x = 2.55 + 1.12 * k
        a = bite(nm)
        column = Upright(c, x)
        column.draw(10 ** -(2 * a))
        c.text((x, 2.55), r"\strut " + str(nm), gap=0)
        square(c, x, 1.75, colour(10 ** -(0.5 * a)), 0.85, 0.7)
        square(c, x, 0.75, colour(10 ** -(2 * a)), 0.85, 0.7)
    for y, words in ((7.1, "700 nm"), (3.25, "400 nm"), (2.55, "top at (nm)"), (1.75, "thin layer"), (0.75, "thick layer")):
        c.text((1.85, y), r"\strut " + words, pos="left", gap=0, color="muted")


class Upright:
    """A narrow rainbow that stands: 400 nm below, 700 nm above."""

    def __init__(self, c, x, wide=0.62, y0=3.15, y1=7.2):
        self.c, self.x, self.wide, self.y0, self.y1 = c, x, wide, y0, y1

    def draw(self, t):
        lying = Strip(_Turn(self.c, self.x - self.wide / 2, self.y0), 0.0, self.y1 - self.y0)
        lying.rainbow(0.0, self.wide, t, step=6.0)


class _Turn:
    """Draws the polygons of a lying strip as a standing one."""

    def __init__(self, c, x, y):
        self.c, self.x, self.y = c, x, y

    def polygon(self, pts, **how):
        self.c.polygon([(self.x + v, self.y + u) for u, v in pts], **how)
