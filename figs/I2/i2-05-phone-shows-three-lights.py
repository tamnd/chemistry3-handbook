"""I2, Chapter 5, fig:hue-screen. The three lights of a screen as a model, and four squares made from them."""

import math

from _i2_05 import Strip, light, page, square
from chb.figlib import FULL, figure

COLOURS = "real"
LIGHTS = (("blue", 455, 10), ("green", 530, 17), ("red", 625, 12))


@figure("i2-05-phone-shows-three-lights", size=(FULL, 2.6), aspect="auto", kind="spectrum",
        alt="Left: a model of the light of a screen: three hills, a blue one near 455 nm, a green one near 530 nm and a red one near 625 nm, with little light between. Right: which hills are on for "
            "four squares: red has only red; green only green; yellow has red and green; white has all three.")
def phone_shows_three_lights(c):
    page(c, FULL, 2.6)
    s = Strip(c, 0.6, 7.6)
    for name, nm, half in LIGHTS:
        pts = [(s.x(w), 1.75 + 3.4 * math.exp(-0.5 * ((w - nm) / half) ** 2)) for w in range(400, 701, 2)]
        c.polygon([(pts[0][0], 1.75), *pts, (pts[-1][0], 1.75)], fill=light(nm), color=None, width=0)
        c.text((s.x(nm), 5.5), r"\strut " + name, gap=0)
    c.segment((0.6, 1.75), (7.7, 1.75), width=1.0)
    s.rainbow(1.2, 1.65)
    s.ticks(1.15)
    c.text((4.1, 0.25), r"\strut a model of the light of a screen", gap=0, color="muted")
    for x, word in zip((10.6, 11.6, 12.6), ("blue", "green", "red"), strict=True):
        c.text((x, 5.9), r"\strut " + word, gap=0, color="muted", size="footnotesize")
    for k, (word, hue, on) in enumerate((("red", "#E11D1D", (0, 0, 1)), ("green", "#16A34A", (0, 1, 0)), ("yellow", "#FACC15", (0, 1, 1)), ("white", "#FFFFFF", (1, 1, 1)))):
        y = 5.05 - 1.15 * k
        square(c, 8.4, y, hue, 0.75)
        for x, flag, nm in zip((10.6, 11.6, 12.6), on, (455, 530, 625), strict=True):
            c.circle((x, y), 0.26, fill=light(nm) if flag else "white", color="muted", width=1.0)
        c.text((8.95, y), r"\strut " + word, pos="right", gap=0)
