"""M3, Chapter 9, fig:lum-problem-layer. A thin layer on glass, and the two waves that come back."""

import math

from _m3_09 import BACK, BLUE, CRACK, GLASS, LINE, page, ray, rect, words

from chb.figlib import FULL, figure

H = 2.7
COLOURS = "real"


@figure("m3-09-problem-no-reflection", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Left a thin layer with index 1 between air above and glass with index 2 below. A ray comes from above; one ray turns back at the upper face and a second at the lower face. Right the two waves that come back: they are "
            "equally high, and the crest of one stands over the trough of the other; their sum is a flat line.")
def layer(c):
    page(c, FULL, H)
    rect(c, 0.4, 2.2, 6.3, 3.5, colour="#A16207", width=1.1, fill="#F6E7B8", layer=BACK)
    rect(c, 0.4, 0.8, 6.3, 2.2, colour="#5B8FA3", width=1.1, fill=GLASS, layer=BACK)
    ray(c, [(1.7, 6.2), (2.3, 3.5), (2.6, 2.2), (2.85, 1.0)], width=2.4)
    ray(c, [(2.3, 3.5), (2.9, 6.2)], colour=BLUE, width=1.8)
    ray(c, [(2.6, 2.2), (2.9, 3.5), (3.5, 6.2)], colour=CRACK, width=1.8)
    words(c, 6.1, 4.4, "air, 1", pos="left", gap=0)
    words(c, 6.1, 2.85, r"$\text{layer, } n_1$", pos="left", gap=0)
    words(c, 6.1, 1.5, r"$\text{glass, } n_2$", pos="left", gap=0)
    x0, x1 = 7.6, 12.9
    for y, sign, amp, ink, word in ((5.2, 1, 0.5, BLUE, "from the upper face"), (3.5, -1, 0.5, CRACK, "from the lower face"), (1.6, 0, 0, LINE, "both together: nothing")):
        c.segment((x0, y), (x1, y), color="muted", width=0.6, dash="dashed")
        c.path([(x0 + (x1 - x0) * i / 160, y + sign * amp * math.sin(2 * math.pi * 3 * i / 160)) for i in range(161)], color=ink, width=2.0)
        words(c, x0, y + 0.85 if sign else y + 0.35, word, pos="right", gap=0, colour=ink)
    for k in (0.25, 1.25, 2.25):
        x = x0 + (x1 - x0) * k / 3
        c.segment((x, 5.7), (x, 1.6), color="light", width=0.7, layer=BACK)
