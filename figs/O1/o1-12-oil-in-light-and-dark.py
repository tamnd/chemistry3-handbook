"""O1, Chapter 12, fig:rad-oil-light. Peroxides in sunflower oil after six months, in light and in the dark."""

from _o1_12 import OUT, WARM, WRONG, page, tint, words

from chb.figlib import FULL, figure

H = 2.7
# mean and spread in milliequivalents for each kilogram; micrograms of vitamin A in each gram, light, bottle: sahinbodur2025, Table 2
BARS = [(55.66, 14.12, "light"), (43.92, 4.65, "light"), (23.49, 0.48, "dark"), (20.39, 0.41, "dark")]


@figure("o1-12-oil-in-light-and-dark", size=(FULL, H), aspect="auto", kind="graph",
        alt="Four bars. In light and a clear bottle the oil has 56 and 44 milliequivalents of peroxide for each kilogram after six months. In the dark "
            "and a brown bottle it has 23 and 20. A dashed line at 10 marks the limit for food, and all four bars are above it.")
def oil(c):
    page(c, FULL, H)
    x0, y0, k = 1.6, 1.5, 0.066
    c.path([(x0, y0), (x0, y0 + 74 * k)], color="ink", width=0.8, arrow="->")
    for v in range(0, 71, 10):
        c.segment((x0, y0 + v * k), (x0 - 0.1, y0 + v * k), color="ink", width=0.8)
        if v % 20 == 0:
            words(c, x0 - 0.2, y0 + v * k, str(v), pos="left")
    for i, (v, s, place) in enumerate(BARS):
        x = x0 + 1.5 + 2.0 * i + (0.9 if i > 1 else 0)
        c.polygon([(x - 0.65, y0), (x + 0.65, y0), (x + 0.65, y0 + v * k), (x - 0.65, y0 + v * k)],
                  fill=tint(WARM if place == "light" else OUT, 0.55), color="ink", width=0.7)
        c.segment((x, y0 + (v - s) * k), (x, y0 + (v + s) * k), color="ink", width=0.9)
        for u in (v - s, v + s):
            c.segment((x - 0.12, y0 + u * k), (x + 0.12, y0 + u * k), color="ink", width=0.9)
        words(c, x + 0.42, y0 + v * k + 0.25, "%.0f" % v)
    c.segment((x0, y0), (11.0, y0), color="ink", width=0.8)
    c.segment((x0, y0 + 10 * k), (11.0, y0 + 10 * k), color=WRONG, width=1.2, dash="dashed")
    words(c, 11.1, y0 + 10 * k + 0.2, "limit for", WRONG, pos="right")
    words(c, 11.1, y0 + 10 * k - 0.25, "food: 10", WRONG, pos="right")
    for x, a, b in ((x0 + 2.5, "in light,", "clear bottle"), (x0 + 7.4, "in the dark,", "brown bottle")):
        words(c, x, 1.05, a)
        words(c, x, 0.55, b)
    words(c, x0 + 0.25, y0 + 74 * k + 0.05, "peroxides after six months", "mutedtext", pos="right")
