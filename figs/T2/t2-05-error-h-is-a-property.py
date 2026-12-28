"""T2, Chapter 5, fig:cnv-error-h-is-a-property. One label on a bottle, and the same water at four walls."""

from _t2 import RIGHT, WATER, WRONG, cross, hatch, hook, words
from _t2_05 import BACK, FILL, page, rect, stream

from chb.figlib import FULL, figure

WALLS = ((570, ["still", "water"], 0.60), (2900, ["pipe,", "0.8 m/s"], 0.60), (4000, ["it", "boils"], 0.68), (34500, ["pipe,", "10 m/s"], 0.60))      # from Section 5.1


@figure("t2-05-error-h-is-a-property", size=(FULL, 2.9), kind="drawing",
        alt="On the left a bottle of water with the label h equals 2900 and a cross. On the right the same water at four walls. The film "
            "gets thinner from 1.1 millimetres to 0.02 millimetres, and h grows from 570 to 34500.")
def views(c):
    page(c, FULL, 2.9)
    # the bottle
    c.path([(1.6, 6.0), (1.6, 5.4), (0.9, 4.7), (0.9, 1.7), (3.1, 1.7), (3.1, 4.7), (2.4, 5.4), (2.4, 6.0)], color="ink", width=1.4)
    rect(c, 0.95, 1.75, 3.05, 4.5, colour=None, fill=WATER, k=0.75, width=0, layer=BACK)
    c.path([(1.5, 6.0), (2.5, 6.0), (2.5, 6.3), (1.5, 6.3), (1.5, 6.0)], color="ink", width=1.0)
    c.polygon([(1.1, 2.4), (2.9, 2.4), (2.9, 3.9), (1.1, 3.9)], fill="white", color="ink", width=0.8)
    words(c, 2.0, 3.45, "water")
    words(c, 2.0, 2.85, "$h = 2900$")
    cross(c, 2.0, 1.0)
    words(c, 2.0, 7.0, "one label for a liquid", colour=WRONG)
    for i, (h, name, lam) in enumerate(WALLS):
        x = 4.6 + 2.2 * i
        film = 1000 * lam / h
        wide = 0.85 * film
        hatch(c, x, 1.7, x + 0.3, 5.4)
        rect(c, x + 0.3, 1.7, x + 1.9, 5.4, colour=None, fill=WATER, k=0.8, width=0, layer=BACK)
        rect(c, x + 0.3, 1.7, x + 0.3 + wide, 5.4, colour=None, fill="#8F5B00", k=0.45, width=0, layer=FILL)
        for z in (2.4, 3.2, 4.0, 4.8):
            n = (0, 0.4, 0, 0.75)[i]
            if n:
                stream(c, (x + 1.45, z - n / 2), (x + 1.45, z + n / 2), width=1.1)
        if name[1] == "boils":
            for a, z, r in ((0.55, 2.3, 0.1), (0.75, 2.9, 0.14), (0.6, 3.6, 0.12), (1.0, 4.1, 0.17), (0.65, 4.7, 0.14), (1.45, 3.1, 0.15), (1.5, 4.8, 0.19)):
                c.circle((x + a, z), r, fill="white", color=WATER, width=0.8)
        words(c, x + 1.0, 5.95, name, colour=WATER)
        words(c, x + 1.0, 1.3, (f"$h$ = {h:,}" if h > 9999 else f"$h$ = {h}"))
        words(c, x + 1.0, 0.8, f"{film:.2g} mm")
    words(c, 8.7, 7.0, "the same water at four walls", colour=RIGHT)
    hook(c, 12.9, 7.0)
    words(c, 13.2, 0.3, "ochre: the film, and below it how thick it is", pos="left", colour="mutedtext")
