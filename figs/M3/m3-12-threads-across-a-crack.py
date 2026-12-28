"""M3, Chapter 12, section 5. Threads that still hold behind the tip of a crack."""

# names
import math

from _m3 import CRACK, GREY, LINE, RIGHT, arrow, page, rect, says, words
from _m3_12 import RESIN, thread

from chb.figlib import BACK, FILL, FULL, MAIN, figure, tint
# end

H = 3.1


@figure("m3-12-threads-across-a-crack", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A block of resin with upright threads. A crack has come from the left, wide open there and closed at its tip on the right. Near the tip the threads still cross the crack and pull its faces together. Far on the left the threads are drawn out of their holes and hold nothing. On the right of the tip the threads are whole.")
def across(c):
    page(c, FULL, H)
    x0, x1, y0, y1, y, tip = 0.4, 13.0, 1.55, 6.3, 3.95, 10.2
    half = lambda u: 0.62 * math.sqrt(max(0.0, (tip - u) / (tip - x0)))
    rect(c, x0, y0, x1, y1, colour=LINE, width=1.1, fill=tint(RESIN, 0.55), layer=BACK)
    us = [x0 + (tip - x0) * k / 60 for k in range(61)]
    c.polygon([(u, y + half(u)) for u in us] + [(u, y - half(u)) for u in reversed(us)], fill="#ffffff", color=CRACK, width=1.4, layer=FILL)
    for k in range(15):
        u = x0 + 0.5 + 0.83 * k
        h = half(u)
        if k < 4:
            out = 0.85 * h + 0.16
            up = k % 2 == 0
            s = 1 if up else -1
            thread(c, u, y + s * (h - out), u, y1 - 0.12 if up else y0 + 0.12, wide=0.17)
            v = y - s * h
            c.path([(u - 0.1, v), (u - 0.1, v - s * 0.55), (u + 0.1, v - s * 0.55), (u + 0.1, v)], closed=True, color=LINE, width=0.8, fill="#ffffff", layer=MAIN)
            thread(c, u, v - s * 0.6, u, y0 + 0.12 if up else y1 - 0.12, wide=0.17)
        else:
            thread(c, u, y0 + 0.12, u, y1 - 0.12, wide=0.17)
    for a, b, t, colour in ((0.6, 3.6, "slipped out", "mutedtext"), (4.0, 9.7, "these hold and rub", RIGHT), (10.5, 12.9, "not reached yet", "mutedtext")):
        c.segment((a, 1.25), (b, 1.25), color=GREY if colour == "mutedtext" else colour, width=1.4)
        words(c, (a + b) / 2, 0.88, t, colour=colour)
    arrow(c, 11.6, 7.1, tip + 0.1, y + 0.15, colour=CRACK, width=1.4)
    words(c, 11.7, 7.15, "tip", pos="right", colour=CRACK)
    for u in (2.2, 5.2):
        arrow(c, u, y1, u, y1 + 0.85, width=3.0)
    says(c, 13.35, 0.25, "drawn")
