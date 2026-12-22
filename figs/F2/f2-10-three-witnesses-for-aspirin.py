"""F2, Chapter 10, fig:mel-three-witnesses. An invented page of a notebook: a plate, a melting range and a mix, for a solid that should be aspirin."""

import math

from _f2_04 import STEEL
from _f2_10 import MELT, page, tint, tube

from chb.figlib import FULL, figure


@figure("f2-10-three-witnesses-for-aspirin", size=(FULL, 3.4), kind="drawing",
        alt="A page of a notebook in three parts. A plate with three lanes: salicylic acid has a spot at 0.56 of the way, the product and real aspirin have one spot each at the same height, 0.80. "
            "The melting range: first wet 134.5, clear 136.0 degrees Celsius. The mix with real aspirin: first wet 134.5, clear 136.0. At the end: one substance, and it is aspirin.")
def three(c):
    c.view(-0.2, 19.2, -0.2, 9.7)
    page(c, [], w=19.0, h=9.5, lines_from=0.2, step=0.9)
    c.rounded_rect(2.0, 2.2, 6.2, 8.4, 0.05, fill="#F6F6F3", color="ink", width=0.9)
    c.segment((2.0, 3.0), (6.2, 3.0), color=STEEL, width=0.6)
    c.segment((2.0, 7.8), (6.2, 7.8), color=STEEL, width=0.6, dash="dashed")
    for x, h, name in ((2.8, 5.7, "S"), (4.1, 6.84, "P"), (5.4, 6.84, "A")):
        c.path([(x + 0.3 * math.cos(t / 10), h + 0.24 * math.sin(t / 10)) for t in range(63)], closed=True, fill=tint(MELT, 0.4), color=MELT, width=0.7)
        c.text((x, 2.6), name, gap=0, size="small")
    c.text((4.75, 1.45), "S salicylic acid, P product, A aspirin", gap=0, size="footnotesize")
    for x, name, seed in ((9.0, "P", 3), (14.4, "P + A", 7)):
        tube(c, x, 3.2, "last crystal", seed=seed, long=4.8)
        c.text((x, 2.4), name, gap=0, size="small")
        for k, line in enumerate(("first wet", "134.5 °C", "clear", "136.0 °C")):
            c.text((x + 1.1, 6.95 - 0.9 * k), line, pos="right", gap=0, size="small")
    c.text((13.3, 1.45), "one spot, a short range, no fall: P is aspirin", gap=0, size="small")
