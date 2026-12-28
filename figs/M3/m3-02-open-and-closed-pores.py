"""M3, Chapter 2, Section 2.4. A piece with pores, dry and after a bath."""

# names
from _m3 import CERAMIC, LINE, page, says, soft, words

from chb.figlib import FILL, FULL, MAIN, figure, tint
# end

H = 2.15


@figure("m3-02-open-and-closed-pores", size=(FULL, H), kind="drawing",
        alt="The same warm coloured piece twice. It has three white channels that reach the outside and five white holes that do not. On the right, after the bath, the channels are blue with water and the five holes are still white.")
def draw(c):
    page(c, FULL, H)
    WATER = "#7DB7F0"
    OPEN = ([(1.0, 4.1), (1.35, 4.1), (1.3, 3.3), (1.9, 2.8), (1.75, 2.4), (1.2, 2.75), (0.95, 3.2)],
            [(5.7, 1.5), (5.7, 1.85), (4.9, 1.9), (4.35, 2.5), (3.95, 2.35), (4.5, 1.6)],
            [(2.5, 0.3), (2.9, 0.3), (2.95, 0.9), (3.4, 1.2), (3.2, 1.5), (2.6, 1.1)])
    CLOSED = ((0.8, 1.2, 0.3), (2.7, 2.2, 0.24), (3.3, 3.3, 0.34), (4.9, 3.3, 0.26), (1.75, 0.95, 0.2))
    for x0, wet, name in ((0.35, False, "dry"), (7.35, True, "after a bath")):
        c.path([(x0, 0.95), (x0 + 5.7, 0.95), (x0 + 5.7, 4.75), (x0, 4.75)], closed=True, fill=tint(CERAMIC, 0.72), color=None, width=0, layer=FILL)
        for pts in OPEN:
            q = soft(pts, closed=True)
            q = [(min(max(x, 0), 5.7), min(max(y, 0.3), 4.1)) for x, y in q]
            c.path([(x0 + x, y + 0.65) for x, y in q], closed=True, fill=WATER if wet else "#FFFFFF", color=LINE, width=0.9)
        for x, y, r in CLOSED:
            c.path([(x0 + x + u * r, 0.65 + y + v * r) for u, v in soft([(-1, -0.3), (-0.2, -1), (0.9, -0.7), (1, 0.4), (0.1, 1), (-0.8, 0.8)], closed=True)],
                   closed=True, fill="#FFFFFF", color=LINE, width=0.9)
        c.path([(x0, 0.95), (x0 + 5.7, 0.95), (x0 + 5.7, 4.75), (x0, 4.75)], closed=True, color="ink", width=1.4, layer=MAIN)
        for a, b in (((1.0, 4.75), (1.35, 4.75)), ((2.5, 0.95), (2.9, 0.95))):
            c.segment((x0 + a[0] - 0.03, a[1]), (x0 + b[0] + 0.03, b[1]), color=WATER if wet else "#FFFFFF", width=2.4, layer=MAIN)
        c.segment((x0 + 5.7, 2.12), (x0 + 5.7, 2.53), color=WATER if wet else "#FFFFFF", width=2.4, layer=MAIN)
        words(c, x0 + 2.85, 5.1, name)
    words(c, 2.45, 4.35, "open")
    words(c, 3.75, 3.35, "closed")
    says(c, 13.35, 0.35, "drawn, white is empty and blue is water")
