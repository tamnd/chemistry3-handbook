"""T6, Chapter 12, opening. A stone and a tube in two fish tanks."""

# names
from _t6 import GREY, LINE, TANK, page, rect, says, soft, tint, words
from _t6_12 import bubble, crowd, flat, liquid

from chb.figlib import FULL, figure
# end

H = 2.75


def fish(c, x, y):
    body = soft([(x - 0.75, y), (x - 0.2, y + 0.38), (x + 0.55, y + 0.12), (x + 1.0, y + 0.4), (x + 0.85, y), (x + 1.0, y - 0.4), (x + 0.55, y - 0.12), (x - 0.2, y - 0.38)], closed=True, times=2)
    c.path(body, closed=True, color="#C2570C", width=1.2, fill=tint("#C2570C", 0.6))
    c.circle((x - 0.42, y + 0.06), 0.045, fill=LINE, color=LINE, width=0.5)


@figure("t6-12-opening-fish-tank", size=(FULL, H), kind="drawing",
        alt="Two fish tanks with a fish and a water plant. In the left one a small porous stone at the bottom gives a cloud of fine round bubbles. In the right one the open end of a tube gives four large bubbles of uneven form.")
def way(c):
    page(c, FULL, H)
    for x0 in (0.25, 6.95):
        liquid(c, x0, 0.55, x0 + 6.3, 5.35)
        c.path([(x0, 6.0), (x0, 0.55), (x0 + 6.3, 0.55), (x0 + 6.3, 6.0)], color=LINE, width=2.0)
        c.segment((x0, 5.35), (x0 + 6.3, 5.35), color=TANK, width=0.9)
        # the tube comes over the rim
        c.path([(x0 + 5.35, 6.5), (x0 + 5.35, 0.95), (x0 + 4.4, 0.95)], color=GREY, width=4.0)
        c.path([(x0 + 5.35, 6.5), (x0 + 5.35, 0.95), (x0 + 4.4, 0.95)], color="#ffffff", width=2.0)
        c.path(soft([(x0 + 0.9, 0.6), (x0 + 0.6, 1.6), (x0 + 1.0, 2.6), (x0 + 0.7, 3.6)]), color="#2B7A3D", width=2.2)
        c.path(soft([(x0 + 1.2, 0.6), (x0 + 1.5, 1.5), (x0 + 1.2, 2.3), (x0 + 1.5, 2.9)]), color="#2B7A3D", width=2.2)
        fish(c, x0 + 2.35, 3.2)
    rect(c, 3.95, 0.75, 4.75, 1.15, colour=LINE, width=1.0, fill=tint("#8A5A2B", 0.5))
    for x, y, r in crowd([0.055] * 45 + [0.08] * 50 + [0.1] * 20, 3.8, 1.25, 5.2, 5.25, seed=9):
        bubble(c, x, y, r, width=0.7, shine=False)
    flat(c, 11.15, 1.45, 0.3, 0.22)
    flat(c, 11.35, 2.55, 0.42, 0.24)
    flat(c, 11.0, 3.6, 0.38, 0.26)
    flat(c, 11.3, 4.7, 0.46, 0.25)
    words(c, 3.4, 6.45, "a porous stone")
    words(c, 9.6, 6.45, "the open tube")
    says(c, 13.35, 0.2, "drawn, not to scale")
