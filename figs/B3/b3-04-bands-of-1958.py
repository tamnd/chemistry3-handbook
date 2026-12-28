"""B3, Chapter 4, fig:rpl-bands. Bands after 0 to 4 doublings for the plan half, computed with _b3_04.half and _b3_04.light. The place of a band is drawn, not measured."""

from _b3 import GREY, page
from _b3_01 import words
from _b3_04 import half, heavy, level, light, tube
from chb.figlib import FULL, figure


@figure("b3-04-bands-of-1958", size=(FULL, 2.55), aspect="auto", kind="spectrum",
        alt="Five tubes. At the start one band at the heavy place. After one doubling one band in the middle. After two, three and four doublings a middle band that gets paler, with 50, 25 and 12.5 percent, and a light band that gets darker.")
def bands(c):
    page(c, FULL, 2.55)
    y, h = 1.0, 5.2
    for where, name in ((0, "light"), (0.5, "half and half"), (1, "heavy")):
        v = level(y, h, where)
        c.segment((2.55, v), (13.3, v), color="#D5D9DE", width=0.8, dash="dashed")
        words(c, 2.4, v, name, "left")
    for g in range(5):
        x = 3.35 + 2.12 * g
        shares = {0: light(g), 0.5: half(g), 1: heavy(g)}
        tube(c, x, y, 0.95, h, shares, 0.32)
        for where, s in shares.items():
            if s > 0.004:
                words(c, x + 0.55, level(y, h, where) + 0.26, f"{100 * s:g}\\%", "right", GREY)
        words(c, x, 0.5, str(g))
    words(c, 2.4, 0.5, "doublings", "left")
