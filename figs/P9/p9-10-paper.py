"""P9, Chapter 10: the colours of old newspaper. They are drawn as we expect them, and nobody measured them for this book."""

from itertools import pairwise

from _p9_10 import FULL, GREY, INK, bold, figure, page, words

COLOURS = "real"                                           # the colours are the content here
STEPS = ("#EFEEE8", "#ECE8D9", "#E8E0C6", "#E2D5AF", "#D9C795", "#CDB57B", "#BD9F60")


def light(h):
    """How bright a colour is, from 0 to 1, by the rule of the web (WCAG)."""
    v = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    v = [a / 12.92 if a <= 0.04045 else ((a + 0.055) / 1.055) ** 2.4 for a in v]
    return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]


assert all(light(a) > light(b) for a, b in pairwise(STEPS))


@figure("p9-10-lab-scale", size=(FULL, 1.3), aspect="auto", kind="drawing",
        alt="Seven squares in a row with the numbers 0 to 6. Their colour goes from the light grey of new newspaper to dark yellow.")
def scale(c):
    """fig:ktn-lab-scale."""
    page(c, 1.3)
    for k, h in enumerate(STEPS):
        x = 0.35 + 1.83 * k
        c.polygon([(x, 0.95), (x + 1.7, 0.95), (x + 1.7, 2.75), (x, 2.75)], fill=h, color=GREY, width=0.6)
        words(c, x + 0.85, 0.5, bold(str(k)))
    words(c, 0.35, 3.05, "new paper", "right")
    words(c, 13.03, 3.05, "dark yellow", "left")


@figure("p9-10-check-old-newspaper", size=(FULL, 1.7), aspect="auto", kind="drawing",
        alt="Three strips of newspaper with the letters A, B and C. A is light grey, B is yellow, and C is light grey like A.")
def check(c):
    """fig:ktn-check-paper."""
    page(c, 1.7)
    for k, (name, s) in enumerate((("A", 1), ("B", 4), ("C", 1))):
        x = 0.8 + 4.3 * k
        c.polygon([(x, 0.95), (x + 3.4, 0.95), (x + 3.4, 3.7), (x, 3.7)], fill=STEPS[s], color=GREY, width=0.6)
        for j in range(5):
            c.segment((x + 0.3, 3.2 - 0.42 * j), (x + (3.1 if j < 4 else 2.0), 3.2 - 0.42 * j), color=INK, width=1.0, dash="dotted")
        words(c, x + 1.7, 0.5, bold(name))
