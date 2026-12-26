"""I2, Chapter 5, fig:hue-three-greens. Three drawings that were all meant for a green solution."""

from _i2_05 import GREY, Strip, bite, page, panel
from chb.figlib import FULL, figure

COLOURS = "real"
ROWS = (("J", "light taken away", bite(520)), ("K", "light taken away", bite(430) + bite(640, 110)), ("L", "light that is left", bite(520)))


@figure("i2-05-problem-three-greens", size=(FULL, 2.2), aspect="auto", kind="spectrum",
        alt="Three drawings from 400 to 700 nm with the rainbow below. J: one hill at 520 nm, the upright axis says light taken away. K: two hills, at 430 and at 640 nm, the axis says light taken away. "
            "L: the same hill as in J, but the axis says light that is left.")
def problem_three_greens(c):
    page(c, FULL, 2.2)
    for k, (letter, words, a) in enumerate(ROWS):
        x = 0.1 + 4.45 * k
        panel(c, x, 0.1, x + 4.3, 5.45, letter, bold=True)
        s = Strip(c, x + 0.4, x + 3.9)
        c.text((x + 0.5, 4.45), r"\strut " + words, pos="right", gap=0)
        c.segment((x + 0.4, 1.95), (x + 0.4, 4.55), width=1.0)
        s.curve(1.95, 3.8, a, 1.05, color=GREY, fill="#E2E8F0")
        s.rainbow(1.4, 1.9)
        s.ticks(1.35, (400, 500, 600, 700), unit="")
        c.text((x + 2.15, 0.5), r"\strut wavelength in nm", gap=0, color="muted")
