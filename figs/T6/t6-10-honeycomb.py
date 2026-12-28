"""T6, Chapter 10, section 6. A block with straight channels, and one channel cut open."""

# names
from _t6 import A, B, GREY, LINE, TANK, block, mol, page, rect, says, tint, words
from _t6_10 import solid

from chb.figlib import BACK, FULL, figure
# end

H = 3.1


@figure("t6-10-honeycomb", size=(FULL, H), kind="drawing",
        alt="On the left a block with many small square channels from front to back. On the right one channel cut open along its length: arrows of gas run through it, a grey film lies at both walls, and violet molecules reach the walls and turn into ringed B. The channel holds many violet molecules at its entrance and few at its end.")
def way(c):
    page(c, FULL, H)
    x, y, s, n = 0.7, 1.7, 0.4, 9
    q = (1.15, 0.75)
    c.polygon([(x, y + n * s), (x + q[0], y + n * s + q[1]), (x + n * s + q[0], y + n * s + q[1]), (x + n * s, y + n * s)], fill=tint(LINE, 0.8), color=LINE, width=1.2)
    c.polygon([(x + n * s, y), (x + n * s + q[0], y + q[1]), (x + n * s + q[0], y + n * s + q[1]), (x + n * s, y + n * s)], fill=tint(LINE, 0.65), color=LINE, width=1.2)
    rect(c, x, y, x + n * s, y + n * s, colour=LINE, width=1.4, fill=tint(LINE, 0.88))
    for i in range(n):
        for j in range(n):
            rect(c, x + s * i + 0.05, y + s * j + 0.05, x + s * (i + 1) - 0.05, y + s * (j + 1) - 0.05, colour=LINE, width=0.5, fill=tint(LINE, 0.25))
    words(c, 2.9, 0.95, "a block with channels")
    a, b, lo, hi = 6.9, 12.6, 2.6, 5.4
    for u, v in ((lo - 0.35, lo), (hi, hi + 0.35)):
        solid(c, a, u, b, v)
    for u, v in ((lo, lo + 0.42), (hi - 0.42, hi)):
        rect(c, a, u, b, v, colour=None, width=0, fill=tint(GREY, 0.78), layer=BACK)
    c.path([(x + n * s + q[0] + 0.1, y + n * s * 0.6), (a - 0.5, 4.0)], color=GREY, width=1.0, dash="dashed")
    c.arrow((a - 0.75, 4.0), (a + 0.3, 4.0), color=TANK, width=1.6)
    c.arrow((b - 0.3, 4.0), (b + 0.7, 4.0), color=TANK, width=1.6)
    for u, v in ((7.5, 3.4), (7.6, 4.7), (8.0, 4.1), (8.3, 3.5), (8.5, 4.6), (9.0, 4.0), (9.5, 4.6), (9.7, 3.5), (10.6, 4.2), (11.5, 3.7)):
        mol(c, u, v, "A", 0.12)
    for u, v in ((7.9, 2.76), (8.8, 5.24), (9.6, 2.76), (10.2, 5.24), (11.2, 2.76), (10.3, 3.5), (11.0, 4.6), (12.0, 4.4), (11.9, 3.3)):
        mol(c, u, v, "B", 0.12)
    words(c, 9.75, 6.15, "the wall turns A into B")
    words(c, 9.75, 0.95, "one channel, cut open")
    words(c, 9.75, 1.75, "a still film at each wall", colour="mutedtext")
    says(c, 13.35, 0.35, "drawn, not to scale")
