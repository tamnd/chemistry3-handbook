"""P1, Chapter 5, fig:lin-flame-colours. A drawing: four flames with a trace of a salt, and the lines that a prism finds in
each. The colours of the flames are the nearest that a screen can show; the places of the lines are measured."""

import math

from _p1_05 import CODES, NAMES, Strip

from chb.figlib import FULL, figure, tint

COLOURS = "real"   # dark mode of the site keeps them

FLAMES = (("Li", "#E11D48"), ("Na", "#F59E0B"), ("K", "#A78BDA"), ("Cs", "#7C8FE6"))


@figure("p1-05-flame-colours", size=(FULL, 2.7), kind="drawing",
        alt="Four burners side by side. The flame with lithium is red, with sodium yellow, with potassium pale violet and "
            "with caesium blue violet. Under each is a dark strip with its lines: lithium has a strong red line, sodium a "
            "yellow one, potassium one far in the red and one in the violet, caesium two blue lines side by side.")
def flame_colours(c):
    for j, (el, col) in enumerate(FLAMES):
        x0 = 3.45 * j
        x = x0 + 1.45
        c.polygon([(x - 0.2, 1.75), (x + 0.2, 1.75), (x + 0.2, 2.6), (x - 0.2, 2.6)], color="muted", width=0.8, fill="light")
        for w, h, k in ((0.45, 2.1, 0.45), (0.27, 1.4, 0.1)):
            side = [(w * math.sin(math.pi * (i / 24) ** 0.62) ** 0.9 + 0.16 * (1 - i / 24), 2.62 + h * i / 24) for i in range(25)]
            c.path([(x + d, y) for d, y in side] + [(x - d, y) for d, y in side[::-1]], closed=True, color=None, width=0,
                   fill=tint(col, k))
        s = Strip(c, x0, x0 + 2.9, 0.4, 1.05, lo=390, hi=790).ground().lines(CODES[el], width=1.8)
        if el == "K":
            for w, _ in CODES["K"][:2]:
                c.segment((s.x(w), 0.4), (s.x(w), 1.05), color="#8E1220", width=1.8)
        s.scale((400, 500, 600, 700), words=False)
        c.text((x, 5.1), NAMES[el], pos="center")
    c.text((6.6, -0.05), "wavelength in nm", pos="below", gap=8)
