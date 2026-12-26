"""O2, Chapter 4, fig:gri-mild-strong. Two hydrides and five groups with C=O."""

import math

import numpy as np
from _o2 import page, tint
from _o2_04 import GREY, say

from chb.figlib import FULL, figure

H = 2.3
GROUPS = (("aldehyde", r"\mathrm{RCHO}", 2, 2), ("ketone", r"\mathrm{R_2CO}", 2, 2), ("ester", r"\mathrm{RCOOR'}", 1, 2), ("acid", r"\mathrm{RCOOH}", 0, 2),
          ("amide", r"\mathrm{RCONH_2}", 0, 2))
INK = "#0F6868"


@figure("o2-04-mild-and-strong", size=(FULL, H), kind="drawing",
        alt="A table with two rows and five columns. The mild hydride with boron has full circles at aldehyde and ketone, a half circle at ester, and open circles at acid and amide. The strong hydride "
            "with aluminium has five full circles. An arrow under the table goes from poor and easy on the left to less poor and slow on the right.")
def table(c):
    page(c, FULL, H)
    for k, (name, formula, *values) in enumerate(GROUPS):
        x = 4.9 + 1.85 * k
        c.label((x, 5.35), formula, pos="center")
        say(c, x, 4.8, name, "mutedtext")
        for y, v in zip((3.6, 2.2), values, strict=True):
            c.circle((x, y), 0.32, color=INK, width=1.2, fill=INK if v == 2 else "white")
            if v == 1:
                t = np.linspace(math.pi / 2, 3 * math.pi / 2, 40)
                c.polygon([(x + 0.32 * math.cos(a), y + 0.32 * math.sin(a)) for a in t], color=INK, fill=INK, width=0.4)
    for y, name, formula in ((3.6, "mild", r"\mathrm{NaBH_4}"), (2.2, "strong", r"\mathrm{LiAlH_4}")):
        say(c, 0.3, y, name, pos="right")
        c.label((2.75, y), formula, pos="center")
    for y in (4.4, 2.9, 1.5):
        c.segment((0.2, y), (13.25, y), color="light", width=0.8)
    c.arrow((4.6, 0.95), (12.7, 0.95), color=GREY, width=1.0)
    say(c, 4.6, 0.45, "the carbon atom is poor", "mutedtext", "right")
    say(c, 12.7, 0.45, "a neighbour pushes", "mutedtext", "left")
