"""A3, Chapter 9, fig:clm-liquid-instrument. The instrument for liquids in its five boxes."""

from _a3_09 import EXTRA, FIRST, GREY, SECOND, STEEL, STREAM, box, field, five, grains, math, np, page, screen, tint, tube, words
from chb.figlib import FULL, figure

H = 3.4


@figure("a3-09-liquid-instrument", size=(FULL, H), kind="apparatus",
        alt="Two bottles, a pump, a loop for the sample, a short column full of powder, a detector with a lamp, and a screen. Below them stand the "
            "five boxes: source, sample, selector, detector and number.")
def draw(c):
    page(c, FULL, H)
    for x, ink, t in ((0.55, STREAM, "A"), (1.6, SECOND, "B")):
        c.path([(x - 0.4, 4.0), (x - 0.4, 5.6), (x - 0.15, 5.95), (x - 0.15, 6.3), (x + 0.15, 6.3), (x + 0.15, 5.95),
                (x + 0.4, 5.6), (x + 0.4, 4.0)], color="ink", width=1.2, closed=True)
        field(c, x - 0.38, 4.03, x + 0.38, 5.2, tint(ink, 0.65))
        words(c, x, 4.6, t)
        c.path([(x, 4.4 + 0.75), (x, 6.9)], color=ink, width=1.1)
    c.path([(0.55, 6.9), (2.95, 6.9), (2.95, 6.1)], color=STREAM, width=1.3)
    c.circle((2.95, 5.45), 0.62, fill=tint(STEEL, 0.55), color="ink", width=1.3)
    c.polygon([(2.7, 5.15), (2.7, 5.75), (3.3, 5.45)], fill="white", color="ink", width=1.0)
    words(c, 2.95, 4.4, "pump")
    c.path([(3.57, 5.45), (4.35, 5.45)], color=STREAM, width=1.5)
    c.circle((4.75, 5.45), 0.4, fill=tint(FIRST, 0.8), color=FIRST, width=1.2)
    c.path([(4.75 + 0.62 * math.cos(a), 6.35 + 0.5 * math.sin(a)) for a in np.linspace(-1.2, 4.34, 50)], color=FIRST, width=1.4)
    words(c, 4.75, 4.4, "loop", FIRST)
    c.path([(5.15, 5.45), (5.8, 5.45)], color=STREAM, width=1.5)
    tube(c, 5.95, 8.65, 5.45, 0.8, fill=tint(STREAM, 0.88))
    grains(c, 6.13, 8.47, 5.08, 5.82, 0.09)
    words(c, 7.3, 4.4, "column", SECOND)
    words(c, 7.3, 6.35, "3 to 25 cm", "mutedtext")
    c.path([(8.85, 5.45), (9.25, 5.45)], color=STREAM, width=1.5)
    box(c, 9.25, 4.8, 10.35, 6.6, EXTRA, None, 1.3)
    c.segment((9.8, 4.8), (9.8, 6.6), color=STREAM, width=2.4)
    c.arrow((9.4, 5.7), (10.25, 5.7), color="#7C3AED", width=1.2)
    words(c, 9.8, 4.4, "light", EXTRA)
    c.segment((10.35, 5.8), (10.8, 5.8), color="ink", width=1.0)
    screen(c, 10.8, 4.6, 13.2, 7.0, [(2, 0.12, 0.35, 0, GREY), (3.6, 0.2, 0.9, 0, SECOND), (6.3, 0.32, 0.7, 0, FIRST)], (0, 9))
    five(c, 0.2, 13.26, 2.2, names={"source": "pump and bottles", "sample": "a loop of tube", "selector": "short and full",
                                 "detector": "sees what is dark", "number": "time and area"})
