"""P1, Chapter 5, fig:lin-lab-view. What the camera sees in the box of the home lab: the band of a white LED, the band
of a candle and the yellow line of a street lamp with sodium of low pressure, each at its place on the scale in millimetres. The places are
computed for 500 slits in a millimetre and 300 mm from the scale to the film. The brightness of the bands is a drawing."""

import math

from _p1_05 import CODES, NIGHT, colour

from chb.figlib import BACK, FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

LONG, D = 300.0, 2000.0


def place(w):
    return LONG * math.tan(math.asin(w / D))


def candle(w):
    """Soot at 1900 K, by the formula of a glowing black body, made flatter for the eye."""
    def f(x):
        return x ** -5 / (math.exp(14387.77 / (x * 1900)) - 1)
    return (f(w / 1000) / f(0.75)) ** 0.28


def led(w):
    blue = math.exp(-((w - 450) / 12) ** 2)
    hill = 0.75 * math.exp(-((w - 565) / (55 if w < 565 else 75)) ** 2)
    return min(1.0, (blue + hill) ** 0.7)


assert [round(place(w), 1) for w in (589.3, 546.07)] == [92.5, 85.1]
assert [round(place(w)) for w in (450, 480)] == [69, 74] and 470 < min(range(455, 540), key=led) < 485


@figure("p1-05-lab-view", size=(FULL, 2.7), kind="spectrum", aspect="auto",
        alt="Three strips under one scale from 50 to 130 millimetres. The LED lamp has a bright blue part at 69, a darker "
            "place at 74 and a wide band from green to red. The candle has a band without a gap. "
            "The street lamp with sodium of low pressure has one yellow line at 92.")
def lab_view(c):
    x0, x1 = 3.3, 13.3

    def x(mm):
        return x0 + (x1 - x0) * (mm - 50) / 80

    for y, name, f in ((3.4, "LED lamp", led), (2.1, "candle", candle), (0.8, "sodium, low pressure", None)):
        c.polygon([(x0, y), (x1, y), (x1, y + 1.0), (x0, y + 1.0)], color=None, fill=NIGHT, layer=BACK)
        c.text((x0 - 0.15, y + 0.5), name, pos="left", gap=0)
        if f is None:
            for w, b in CODES["Na"]:
                c.segment((x(place(w)), y), (x(place(w)), y + 1.0), color=colour(w, 0.45 + 0.55 * b), width=2.0)
            continue
        for w in range(390, 750, 2):
            a, b = x(place(w)), x(place(w + 2)) + (0.01 if w < 748 else 0)
            c.polygon([(a, y), (b, y), (b, y + 1.0), (a, y + 1.0)], color=None, fill=colour(w + 1, f(w + 1)))
    c.segment((x0, 4.55), (x1, 4.55), color="ink", width=0.7)
    for t in range(50, 131):
        c.segment((x(t), 4.55), (x(t), 4.55 + (0.2 if t % 10 == 0 else 0.13 if t % 5 == 0 else 0.08)), color="ink", width=0.5)
        if t % 10 == 0:
            c.text((x(t), 4.75), str(t), pos="above", gap=2, size="footnotesize")
    c.text(((x0 + x1) / 2, 5.1), "place on the scale in mm", pos="above", gap=4)
