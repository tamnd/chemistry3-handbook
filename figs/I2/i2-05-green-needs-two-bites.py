"""I2, Chapter 5, fig:hue-green. One band at each end of the rainbow, and both."""

from _i2_05 import GREY, Strip, bite, colour, page, panel, square
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("i2-05-green-needs-two-bites", size=(FULL, 2.3), aspect="auto", kind="spectrum",
        alt="Three small spectra from 400 to 700 nm. First: one band at 430 nm, the light that is left looks yellow. Second: one band at 660 nm, it looks blue-green. "
            "Third: both bands together, it looks green.")
def green_needs_two_bites(c):
    page(c, FULL, 2.3)
    blue, red = bite(430, 90), bite(660, 130)
    for k, (title, a, words) in enumerate((("blue is taken", blue, "yellow"), ("red is taken", red, "blue-green"), ("both are taken", blue + red, "green"))):
        x = 0.1 + 4.45 * k
        panel(c, x, 0.1, x + 4.3, 5.75, title)
        s = Strip(c, x + 0.4, x + 3.9)
        s.curve(3.2, 4.9, a, 1.05, color=GREY, fill="#E2E8F0")
        c.segment((x + 0.4, 3.2), (x + 3.9, 3.2), color="muted", width=0.8)
        s.rainbow(2.45, 3.0, 10 ** -(1.6 * a))
        s.ticks(2.4, (400, 550, 700), names=False)
        c.text((x + 0.4, 2.05), r"\strut 400 nm", pos="right", gap=0)
        c.text((x + 3.9, 2.05), r"\strut 700 nm", pos="left", gap=0)
        square(c, x + 1.2, 0.95, colour(10 ** -(1.6 * a)), 0.95)
        c.text((x + 1.85, 0.95), r"\strut " + words, pos="right", gap=0)
