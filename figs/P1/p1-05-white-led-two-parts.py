"""P1, Chapter 5, fig:lin-white-led-two-parts. The spectrum of a white LED, computed from the values of hong2022, Table 3: a
chip at 450 nm, 25 nm wide, and a yellow powder at 540 nm, with 100 nm and 170 nm for the full width of its two sides. The
height of the powder against the chip is chosen for the drawing."""

import math

from _p1_05 import colour

from chb.figlib import BACK, WIDE, figure

COLOURS = "real"   # dark mode of the site keeps them

FWHM = 2 * math.sqrt(2 * math.log(2))


def bell(w, at, wide):
    return math.exp(-0.5 * ((w - at) * FWHM / wide) ** 2)


def powder(w):
    return 0.62 * bell(w, 540, 100 if w < 540 else 170)


def light(w):
    return bell(w, 450, 25) + powder(w)


assert abs(bell(462.5, 450, 25) - 0.5) < 1e-9 and light(450) > light(540) > light(485)


@figure("p1-05-white-led-two-parts", size=(WIDE, 2.4), kind="graph",
        alt="A curve of brightness against wavelength from 400 to 750 nanometres, filled with the colours. A narrow blue "
            "peak stands at 450, there is a valley near 485, and a wide hill with its top at 540 runs from green to red. A "
            "dashed curve shows the hill of the yellow powder by itself.")
def white_led_two_parts(c):
    def x(w):
        return (w - 400) * 0.026

    def y(v):
        return 3.6 * v

    for i in range(175):
        a, b = 400 + 2 * i, 402 + 2 * i
        c.polygon([(x(a), 0), (x(b) + 0.004, 0), (x(b) + 0.004, y(light(b))), (x(a), y(light(a)))], color=None,
                  fill=colour(a + 1), layer=BACK)
    c.path([(x(400 + 2 * i), y(light(400 + 2 * i))) for i in range(176)], color="ink", width=1.2)
    c.path([(x(400 + 2 * i), y(powder(400 + 2 * i))) for i in range(60)], color="white", width=1.0, dash="dashed")
    c.arrow((0, 0), (0, 4.2), color="ink", width=0.8)
    c.segment((0, 0), (9.2, 0), color="ink", width=0.8)
    for t in range(400, 751, 50):
        c.segment((x(t), 0), (x(t), -0.08), color="ink", width=0.5)
        c.text((x(t), -0.08), str(t), pos="below", gap=3, size="footnotesize")
    c.text((4.6, -0.45), "wavelength in nm", pos="below", gap=3)
    c.text((0, 4.2), "brightness", pos="right", gap=4)
    c.text((x(450) + 0.35, 3.5), "the chip: blue", pos="right", gap=0)
    c.text((x(575), 2.55), "the powder: green to red", pos="right", gap=0)
