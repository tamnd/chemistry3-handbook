"""B2, Chapter 12: where chlorophyll takes up light."""

import math

from _b2_12 import BACK, LEAF, graph, page, tint, words

from chb.figlib import FULL, figure

H = 2.6
A = ((430, 1.0, 13), (662, 0.78, 9), (410, 0.55, 14), (615, 0.13, 14))
B = ((453, 1.05, 11), (642, 0.4, 9), (430, 0.35, 14), (595, 0.09, 14))


def hill(kind, x):
    return sum(h * math.exp(-((x - m) ** 2) / (2 * w * w)) for m, h, w in kind)


@figure("b2-12-why-green", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Uptake of light against the wavelength from 380 to 720 nm. Chlorophyll a has a high hill at 430 nm and one at 662 nm. Chlorophyll b has a hill at 453 nm and a "
            "lower one at 642 nm. Between 500 and 570 nm both are close to zero, and this band is shaded green.")
def green(c):
    page(c, FULL, H)
    f = graph(c, (380, 720), (0, 1.35), (1.0, 1.2, 12.9, 5.75), (400, 450, 500, 550, 600, 650, 700), (), "wavelength in nm", "light taken up, drawn")
    (x0, y0), (x1, y1) = f(500, 0), f(570, 1.35)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(LEAF, 0.78), color=None, layer=BACK)
    xs = range(380, 721, 2)
    c.path([f(x, hill(A, x)) for x in xs], color="#0F6868", width=2.0)
    c.path([f(x, hill(B, x)) for x in xs], color="#B45309", width=2.0, dash="dashed")
    words(c, *f(535, 0.75), "green is left")
    words(c, *f(426, 1.22), "430", "#0F6868", "left")
    words(c, *f(462, 1.2), "453", "#B45309", "right")
    words(c, *f(669, 0.86), "662", "#0F6868", "right")
    words(c, *f(634, 0.52), "642", "#B45309", "left")
    words(c, *f(672, 1.1), "chlorophyll a", "#0F6868")
    words(c, *f(610, 0.72), "chlorophyll b", "#B45309")
