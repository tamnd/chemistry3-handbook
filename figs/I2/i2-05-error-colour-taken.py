"""I2, Chapter 5, fig:hue-error. The wrong sentence and the right one about a purple solution."""

import numpy as np
from _i2_05 import bite, colour, cross, glass, hook, light, page, panel
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("i2-05-error-colour-taken", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Two boxes with the same purple glass. Left, with a cross: a purple arrow ends in the glass, and the words are: it takes purple light. Right, with a hook: a green "
            "arrow ends in the glass, and a red and a blue arrow come out; the words are: it takes green light, and the rest looks purple.")
def error_colour_taken(c):
    page(c, FULL, 2.0)
    hue = colour(np.power(10.0, -1.4 * bite(535)))
    for x, good in ((0.1, False), (6.8, True)):
        panel(c, x, 0.1, x + 6.55, 4.95)
        glass(c, x + 3.3, 1.75, hue, 1.7, 2.6, 0.78)
        (hook if good else cross)(c, x + 0.5, 4.5, 0.18)
        if good:
            c.arrow((x + 0.8, 3.0), (x + 3.2, 3.0), color=light(532), width=2.6)
            for y, nm in ((3.4, 640), (2.6, 455)):
                c.arrow((x + 0.8, y), (x + 5.7, y), color=light(nm), width=2.6)
        else:
            c.arrow((x + 0.8, 3.0), (x + 3.2, 3.0), color=hue, width=2.6)
        rows = ("It takes green light.", "The rest looks purple.") if good else ("It takes purple light,", "so it looks purple.")
        for k, words in enumerate(rows):
            c.text((x + 3.3, 1.05 - 0.5 * k), r"\strut " + words, gap=0)
