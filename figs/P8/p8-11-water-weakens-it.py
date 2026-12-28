"""P8, Chapter 11, fig:dlv-water-weakens-it. The Hamaker constant of five stuffs in air and in water"""

from _p8_11 import GRAIN, WATER, page, tint, words

from chb.figlib import figure


@figure("p8-11-water-weakens-it", size=(5.3, 2.75), kind="graph", aspect="auto",
     alt="Bars for five stuffs in units of ten to the minus twenty joules. Silica 6.5 in air and 0.8 in water, mica 9.9 and 2.1, polystyrene 6.6 and 0.95, Teflon 2.75 and 0.33. Gold has no value in air, and in water 40 calculated and 25 measured.")
def water_weakens_it(c):
    page(c, 5.3, 2.75)
    ROWS = [("silica", 6.50, 0.80, "0.77 to 0.84"), ("mica", 9.86, 2.10, "2.0 to 2.2"), ("polystyrene", 6.58, 0.95, "0.95"), ("Teflon", 2.75, 0.33, "0.33")]
    s = 0.52
    for k, (n, a, w, t) in enumerate(ROWS):
        y = 6.0 - 1.12 * k
        words(c, 2.5, y, n, pos="left")
        c.polygon([(2.8, y + 0.04), (2.8 + s * a, y + 0.04), (2.8 + s * a, y + 0.36), (2.8, y + 0.36)], fill=tint(GRAIN, 0.65), color=GRAIN, width=0.7)
        c.polygon([(2.8, y - 0.36), (2.8 + s * w, y - 0.36), (2.8 + s * w, y - 0.04), (2.8, y - 0.04)], fill=tint(WATER, 0.3), color=WATER, width=0.7)
        words(c, 2.95 + s * a, y + 0.2, f"{a:.2f}" + (" in air" if k == 0 else ""), pos="right", size="small")
        words(c, 2.95 + s * w, y - 0.2, t + (" in water" if k == 0 else ""), pos="right", size="small", colour=WATER)
    y = 6.0 - 1.12 * 4
    words(c, 2.5, y, "gold", pos="left")
    c.polygon([(2.8, y - 0.36), (12.4, y - 0.36), (12.4, y - 0.04), (2.8, y - 0.04)], fill=tint(WATER, 0.3), color=WATER, width=0.7)
    c.polygon([(7.4, y - 0.46), (7.6, y - 0.46), (7.75, y + 0.06), (7.55, y + 0.06)], fill="white", color="white", width=0.6)
    words(c, 2.95, y + 0.24, "no value in air", pos="right", size="small", colour="mutedtext")
    words(c, 7.3, y + 0.24, "40 calculated, 25 measured (bar cut)", pos="right", size="small", colour=WATER)
    words(c, 13.3, 0.4, "in units of $10^{-20}$ J", pos="left", size="small", colour="mutedtext")
