"""E1, Chapter 11, fig:led-energy-of-a-lamp. Light from 100 parts of energy: 4 for a bulb, more than 50 for one of the best LEDs of 2014."""

from _e1 import page
from _e1_11 import LIGHT, box, words

from chb.figlib import FULL, figure, tint

LAMPS = (("a bulb", 4, "4 parts light"), ("a white LED", 50, "more than 50 parts light"))


@figure("e1-11-energy-of-a-lamp", size=(FULL, 2.4), kind="graph",
        alt="Two squares of one hundred small boxes. For the bulb 4 boxes are yellow for light and 96 are grey for warmth. For the white LED 50 boxes are yellow "
            "with a dot, and the rest are grey.")
def energy(c):
    page(c, FULL, 2.4)
    s = 0.42
    for k, (name, light, note) in enumerate(LAMPS):
        x, y = 1.1 + 7.0 * k, 1.05
        words(c, x + 5 * s, 5.7, name)
        for i in range(100):
            a, b = x + s * (i % 10), y + s * (i // 10)
            on = i < light
            box(c, a, b, a + s, b + s, fill="#FCD34D" if on else tint("#6B7280", 0.72), color="white", width=0.8)
            if on:
                c.circle((a + s / 2, b + s / 2), 0.07, fill=LIGHT["warm"], color=None)
        words(c, x + 5 * s, 0.55, note)
