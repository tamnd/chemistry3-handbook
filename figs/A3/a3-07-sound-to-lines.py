"""A3, Chapter 7, fig:ift-sound. A fading wave with two notes, and the two lines that are made from it."""

import math

import numpy as np
from _a3_07 import ONE, TWO, curve, foothold, frame, line, model, page, say, under
from chb.figlib import FULL, figure


@figure("a3-07-sound-to-lines", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Left, a wave over 1 second that fades and swells. Right, the two lines made from it, at 20 and 28 swings per second, the second half as high.")
def sound_to_lines(c):
    page(c, FULL, 2.7)
    model(c, 13.3, 6.6)
    fade = 0.3
    g = frame(c, (0, 1), (-1.6, 1.6), (0.4, 1.5, 7.2, 5.9))
    line(c, g, 0, 0, 1, 0, hue="muted")
    curve(c, g, lambda t: np.exp(-t / fade) * (np.cos(2 * np.pi * 20 * t) + 0.5 * np.cos(2 * np.pi * 28 * t)), "ink", 1.1, n=1200)
    foothold(c, g, (0, 0.5, 1), drop=0.32)
    say(c, 3.8, 0.55, "time in seconds", small=True, hue="muted")
    c.arrow((7.45, 3.6), (8.35, 3.6), color="ink", width=1.4)
    h = frame(c, (12, 36), (0, 1.15), (8.7, 1.5, 13.1, 5.6))
    w = 1 / (2 * math.pi * fade)
    for at, tall, hue in ((20, 1, ONE), (28, 0.5, TWO)):
        under(c, h, lambda v, a=at, b=tall: b / (1 + ((v - a) / w) ** 2), hue, 0.8, n=400, width=1.4)
    foothold(c, h, (15, 20, 25, 30, 35), drop=0.32)
    say(c, 10.9, 0.55, "swings in one second", small=True, hue="muted")
