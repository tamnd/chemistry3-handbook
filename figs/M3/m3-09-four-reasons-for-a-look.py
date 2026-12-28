"""M3, Chapter 9, fig:lum-four. Clear, white, coloured and shiny: what the electrons do and how many faces there are."""

import numpy as np
from _m3_09 import BACK, BLUE, FILL, GLASS, GREEN, GREY, MARK, METAL, RED, cross, grains, page, panel, ray, rect, shrink, to, words

from chb.figlib import FULL, figure

H = 3.3
COLOURS = "real"


@figure("m3-09-four-reasons-for-a-look", size=(FULL, H), kind="drawing",
        alt="Four cards. Clear, with window glass: a wide gap and two faces, and the ray goes through. White, with salt and paper: a wide gap and many faces, and the light comes back on all sides. Coloured, "
            "with ruby and rust: an arrow of light lifts an electron over a small step, and one colour is missing. Shiny, with a metal: free electrons, and the ray is thrown back at one angle.")
def four(c):
    page(c, FULL, H)
    g = np.random.default_rng(8)
    for i, (name, thing, sub, ink) in enumerate((("clear", "window glass, water", ["wide gap,", "few faces"], "#5B8FA3"), ("white", "salt, snow, paper", ["wide gap,", "many faces"], GREY),
                                                  ("coloured", "ruby, rust", ["a step that takes", "some photons"], RED), ("shiny", "copper, silver", ["free electrons", "throw light back"], METAL))):
        x = 0.2 + 3.3 * i
        panel(c, x, 0.25, x + 3.15, 8.1, name, ink)
        m = x + 1.575
        # the bands
        a, b = x + 0.75, x + 2.4
        top = 6.55 if name in ("clear", "white") else 6.1 if name == "coloured" else 5.75
        for k in range(6):
            y = 5.0 + 0.09 * k
            c.segment((a, y), (b, y), color="ink", width=1.6)
        for k in range(6):
            y = top + 0.09 * k
            if name == "shiny":
                y = 5.45 + 0.09 * k
            c.segment((a, y), (b, y), color="muted", width=0.8)
        if name in ("clear", "white"):
            ray(c, [(m, 5.47), (m, 6.15)], width=1.8)
            cross(c, m, 6.33, 0.1)
        elif name == "coloured":
            ray(c, [(m, 5.47), (m, 6.12)], colour=BLUE, width=2.0)
        else:
            ray(c, [(m, 5.42), (m, 5.88)], width=1.8)
        # the thing
        if name == "clear":
            rect(c, x + 0.5, 3.0, x + 2.65, 3.8, colour="#5B8FA3", fill=GLASS, width=1.1, layer=BACK)
            ray(c, [(m - 0.35, 4.6), (m - 0.1, 3.8), (m + 0.1, 3.0), (m + 0.35, 2.25)], width=2.2)
        elif name == "white":
            for cell in grains(x + 0.5, 2.55, x + 2.65, 3.8, 0.36, 9):
                c.polygon(shrink(cell, 0.14), color="#9CA3AF", width=0.6, fill="#FFFFFF", layer=FILL)
            ray(c, [(m, 4.6), (m, 3.75)], width=2.2, tip=False)
            for d in (35, 75, 110, 145):
                ray(c, [to((m, 3.6), d, 0.15), to((m, 3.6), d, 1.05)], width=1.2)
        elif name == "coloured":
            rect(c, x + 0.5, 2.7, x + 2.65, 3.8, colour="#9F1239", fill="#E5798F", width=1.1, layer=BACK)
            ray(c, [(m - 0.4, 4.6), (m - 0.25, 3.8)], width=2.2, tip=False)
            for k, ink2 in enumerate((BLUE, GREEN, RED)):
                stop = (3.3, 3.05, 2.2)[k]
                c.path([(m - 0.35 + 0.22 * k, 3.8), (m - 0.35 + 0.22 * k + (0.1 if k == 2 else 0.03), stop)], color=ink2, width=1.8, arrow="->" if k == 2 else None, layer=MARK)
        else:
            rect(c, x + 0.5, 2.7, x + 2.65, 3.6, colour=METAL, fill="#C3C9D1", width=1.1, layer=BACK)
            ray(c, [(m - 0.75, 4.6), (m, 3.6), (m + 0.75, 4.6)], width=2.2)
        words(c, m, 1.72, sub)
        words(c, m, 0.72, thing, colour="mutedtext")
