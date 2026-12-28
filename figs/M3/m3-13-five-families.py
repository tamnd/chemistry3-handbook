"""M3, Chapter 13. Five ways to fail with one question each."""

from _m3 import BACK, CERAMIC, COMPOSITE, CRACK, LINE, METAL, PULL, RIGHT, arrow, page, says, soft, tint, words
from _m3_13 import chain, clock, counter

from chb.figlib import FULL, figure


@figure("m3-13-five-families", size=(FULL, 3.0), kind="drawing",
        alt="Five cards. Too much at once, with a thick arrow that pulls a hook open: how high? Too often, with a counter: how "
            "often? Too long and too hot, with a sagging sheet and a clock: how long, how hot? Eaten away, with a wall full of "
            "pits: in what company? Changed inside, with a chain that is cut: how old?")
def views(c):
    page(c, FULL, 3.0)
    W = 2.5
    for k, (t, q, col) in enumerate(((["too much", "at once"], ["How high?"], CRACK), (["too often"], ["How often?"], PULL), (["too long,", "too hot"], ["How long,", "how hot?"], CERAMIC), (["eaten", "away"], ["In what", "company?"], RIGHT), (["changed", "inside"], ["How old?"], COMPOSITE))):
        x0 = 0.2 + 2.64 * k
        x = x0 + W / 2
        c.rounded_rect(x0, 0.75, x0 + W, 7.4, 0.15, color=col, width=1.2, fill=tint(col, 0.93), layer=BACK)
        words(c, x, 6.75, t, colour=col)
        words(c, x, 1.4, q)
        if k == 0:
            c.path(soft([(x - 0.25, 5.6), (x - 0.25, 4.6), (x - 0.85, 4.1), (x - 0.5, 3.4), (x + 0.45, 3.35), (x + 0.95, 3.75)]), color=METAL, width=5)
            arrow(c, x + 0.1, 3.25, x + 0.1, 2.15, colour=CRACK, width=5)
        if k == 1:
            for j in range(4):
                c.arc((x, 4.45), 0.35 + 0.2 * j, 200, 500, arrow="->" if j == 3 else None, color=PULL, width=1.4)
            counter(c, x, 2.75, "1,200,000", w=2.1)
        if k == 2:
            clock(c, x, 5.15, 0.55, 4, 40, colour=CERAMIC)
            for s in (-1, 1):
                c.segment((x + s * 0.95, 2.4), (x + s * 0.95, 3.9), color=LINE, width=2.4)
            c.path(soft([(x - 1.05, 3.95), (x - 0.6, 3.75), (x, 2.95), (x + 0.6, 3.75), (x + 1.05, 3.95)]), color=METAL, width=4)
        if k == 3:
            c.polygon([(x - 0.5, 2.4), (x + 0.55, 2.4), (x + 0.4, 2.85), (x + 0.1, 3.05), (x + 0.35, 3.35), (x + 0.5, 3.8), (x + 0.25, 4.1), (x - 0.1, 4.35), (x + 0.3, 4.7), (x + 0.5, 5.1), (x + 0.5, 5.6), (x - 0.5, 5.6)], fill=tint(METAL, 0.6), color=LINE, width=1.3)
            for u, v in ((0.75, 3.1), (0.85, 4.45), (0.65, 4.2), (0.95, 3.4)):
                c.circle((x + u, v), 0.07, fill=CERAMIC, color=CERAMIC, width=0.5)
        if k == 4:
            for j, cut in enumerate(((0.3, 0.75), (0.5,), (0.2, 0.6), (0.4, 0.85), (0.55,))):
                chain(c, x - 1.0, 2.7 + 0.65 * j, 2.0, amp=0.15, waves=3, phase=j, cut=cut)
    says(c, 13.2, 0.35, "drawn")
