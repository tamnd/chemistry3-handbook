"""T2, Chapter 12, fig:mbr-pores-of-four-sizes. What each membrane holds back, on an axis in powers of ten."""

import math

from _t2 import BACK, GREY, MARK, STILL, WATER, page, tint, words
from _t2_01 import rect
from _t2_12 import SALT, held

from chb.figlib import FULL, figure


@figure("t2-12-pores-of-four-sizes", size=(FULL, 2.9), kind="drawing",
        alt="An axis of sizes from 0.1 nanometres to 100 micrometres with an ion, a protein, a virus, a bacterium and a grain of "
            "sand. Five bars show what each membrane holds back: a coarse filter from 1 micrometre, microfiltration from 50 "
            "nanometres, ultrafiltration from 3, nanofiltration from 1, and the dense skin everything.")
def views(c):
    page(c, FULL, 2.9)
    g = lambda e: 4.3 + (e + 1) * 1.45
    for e, t in ((-1, "0.1 nm"), (0, "1 nm"), (1, "10 nm"), (2, "100 nm"), (3, "1 µm"), (4, "10 µm"), (5, "100 µm")):
        c.segment((g(e), 1.3), (g(e), 5.6), color=tint(GREY, 0.65), width=0.5, layer=BACK)
        words(c, g(e), 0.95, t)
    for i, (name, e, ink) in enumerate((("coarse filter", 3, STILL), ("microfiltration", math.log10(50), STILL), ("ultrafiltration", math.log10(3), STILL), ("nanofiltration", 0, STILL), ("dense skin", -0.7, WATER))):
        y = 5.2 - 0.85 * i
        words(c, 3.2, y, name, pos="left", colour=ink)
        rect(c, g(e), y - 0.24, 13.0, y + 0.24, colour=ink, fill=ink, k=0.6)
    words(c, 8.65, 0.4, "size of what is held back", colour="mutedtext")
    for e, name in ((-0.45, "ions"), (0.75, "protein"), (2, "virus"), (3.1, "bacterium"), (4.75, "sand")):
        words(c, g(e), 6.75, name)
        c.circle((g(e), 6.25), {"ions": 0.05, "protein": 0.09, "virus": 0.13, "bacterium": 0.17, "sand": 0.22}[name], fill=SALT if name == "ions" else GREY, color=GREY, width=0.4, layer=MARK)
