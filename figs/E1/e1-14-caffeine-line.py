"""E1, Chapter 14, fig:day-caffeine. The cups of an invented day, end to end, beside two lines of the authority."""

from _e1 import page
from _e1_14 import box, say

from chb.figlib import WIDE, figure

CUPS = (("coffee", 90, "#7A4A2A", "white"), ("tea", 50, "#C98A4B", "ink"), ("cola", 40, "#4B2E2E", "white"), ("", 25, "#9A6B4F", "white"))
assert sum(v for _, v, _, _ in CUPS) == 205


@figure("e1-14-caffeine-line", size=(WIDE, 2.15), kind="graph",
        alt="A bar on an axis from 0 to 400 mg of caffeine: coffee 90, black tea 50, cola 40 and chocolate 25, together 205 mg. Lines stand at 200 mg, for women who are pregnant or breastfeed, "
            "and at 400 mg, for healthy adults who are not. Under the bar is an empty bar for your own day.")
def caffeine(c):
    page(c, WIDE, 2.15)
    x0, k = 1.6, 0.0205
    x, y = x0, 2.6
    for name, v, fill, ink in CUPS:
        box(c, x, y, x + k * v, y + 0.75, fill=fill, width=0.8)
        say(c, x + k * v / 2, y + 0.375, name, ink)
        x += k * v
    say(c, x + 0.15, y + 0.375, "205 mg", pos="right")
    say(c, x - k * 11, y - 0.28, "chocolate", "muted", "left")
    say(c, x0 - 0.2, y + 0.375, "invented", pos="left")
    box(c, x0, 1.2, x0 + k * 400, 1.95, colour="muted", width=0.8)
    say(c, x0 - 0.2, 1.575, "yours", pos="left")
    c.segment((x0, 0.85), (x0 + k * 410, 0.85), color="ink", width=1.0)
    for v in range(0, 401, 100):
        c.segment((x0 + k * v, 0.75), (x0 + k * v, 0.95), color="ink", width=0.8)
        say(c, x0 + k * v, 0.42, str(v) + (" mg" if v == 400 else ""), "muted")
    for v, a, b in ((200, "pregnant, or", "breastfeeding"), (400, "healthy adults,", "not pregnant")):
        c.segment((x0 + k * v, 0.85), (x0 + k * v, 4.0), color="#BE123C", width=1.3, dash="dashed")
        say(c, x0 + k * v - (0.0 if v == 200 else 0.3), 4.92, a, "#BE123C")
        say(c, x0 + k * v - (0.0 if v == 200 else 0.3), 4.42, b, "#BE123C")
