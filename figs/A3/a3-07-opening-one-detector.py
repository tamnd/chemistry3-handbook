"""A3, Chapter 7, fig:ift-opening. All colours fall on one detector, and a mirror moves."""

import math

from _a3_07 import (
    curve,
    detector,
    frame,
    lamp,
    line,
    mirror,
    page,
    panel,
    say,
    splitter,
    total,
)
from chb.figlib import FULL, figure


@figure("a3-07-opening-one-detector", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Left, an instrument from above. Light of five colours leaves a lamp, a plate sends half of it up and half to the right, two mirrors send it back, and all five colours "
            "fall together on one detector below. The right mirror stands on rails. Right, a strip of paper with one black curve, high in the middle and with small swings on both sides.")
def opening_one_detector(c):
    page(c, FULL, 3.0)
    x, y = 3.55, 4.1
    hues = ("#B91C1C", "#D97706", "#15803D", "#1D4ED8", "#7E22CE")
    lamp(c, 0.75, y)
    for k, hue in enumerate(hues):
        s = 0.12 * (k - 2)
        c.segment((1.4, y + s), (x + 2.45, y + s), color=hue, width=1.2)
        c.segment((x + s, y + 1.75), (x + s, y - 2.0), color=hue, width=1.2)
    splitter(c, x, y, 0.75)
    mirror(c, x + 2.45, y, 1.5, rails=1.2)
    mirror(c, x, y + 1.75, 1.5, way="up")
    detector(c, x, y - 2.1, 1.2, 0.5)
    c.arrow((x + 2.95, y + 1.05), (x + 3.7, y + 1.05), color="ink", width=1.1)
    c.arrow((x + 2.75, y + 1.05), (x + 2.0, y + 1.05), color="ink", width=1.1)
    say(c, x + 2.85, y + 1.5, "it moves")
    say(c, 0.75, y - 0.95, "lamp")
    say(c, x, 6.55, "it stands still")
    say(c, x, 0.8, "one detector for all colours")
    panel(c, 7.75, 1.3, 13.3, 6.6, fill="#F8FAFC", hue="muted")
    g = frame(c, (-60, 60), (-0.75, 1.15), (7.95, 1.9, 13.1, 5.8))
    many = [(500 + 50 * k, math.exp(-(((50 * k - 1000) / 600) ** 2) / 2)) for k in range(61)]
    top = float(total(many, 0))
    line(c, g, -60, 0, 60, 0, hue="light")
    curve(c, g, lambda t: total(many, 1e-4 * t) / top, width=1.1, n=900)
    say(c, 10.52, 6.2, "what it writes")
    say(c, 10.52, 1.65, "place of the mirror", small=True, hue="muted")
    say(c, 10.52, 0.8, "Where is a colour in this?")
