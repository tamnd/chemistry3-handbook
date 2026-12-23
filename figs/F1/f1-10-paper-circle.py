"""F1, Chapter 10, fig:wav-paper-circle. A circle on squared paper, to read the cosine and the sine of an angle."""

import math

from _f1_10 import FIRST, SECOND

from chb.figlib import WIDE, figure

R = 5.0


def at(deg, r):
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))


assert round(math.cos(math.radians(28)), 2) == 0.88 and round(math.sin(math.radians(28)), 2) == 0.47


@figure("f1-10-paper-circle", size=(WIDE, 3.6), kind="drawing",
        alt="A circle with the radius 1 on squared paper with lines every 0.1. Around it are marks every 5 degrees and numbers every 30 degrees, positive "
            "above the level axis and negative below. An arrow at 28 degrees ends at 0.88 to the right and 0.47 up.")
def paper_circle(c):
    for k in range(-9, 10):
        width = 0.7 if k % 5 == 0 else 0.3
        half = R * math.sqrt(1 - (k / 10) ** 2)
        c.segment((k * R / 10, -half), (k * R / 10, half), color="muted", width=width)
        c.segment((-half, k * R / 10), (half, k * R / 10), color="muted", width=width)
    c.segment((-R, 0), (R, 0), width=0.9)
    c.segment((0, -R), (0, R), width=0.9)
    c.circle((0, 0), R, color="ink", width=1.2)
    for d in range(-175, 181, 5):
        c.segment(at(d, R), at(d, R + (0.32 if d % 30 == 0 else 0.18)), width=0.8 if d % 30 == 0 else 0.5)
        if d % 30 == 0:
            c.text(at(d, R + 0.8), f"{d}°".replace("-", "−") if d != 180 else "±180°", pos="center", gap=0)
    tip = at(28, R)
    c.arrow((0, 0), tip, color=FIRST, width=1.8)
    c.segment(tip, (tip[0], 0), color=SECOND, width=1.2, dash="dashed")
    c.segment(tip, (0, tip[1]), color=SECOND, width=1.2, dash="dashed")
    c.text((tip[0], 0), "0.88", pos="below", gap=3, color=SECOND)
    c.text((0, tip[1]), "0.47", pos="left", gap=3, color=SECOND)
    c.view(-7.0, 7.0, -6.2, 6.2)
