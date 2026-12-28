"""M3, Chapter 12, opening. A tile, a bone and a cube of jelly, each on a plate."""

# names
import math

from _m3 import CERAMIC, CRACK, GREY, LINE, POLYMER, page, rect, says, soft, words

from chb.figlib import BACK, FILL, FULL, figure, tint
# end

H = 2.6


@figure("m3-12-opening-bone-on-a-plate", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three plates in a row. On the left a square white tile with a crack, called stiff and brittle. On the right a green cube of jelly that sags, called soft. In the middle a long bone, called stiff and tough, with a bar below it: about 70 percent mineral and 30 percent collagen, water and other things.")
def three_plates(c):
    page(c, FULL, H)
    for x, w in ((2.2, 1.75), (6.75, 2.35), (11.3, 1.75)):
        c.polygon([(x + w * math.cos(math.pi * t / 40), 3.0 + 0.36 * math.sin(math.pi * t / 40)) for t in range(80)], fill="#ffffff", color=GREY, width=1.2, layer=BACK)
        c.polygon([(x + 0.7 * w * math.cos(math.pi * t / 40), 3.02 + 0.22 * math.sin(math.pi * t / 40)) for t in range(80)], fill=tint(GREY, 0.92), color="light", width=0.8, layer=BACK)
    # the tile
    c.path([(1.35, 3.05), (2.85, 3.05), (3.1, 3.3), (3.1, 4.75), (1.6, 4.75), (1.35, 4.5)], closed=True, color=CERAMIC, width=1.2, fill=tint(CERAMIC, 0.62), layer=FILL)
    rect(c, 1.35, 3.05, 2.85, 4.5, colour=CERAMIC, width=1.2, fill=tint(CERAMIC, 0.86), layer=FILL)
    c.segment((2.85, 4.5), (3.1, 4.75), color=CERAMIC, width=1.2)
    c.path([(1.75, 4.5), (1.95, 4.1), (1.88, 3.8), (2.2, 3.4), (2.15, 3.05)], color=CRACK, width=1.5)
    # the bone: a shaft with two knobs at each end
    y, a, b = 3.75, 5.0, 8.5
    side = [(a + 0.35, y + 0.27), (6.2, y + 0.2), (7.3, y + 0.2), (b - 0.35, y + 0.27), (b - 0.2, y + 0.56), (b + 0.2, y + 0.6), (b + 0.4, y + 0.25), (b + 0.22, y)]
    low = [(b + 0.4, y - 0.25), (b + 0.2, y - 0.6), (b - 0.2, y - 0.56), (b - 0.35, y - 0.27), (7.3, y - 0.2), (6.2, y - 0.2), (a + 0.35, y - 0.27), (a + 0.2, y - 0.56),
           (a - 0.2, y - 0.6), (a - 0.4, y - 0.25), (a - 0.22, y), (a - 0.4, y + 0.25), (a - 0.2, y + 0.6), (a + 0.2, y + 0.56)]
    c.path(soft(side + low, closed=True), closed=True, color=CERAMIC, width=1.4, fill=tint(CERAMIC, 0.8), layer=FILL)
    # the jelly
    c.path(soft([(10.5, 3.05), (10.62, 4.45), (11.98, 4.45), (12.1, 3.05)], times=5), closed=True, color=POLYMER, width=1.2, fill=tint(POLYMER, 0.7), layer=FILL)
    c.path([(10.95, 4.15), (11.6, 4.15)], color="#ffffff", width=2.0)
    for x, t, w, colour in ((2.2, "tile", "stiff, and brittle", CERAMIC), (6.75, "bone", "stiff, and tough", LINE), (11.3, "jelly", "soft", POLYMER)):
        words(c, x, 6.05, rf"\textbf{{{t}}}", colour=colour)
        words(c, x, 5.55, w, colour="mutedtext")
    x0, x1, ym = 3.5, 10.0, 1.55
    m = x0 + 0.7 * (x1 - x0)
    rect(c, x0, ym, m, ym + 0.6, colour=CERAMIC, width=1.0, fill=tint(CERAMIC, 0.72), layer=FILL)
    rect(c, m, ym, x1, ym + 0.6, colour=POLYMER, width=1.0, fill=tint(POLYMER, 0.76), layer=FILL)
    words(c, (x0 + m) / 2, ym + 0.3, r"70\% mineral")
    words(c, (m + x1) / 2, ym + 0.3, "the rest")
    words(c, m, ym - 0.4, "the mass of a dry bone, and most of the rest is collagen", colour="mutedtext")
    says(c, 13.35, 0.3, "drawn, with the shares of an encyclopedia")
