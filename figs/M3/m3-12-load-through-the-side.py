"""M3, Chapter 12, section 4. How a pull gets into a thread that nobody holds."""

# names
from _m3 import PULL, arrow, page, says, words
from _m3_12 import FIBRE, resin, thread

from chb.figlib import BACK, FULL, figure, tint
# end

H = 3.3


@figure("m3-12-load-through-the-side", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Above, a level thread inside a block of resin. Two thick arrows pull the resin to the left and to the right. Small arrows on the skin of the thread point outwards from its middle, on the left half to the left and on the right half to the right. Below, the stress in the thread: zero at both ends, a straight rise from each end and a flat top in the middle.")
def side(c):
    page(c, FULL, H)
    x0, x1, y0, y1 = 2.0, 11.7, 4.7, 7.6
    a, b, y = 3.3, 10.4, 6.15
    resin(c, x0, y0, x1, y1)
    thread(c, a, y, b, y, wide=0.62, share=0.45)
    m = (a + b) / 2
    slip = 2.0
    for s in (-1, 1):
        for k in range(6):
            u = m + s * (3.4 - slip * k / 5)
            for t in (-1, 1):
                arrow(c, u - s * 0.17, y + 0.47 * t, u + s * 0.17, y + 0.47 * t, width=1.5)
        arrow(c, m + s * 4.85, y, m + s * 6.0, y, width=4.0)
    words(c, m, y1 - 0.35, "resin")
    words(c, m, y, "thread", colour="ink")
    words(c, m, y0 + 0.4, "the resin drags at the skin", colour=PULL)
    base, top = 1.45, 3.45
    c.path([(x0, base), (x1 + 0.5, base)], arrow="->", width=1.0)
    c.path([(x0, base), (x0, top + 0.6)], arrow="->", width=1.0)
    words(c, x0 - 0.15, (base + top) / 2 + 0.2, ["stress", "in the", "thread"], pos="left", colour="mutedtext")
    c.path([(a, base), (a + slip, top), (b - slip, top), (b, base)], closed=True, color=None, width=0, fill=tint(FIBRE, 0.8), layer=BACK)
    c.path([(a, base), (a + slip, top), (b - slip, top), (b, base)], color=FIBRE, width=2.2)
    for u in (a, b):
        c.segment((u, y - 0.31), (u, base), color="light", width=0.9, dash="dashed", layer=BACK)
    words(c, m, 2.55, "full load", colour=FIBRE)
    words(c, a, base - 0.35, "zero at the end", colour="mutedtext")
    words(c, b, base - 0.35, "zero at the end", colour="mutedtext")
    says(c, 13.35, 0.25, "model with a constant drag where the face slips")
