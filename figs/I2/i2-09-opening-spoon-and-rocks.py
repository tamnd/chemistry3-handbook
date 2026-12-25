"""I2, Chapter 9, fig:hsb-opening. The ore of aluminium, a silver spoon that was in an egg, and the ore of mercury."""

from _i2_09 import STRUT, page, spoon

from chb.figlib import FULL, figure, photo

COLOURS = "real"


@figure("i2-09-opening-spoon-and-rocks", size=(FULL, 1.95), aspect="auto", kind="photograph",
        alt="Left a photograph of bauxite, a light brown rock with round grains and a coin on it. In the middle a drawing of a silver spoon whose bowl is black. Right a "
            "photograph of cinnabar, a rock with bright red parts.")
def opening(c):
    page(c, FULL, 1.95)
    high, top = 3.5, 4.75
    left, right = photo.read("photos/ore-bauxite"), photo.read("photos/ore-cinnabar")
    a, b = high * left.width / left.height, high * right.width / right.height
    photo.show(c, left, a, at=(0.1, top), bar=False, credit=False)
    photo.show(c, right, b, at=(13.36 - b, top), bar=False, credit=False)
    middle = (0.1 + a + 13.36 - b) / 2
    spoon(c, middle, 2.15, 0.8)
    for x, one, two in ((0.1 + a / 2, "bauxite", "aluminium with oxygen"), (middle, "a spoon and an egg", "silver with sulfur"),
                        (13.36 - b / 2, "cinnabar", "mercury with sulfur")):
        c.text((x, 0.8), STRUT + one, gap=0)
        c.text((x, 0.36), STRUT + two, gap=0, color="mutedtext")
