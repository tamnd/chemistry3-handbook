"""I2, Chapter 5, fig:hue-glass. The home experiment: a glass on a tray before four squares on a phone."""

import math

from _i2_05 import glass, light, page, square
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("i2-05-glass-before-the-screen", size=(FULL, 2.4), aspect="auto", kind="apparatus",
        alt="From left to right: a phone that stands upright on the table and shows a red, a green, a blue and a white square; before it, on a tray, a glass with light coloured water and a label with the "
            "words LAB, do not drink; on the right an eye that looks through the glass. The phone has no cable and stands beside the tray, not on it.")
def glass_before_the_screen(c):
    page(c, FULL, 2.4)
    c.segment((0.3, 0.95), (13.1, 0.95), width=1.4)
    c.rounded_rect(1.0, 1.0, 3.3, 5.5, 0.2, color="ink", width=1.4, fill="#1E293B")
    for k, hue in enumerate((light(645), "#22A53A", light(455), "#FFFFFF")):
        square(c, 1.65 + 1.0 * (k % 2), 4.25 - 1.5 * (k // 2), hue, 0.85, 1.2)
    c.path([(5.0, 1.35), (5.15, 1.05), (9.0, 1.05), (9.15, 1.35)], color="#475569", width=2.0)
    glass(c, 7.1, 1.12, "#7DD3E8", 2.6, 3.7, 0.8)
    c.rounded_rect(6.12, 1.75, 8.08, 2.75, 0.05, color="#475569", width=0.8, fill="white")
    c.text((7.1, 2.5), r"\strut LAB", gap=0, size="footnotesize")
    c.text((7.1, 2.05), r"\strut do not drink", gap=0, size="scriptsize")
    c.segment((3.5, 3.5), (11.0, 3.5), color="muted", width=0.9, dash="dashed")
    lid = [(11.15 + 1.5 * k / 20, 0.48 * math.sin(math.pi * k / 20)) for k in range(21)]
    c.polygon([*((u, 3.5 + v) for u, v in lid), *((u, 3.5 - v) for u, v in reversed(lid))], width=1.4, fill="white")
    c.circle((11.9, 3.5), 0.4, fill="#7C9CB8", width=1.0)
    c.circle((11.9, 3.5), 0.18, fill="ink")
    for x, words in ((2.15, "phone, no cable"), (7.1, "glass on a tray"), (11.9, "you")):
        c.text((x, 0.5), r"\strut " + words, gap=0, color="muted")
