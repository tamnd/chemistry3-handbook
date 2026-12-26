"""B2, Chapter 10, fig:rsp-bands. What a spectroscope shows of loaded and of empty cytochromes."""

import math

from _b2_10 import SMALL, cyt, np, page, rect, say
from chb.figlib import FULL, figure

H = 2.6


@figure("b2-10-bands-of-iron", size=(FULL, H), kind="spectrum",
        alt="Two long strips with the colours of the spectrum from 500 to 640 nanometres. In the upper strip, for loaded cytochromes, stand three "
            "narrow dark bands, at 550, about 565 and 605 nanometres. In the lower strip, for empty cytochrome c, is only one broad and faint band "
            "near 530.")
def draw(c):
    page(c, FULL, H)
    x0, x1 = 0.7, 12.9
    at = lambda n: x0 + (n - 500) / 140 * (x1 - x0)
    KEY = ((500, (0, 146, 98)), (530, (62, 180, 50)), (560, (170, 196, 30)), (580, (238, 200, 20)), (600, (240, 140, 20)), (620, (222, 70, 30)), (640, (196, 32, 32)))


    def light(n):
        for (a, p), (b, q) in zip(KEY, KEY[1:], strict=False):
            if a <= n <= b:
                return np.array(p) + (n - a) / (b - a) * (np.array(q) - np.array(p))


    UP = ((550, 2.2, 0.9), (565, 3.2, 0.7), (605, 3.4, 0.8))
    LOW = ((530, 11.0, 0.38),)
    for y0, bands, words in ((3.75, UP, r"\textbf{loaded} cytochromes"), (1.35, LOW, r"\textbf{empty} cytochrome \textit{c}")):
        for k in range(280):
            n = 500.25 + 0.5 * k
            dark = 1 - sum(d * math.exp(-0.5 * ((n - m) / w) ** 2) for m, w, d in bands)
            r, g, b = (int(v * max(0.0, dark)) for v in light(n))
            rect(c, at(n - 0.25), y0, at(min(640, n + 0.75)), y0 + 1.15, f"#{r:02X}{g:02X}{b:02X}")
        rect(c, x0, y0, x1, y0 + 1.15, None, "ink", 0.8)
        say(c, x0, y0 + 1.75 if y0 > 3 else y0 + 1.42, words, "right")
    for n, t in ((550, r"cyt.\ \textit{c}, 550"), (565, r"\textit{b}, 565"), (605, r"\textit{a}, 605")):
        c.segment((at(n), 4.92), (at(n), 5.12), width=0.8)
        say(c, at(n) - (0.35 if n == 550 else -0.35 if n == 565 else 0), 5.4, t)
    say(c, at(530) + 1.3, 2.77, "about 530, broad and faint", "right")
    for n in range(500, 641, 20):
        c.segment((at(n), 1.35), (at(n), 1.25), width=0.7)
        say(c, at(n), 1.0, str(n), size=SMALL)
    say(c, 6.8, 0.45, "colour of the light: wavelength, nm")
