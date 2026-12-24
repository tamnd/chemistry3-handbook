"""I2, Chapter 5, fig:hue-check-colour. Three spectra for a check question."""

from _i2_05 import GREY, Strip, bite, page, panel
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("i2-05-check-what-colour", size=(FULL, 2.0), aspect="auto", kind="spectrum",
        alt="Three spectra from 400 to 700 nm with the rainbow below. A: one band with its top at 450 nm. B: one band with its top at 540 nm. C: two bands, with their tops at 430 and "
            "at 640 nm.")
def check_what_colour(c):
    page(c, FULL, 2.0)
    for k, (letter, a) in enumerate((("A", bite(450)), ("B", bite(540)), ("C", bite(430) + bite(640, 110)))):
        x = 0.1 + 4.45 * k
        panel(c, x, 0.1, x + 4.3, 4.95, letter, bold=True)
        s = Strip(c, x + 0.4, x + 3.9)
        s.curve(2.0, 4.0, a, 1.05, color=GREY, fill="#E2E8F0")
        s.rainbow(1.45, 1.95)
        s.ticks(1.4, (400, 500, 600, 700), unit="")
        c.text((x + 2.15, 0.55), r"\strut wavelength in nm", gap=0, color="muted")
