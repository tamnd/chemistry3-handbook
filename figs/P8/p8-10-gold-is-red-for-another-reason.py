"""P8, Chapter 10, fig:stl-gold-red. A grain of gold in green and in red light."""

import math

from _p8_10 import BLUE, FILL, GOLD, MAIN, arrow, page, tint, words

from chb.figlib import figure


@figure("p8-10-gold-is-red-for-another-reason", size=(5.3, 2.8), kind="drawing",
     alt="Two rows. In the upper one a green wave comes to a grain of gold whose cloud of electrons is shifted to one side, and behind the grain nearly nothing is left of the wave. In the lower row a red wave passes a grain whose cloud hardly moves, and it goes on with nearly all of its height.")
def gold_is_red_for_another_reason(c):
    page(c, 5.3, 2.8)
    def wave(x0, x1, y, high, long, colour):
        c.path([(x0 + (x1 - x0) * k / 160, y + high * math.sin(2 * math.pi * (x1 - x0) * k / 160 / long)) for k in range(161)], color=colour, width=1.8)
    for y, col, long, name, after, shift, text in ((5.0, "#15803D", 1.35, "green light", 0.1, 0.42, "swallowed"), (1.9, "#DC2626", 1.65, "red light", 0.5, 0.1, "goes on")):
        wave(1.0, 5.4, y, 0.55, long, col)
        wave(8.0, 12.4, y, after, long, col)
        c.circle((6.7, y + shift), 0.72, fill=tint(BLUE, 0.7), color=BLUE, width=0.9, dash="dashed", layer=FILL)
        c.circle((6.7, y), 0.62, fill=tint(GOLD, 0.35), color=GOLD, width=1.2, layer=MAIN)
        c.path([(7.62, y - 0.5), (7.62, y + 0.5)], color=BLUE, width=1.3, arrow="<->") if shift > 0.2 else None
        words(c, 3.2, y + 1.0, name, colour=col)
        words(c, 10.2, y + 1.0, text, colour=col)
    words(c, 6.7, 3.45, ["the electrons (dashed)", "swing as a whole"])
