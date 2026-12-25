"""A3, Chapter 9, fig:clm-gas-instrument. The instrument for gases in its five boxes."""

from _a3_09 import DISTURB, EXTRA, FIRST, SECOND, STEEL, STREAM, box, five, math, np, page, screen, tint, words
from chb.figlib import FULL, figure

H = 3.4


@figure("a3-09-gas-instrument", size=(FULL, H), kind="apparatus",
        alt="A bottle of gas, an entrance for the sample, an oven with a long thin tube wound up in it, a detector with a small flame, and a screen. "
            "Below them stand the five boxes: source, sample, selector, detector and number.")
def draw(c):
    page(c, FULL, H)
    box(c, 0.75, 3.7, 1.85, 6.9, STEEL, 0.55, 1.3, 0.4)
    c.polygon([(1.1, 6.9), (1.5, 6.9), (1.5, 7.35), (1.1, 7.35)], fill=tint(STEEL, 0.3), color=STEEL, width=1.0)
    words(c, 1.3, 5.3, "gas")
    c.path([(1.3, 7.35), (1.3, 7.75), (4.0, 7.75), (4.0, 7.0)], color=STREAM, width=1.6)
    c.polygon([(3.55, 5.9), (4.45, 5.9), (4.45, 7.0), (3.55, 7.0)], fill=tint(FIRST, 0.75), color=FIRST, width=1.1)
    c.arrow((2.75, 6.45), (3.5, 6.45), color=FIRST, width=1.4)
    words(c, 2.95, 6.95, "sample", FIRST)
    c.path([(4.0, 5.9), (4.0, 5.3), (5.5, 5.3)], color=STREAM, width=1.2)
    box(c, 5.0, 3.7, 8.4, 7.3, DISTURB, 0.88, 1.4)
    for k in range(6):
        pts = [(6.7 + (1.15 - 0.03 * k) * math.cos(a), 5.3 + 0.16 * (k - 2.5) + 0.42 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 60)]
        c.path(pts, color=SECOND, width=1.0)
    words(c, 6.7, 6.85, "oven", DISTURB)
    words(c, 6.7, 4.1, "5 to 60 metres", "mutedtext")
    c.path([(7.85, 5.4), (9.6, 5.4), (9.6, 5.75)], color=STREAM, width=1.2)
    c.polygon([(9.35, 5.75), (9.85, 5.75), (9.85, 5.95), (9.35, 5.95)], fill=tint(STEEL, 0.3), color=STEEL, width=1.0)
    c.polygon([(9.6, 7.0), (9.78, 6.45), (9.7, 5.97), (9.5, 5.97), (9.42, 6.45)], fill=tint(DISTURB, 0.45), color=DISTURB, width=1.0)
    box(c, 8.95, 4.6, 10.25, 7.3, EXTRA, None, 1.3)
    words(c, 9.6, 4.15, "flame", EXTRA)
    c.segment((10.25, 6.0), (10.8, 6.0), color="ink", width=1.0)
    f = screen(c, 10.8, 4.6, 13.2, 7.0, [(2, 0.1, 0.9, 0, FIRST), (4, 0.14, 0.6, 0, SECOND), (7, 0.2, 0.8, 0, FIRST)], (0, 9))
    five(c, 0.2, 13.26, 2.2, names={"source": "pushes the gas", "sample": "a small drop", "selector": "tube and oven", "detector": "counts carbon", "number": "time and area"})
