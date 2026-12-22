"""F1, Chapter 10, fig:wav-real-and-imaginary. The two parts of a line, and the real part after a wrong phase of 60 degrees."""

import cmath
import math

from _f1_10 import FIRST, SECOND, SUM

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def whole(x, phi=0.0):
    return cmath.exp(1j * phi) / (1 + 1j * x)


assert abs(whole(1).real - 0.5) < 1e-12 and abs(whole(1).imag + 0.5) < 1e-12 and round(whole(0, math.pi / 3).real, 2) == 0.5


@figure("f1-10-real-and-imaginary", size=(FULL, 2.5), kind="graph",
        alt="Left: a peak, and a dashed curve that goes up to one half left of the centre, falls through zero and goes down to minus one half on the right. "
            "Right: a leaning curve with a dip on the left side and a top on the right side of the centre.")
def real_and_imaginary(c):
    for x0, words in ((0, "(a) the two parts"), (7.6, "(b) real part, phase 60°")):
        f = ph.Frame(c, (-8, 8), (-0.6, 1.1), box=(x0, 0, x0 + 6.2, 4.2))
        f.axes("x", "", "", "", xticks=(-5, 0, 5), yticks=(0, 1), yticklabels=("0", r"s_0\tau"), xat=-0.6, over=(0.2, 0.1))
        c.path([f(-8, 0), f(8, 0)], color="muted", width=0.8)
        if x0 == 0:
            c.curve(f.fn(lambda x: whole(x).real, n=400), color=FIRST, width=1.6)
            c.curve(f.fn(lambda x: whole(x).imag, n=400), color=SECOND, width=1.6, dash="dashed")
            c.text(f(0.8, 0.75), "real", pos="right", gap=4, color=FIRST)
            c.text(f(2.4, -0.42), "imaginary", pos="right", gap=2, color=SECOND)
        else:
            c.curve(f.fn(lambda x: whole(x, math.pi / 3).real, n=400), color=SUM, width=1.8)
        c.text((x0 + 3.1, 4.75), words, pos="center", gap=0)
    c.view(-0.7, 14.6, -0.6, 5.0)
