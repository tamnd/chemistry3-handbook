"""M3, Chapter 12, summary. The chapter on one page."""

# names
import math

from _m3 import COMPOSITE, CRACK, LINE, arrow, curve, page, panel, rect, says, words
from _m3_12 import FIBRE, RESIN, cut, limits, resin, thread

from chb.figlib import BACK, FILL, FULL, figure, tint
# end

H = 3.6


@figure("m3-12-summary-composites", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four cards. A pair: a cut through resin with round threads, one carries and one holds. Two limits: the modulus against the share of the volume, with a straight upper and a hollow lower line. The face: the load enters a thread through its side, and the stress climbs from the end. The crack: threads hold the two sides together behind the tip.")
def cards(c):
    page(c, FULL, H)
    wide, high = 6.4, 3.85
    for i, (title, note) in enumerate((("1. a pair", "one carries, the other one holds"), ("2. two limits", "the way they lie decides"), ("3. the face", "the load enters through the side"), ("4. the crack", "threads that slip make it dear"))):
        x, y = 0.2 + 6.65 * (i % 2), 4.75 - 4.1 * (i // 2)
        panel(c, x, y, x + wide, y + high, rf"\textbf{{{title}}}")
        words(c, x + wide / 2, y + 0.33, note, colour="mutedtext")
        a, b = x + 0.5, y + 0.75
        if i == 0:
            cut(c, (a, b, a + 5.4, b + 2.3), 0.27, 0.52, 11, gap=0.05)
        elif i == 1:
            at = lambda u, v, a=a, b=b: (a + 0.3 + 4.8 * u, b + 2.2 * v / 100)
            c.path([at(0, 0), (a + 5.4, b)], arrow="->", width=1.0)
            c.path([at(0, 0), (a + 0.3, b + 2.4)], arrow="->", width=1.0)
            curve(c, at, lambda v: limits(v, 100)[0], 0, 1, colour=COMPOSITE, width=2.2, n=2)
            curve(c, at, lambda v: limits(v, 100)[1], 0, 1, colour=COMPOSITE, width=2.2, n=100)
            words(c, *at(0.36, 66), "side by side", colour=COMPOSITE)
            words(c, *at(0.56, 21), "in a row", colour=COMPOSITE)
        elif i == 2:
            resin(c, a, b + 1.15, a + 5.4, b + 2.35)
            thread(c, a + 0.8, b + 1.75, a + 4.6, b + 1.75, wide=0.4, share=0.45)
            for s in (-1, 1):
                for k in range(3):
                    for q in (-1, 1):
                        u = a + 2.7 + s * (1.7 - 0.4 * k)
                        arrow(c, u - s * 0.15, b + 1.75 + 0.33 * q, u + s * 0.15, b + 1.75 + 0.33 * q, width=1.4)
            pts = [(a + 0.8, b + 0.05), (a + 1.9, b + 0.95), (a + 3.5, b + 0.95), (a + 4.6, b + 0.05)]
            c.path(pts, closed=True, color=FIBRE, width=1.8, fill=tint(FIBRE, 0.8), layer=FILL)
            words(c, a + 2.7, b + 0.45, "stress in it")
        else:
            m, tip = b + 1.15, a + 4.4
            rect(c, a, b, a + 5.4, b + 2.3, colour=LINE, width=1.0, fill=tint(RESIN, 0.55), layer=BACK)
            half = lambda u: 0.38 * math.sqrt(max(0.0, (tip - u) / (tip - a)))
            us = [a + (tip - a) * k / 40 for k in range(41)]
            c.polygon([(u, m + half(u)) for u in us] + [(u, m - half(u)) for u in reversed(us)], fill="#ffffff", color=CRACK, width=1.4, layer=FILL)
            for k in range(10):
                u = a + 0.3 + 0.53 * k
                if k == 0:
                    thread(c, u, b + 0.08, u, m - 0.1, wide=0.13)
                else:
                    thread(c, u, b + 0.08, u, b + 2.22, wide=0.13)
    says(c, 13.35, 0.27, "drawn; the curves are computed for 100 GPa in 3 GPa")
