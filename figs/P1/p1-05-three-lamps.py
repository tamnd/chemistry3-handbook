"""P1, Chapter 5, fig:lin-three-lamps. Drawings of three spectra on one scale: a candle, a white LED, a tube with hydrogen.
The brightness of the first two is a drawing of the shape and not a measurement; the lines of hydrogen are measured."""

import math

from _p1_05 import CODES, Strip

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them


def candle(w):
    """Soot at 1900 K, by the formula of a glowing black body, made flatter for the eye."""
    def f(x):
        return x ** -5 / (math.exp(14387.77 / (x * 1900)) - 1)
    return (f(w / 1000) / f(0.75)) ** 0.28


def led(w):
    blue = math.exp(-((w - 450) / 12) ** 2)
    hill = 0.75 * math.exp(-((w - 565) / (55 if w < 565 else 75)) ** 2)
    return min(1.0, (blue + hill) ** 0.7)


@figure("p1-05-three-lamps", size=(FULL, 2.55), kind="spectrum", aspect="auto",
        alt="Three strips over one scale from 380 to 750 nanometres. The candle has a band without a gap, strong in the "
            "red and weak in the violet. The white LED has a bright narrow blue part near 450 nanometres, a darker place "
            "beside it, and a wide band from green to red. The tube with hydrogen has four thin lines in the dark.")
def three_lamps(c):
    x0, x1 = 3.1, 13.3
    for y, name, f in ((3.6, "candle", candle), (2.0, "white LED", led)):
        Strip(c, x0, x1, y, y + 1.2).band(f, step=2.0)
        c.text((x0 - 0.15, y + 0.6), name, pos="left", gap=0)
    Strip(c, x0, x1, 0.4, 1.6).ground().lines(CODES["H"], width=2.0).scale()
    c.text((x0 - 0.15, 1.0), "hydrogen tube", pos="left", gap=0)
