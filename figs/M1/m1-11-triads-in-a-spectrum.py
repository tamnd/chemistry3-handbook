"""M1, Chapter 11, fig:tac-spectrum. The methyl carbon in a magnetic resonance spectrum, drawn: three groups of lines for mm, mr and rr between 22 and 19.5 ppm. Above a chain by the coin, below the sample iPPhomL. The places follow Wang and others 2023, the heights the shares, and the shapes are drawn."""

import math

from _m1_11 import CRYSTAL, GREY, ONE, page, words
from chb.figlib import FULL, figure
from chb.figlib import spectra





@figure("m1-11-triads-in-a-spectrum", size=(FULL, 3.0), aspect="auto", kind="spectrum",
        alt="Two spectra over one scale from 22 to 19.5 ppm. The upper one has three groups of lines with the areas 25, 50 and 25. The lower one has one tall group on the left and two tiny ones.")
def triads_in_a_spectrum(c):
    page(c, FULL, 3.0)
    POSITIONS = {"mm": ((21.5, 1), (21.2, 2), (21.0, 1)), "mr": ((20.7, 1), (20.5, 2), (20.2, 1)), "rr": ((19.95, 1), (19.85, 2), (19.7, 1))}
    def shape(x, parts):
        return sum(h * math.exp(-((x - at) / 0.035) ** 2) for at, h in parts)
    coin = [(at, 25 * w * (2 if t == "mr" else 1) / 4) for t in POSITIONS for at, w in POSITIONS[t]]
    real = [(21.5, 78.6), (21.2, 6.0), (21.0, 2.4)] + [(20.7, 5.0), (20.5, 2.3), (20.2, 1.2)] + [(19.95, 0.8), (19.85, 1.2), (19.7, 2.4)]
    for y0, y1, parts, top, numbers, name in ((4.35, 6.6, coin, 26, ("25", "50", "25"), "a coin"), (1.45, 3.7, real, 82, ("87.0", "8.5", "4.4"), "the sample")):
        f = spectra.spectrum(c, 22.0, 19.5, top, box=(1.9, y0, 11.4, y1), ticks=(22, 21, 20) if y0 < 2 else ())
        c.path([f(22 - 2.5 * k / 700, shape(22 - 2.5 * k / 700, parts)) for k in range(701)], color=ONE if y0 > 4 else CRYSTAL, width=1.4)
        words(c, 0.2, y0 + 0.4, name, pos="right")
        for x, v in zip((21.0 if y0 < 2 else 21.25, 20.47, 19.83), numbers, strict=True):
            words(c, f(x, 0)[0] + (0.62 if v == "50" else 0), y1 - 0.1 if y0 > 4 else y0 + 1.2, v + "\\%")
    for x, name in ((21.25, "$mm$"), (20.47, "$mr$"), (19.83, "$rr$")):
        words(c, 1.9 + 9.5 * (22 - x) / 2.5, 7.2, name)
    words(c, 6.65, 0.4, "shift of the methyl carbon (ppm)")
    words(c, 11.6, 7.2, "drawn", pos="right", colour=GREY)
