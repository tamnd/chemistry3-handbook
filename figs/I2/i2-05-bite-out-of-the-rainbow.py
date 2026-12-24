"""I2, Chapter 5, fig:hue-bite. A band, the rainbow without it, and the colour that is left."""

from _i2_05 import GREY, Strip, bite, colour, page, square
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("i2-05-bite-out-of-the-rainbow", size=(FULL, 2.5), aspect="auto", kind="spectrum",
        alt="Three rows above one axis from 400 to 700 nm. Above: the whole rainbow of the lamp. Middle: a hill, the absorbance, with its top at 500 nm. Below: the rainbow "
            "behind the glass, dark near 500 nm, with violet on the left and red on the right. On the right stand a white square for the lamp and a pink-red "
            "square for the light that is left.")
def bite_out_of_the_rainbow(c):
    page(c, FULL, 2.5)
    s, a = Strip(c, 2.6, 10.4), bite(500)
    s.rainbow(5.2, 5.85)
    c.text((2.35, 5.52), r"\strut from the lamp", pos="left", gap=0, color="muted")
    s.curve(2.45, 4.6, a, 1.05, color=GREY, fill="#E2E8F0")
    c.segment((2.6, 2.45), (10.4, 2.45), color="muted", width=0.8)
    c.text((2.35, 3.6), r"\strut taken away", pos="left", gap=0, color="muted")
    s.rainbow(1.2, 1.85, 10 ** -(1.6 * a))
    c.text((2.35, 1.52), r"\strut what is left", pos="left", gap=0, color="muted")
    s.ticks(1.1)
    for y, hue, words in ((5.52, "#FFFFFF", "white"), (1.52, colour(10 ** -(1.6 * a)), "pink-red")):
        square(c, 11.35, y, hue, 0.9)
        c.text((11.95, y), r"\strut " + words, pos="right", gap=0)
