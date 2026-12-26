"""A3, Chapter 9, fig:clm-detectors. What three detectors see and what they do not see."""

from _a3_09 import DISTURB, EXTRA, GREY, box, lines, page, words
from chb.figlib import FULL, figure

H = 3.0


@figure("a3-09-detectors-of-columns", size=(FULL, H), kind="drawing",
        alt="A table with three rows. A flame sees compounds of carbon that burn, and is blind to water, air and carbon dioxide. Ultraviolet light "
            "sees what takes up light, such as caffeine, and is blind to sugar and salt. A mass spectrometer sees the pieces of nearly everything "
            "that can become an ion, and is blind to what does not become one.")
def draw(c):
    page(c, FULL, H)
    rows = (("flame", DISTURB, ["carbon that can burn:", "scents, oils"], ["water, air,", "carbon dioxide"]),
            ("light", "#7C3AED", ["what takes up its light:", "caffeine, benzoic acid"], ["sugar, salt"]),
            ("mass", EXTRA, ["what becomes an ion,", "with the mass of its pieces"], ["what does not", "become an ion"]))
    for x, t in ((5.6, "sees"), (10.9, "is blind to")):
        words(c, x, 7.15, t)
    for k, (name, ink, a, b) in enumerate(rows):
        y = 5.7 - 2.2 * k
        box(c, 0.2, y - 0.9, 2.6, y + 0.9, ink, 0.85, 1.2)
        words(c, 1.4, y, name, ink)
        box(c, 2.8, y - 0.9, 8.4, y + 0.9, GREY, None)
        box(c, 8.6, y - 0.9, 13.26, y + 0.9, GREY, 0.88)
        lines(c, 5.6, y + 0.22 * (len(a) - 1), a)
        lines(c, 10.9, y + 0.22 * (len(b) - 1), b)
