"""P1, Chapter 5, fig:lin-wave-meets-wave. Two equal waves arrive at one place. The second had an extra way of 0, 1/2 or 1
wavelength. The sum is a wave twice as high, or nothing, or again twice as high."""

import math

from _p1_05 import colour, wave

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

CASES = ((0.0, "no extra way", "bright"), (0.5, "half a wavelength", "dark"), (1.0, "one wavelength", "bright"))
for _s, _, _w in CASES:
    _high = abs(2 * math.cos(math.pi * _s))
    assert (_high > 1.99) if _w == "bright" else (_high < 1e-9)


@figure("p1-05-wave-meets-wave", size=(FULL, 2.35), panels=3, aspect="auto", kind="graph",
        alt="Three panels with two waves and their sum. With no extra way the hills of both waves meet, and the sum is twice as "
            "high. With an extra way of half a wavelength each hill meets a valley, and the sum is a flat line. With "
            "one wavelength the hills meet again, and the sum is twice as high.")
def wave_meets_wave(*panels):
    red = colour(640)
    for c, (s, words, result) in zip(panels, CASES, strict=True):
        c.view(0, 10, -2.6, 8.6)
        c.text((0, 8.0), words, pos="right", gap=0)
        for y, shift, col in ((6.0, 0.25, red), (3.5, 0.25 + s, "#1D4ED8")):
            c.segment((0, y), (10, y), color="light", width=0.5)
            wave(c, 0, 10, y, 0.85, 4.0, shift, color=col, width=1.2)
        c.segment((0, 0), (10, 0), color="light", width=0.5)
        if result == "dark":
            c.segment((0, 0), (10, 0), color="ink", width=1.5)
        else:
            wave(c, 0, 10, 0, 1.7, 4.0, 0.25, color="ink", width=1.5)
        c.text((5, -2.5), f"together: {result}", pos="center")
