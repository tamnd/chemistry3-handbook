"""T3, Chapter 3, fig:cta-opening. The product and the heap of the opening question on one balance."""

import math

from _t3 import GONE, MASS, STRUT, block, heap, page, ruler, says, words
from _t3_03 import e_of

from chb.figlib import figure

ONE, A = 0.05, 0.36


@figure("t3-03-opening-balance", size=(5.3, 3.6), kind="drawing",
        alt="A balance with two pans. On the left pan, which hangs high, lie 20 squares of product, one kilogram. On the right pan, which hangs low, lies a heap of 32 and a half hatched squares, 1.63 kilograms of waste. A note on the pillar says that the yield is 95 percent.")
def balance(c):
    page(c, 5.3, 3.6)
    waste = e_of(0.40, 0.95)
    mid, tip, arm, lean = 6.7, 7.9, 4.0, math.radians(7)
    c.polygon([(mid - 1.5, 0.55), (mid + 1.5, 0.55), (mid + 1.2, 0.85), (mid - 1.2, 0.85)], fill="light", color="ink", width=0.9)
    c.segment((mid, 0.85), (mid, tip), width=2.4)
    left, right = (mid - arm * math.cos(lean), tip + arm * math.sin(lean)), (mid + arm * math.cos(lean), tip - arm * math.sin(lean))
    c.segment(left, right, width=2.2)
    c.circle((mid, tip), 0.13, fill="ink", color="ink", width=0.5)
    for (x, y), half in ((left, 1.5), (right, 1.9)):
        floor = y - 4.6
        for s in (-1, 1):
            c.segment((x, y), (x + s * half, floor), color="muted", width=0.7)
        c.path([(x - half, floor), (x - half + 0.25, floor - 0.22), (x + half - 0.25, floor - 0.22), (x + half, floor)], width=1.3, closed=True, fill="white")
    block(c, left[0] - 2.5 * A, left[1] - 4.6, 1.0, ONE, A, cols=5)
    heap(c, right[0], right[1] - 4.6, waste, ONE, A, base=8)
    words(c, left[0], left[1] - 5.3, ["product, 1.00 kg"], colour=MASS)
    words(c, right[0], right[1] - 5.3, ["in the bin, 1.63 kg"], colour=GONE)
    c.rounded_rect(mid - 1.35, 3.3, mid + 1.35, 4.5, 0.1, fill="white", color="ink", width=0.9)
    words(c, mid, 3.9, ["yield", "95\\%"])
    ruler(c, 0.35, 0.25, "50 g", A)
    says(c, 13.2, 0.3, "computed for one kilogram")
