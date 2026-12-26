"""M1, Chapter 6, fig:gel-opening-bubble-stands-still. A bubble that stops."""

from _m1_06 import GREY, MARK, TWO, glass, lattice, net, page, tint, words

from chb.figlib import FULL, figure


@figure("m1-06-opening-bubble-stands-still", size=(FULL, 2.3), kind="story",
        alt="Four glasses with a clear mixture, side by side. In the first one a bubble is near the bottom with a long arrow up. In the second and the third one it is higher, with shorter arrows. In the last one it hangs a little above the middle without an arrow, and thin lines through the whole mixture show a net.")
def opening_bubble_stands_still(c):
    page(c, FULL, 2.3)
    for k, (y, long, says) in enumerate([(1.65, 1.2, "at the start"), (2.55, 0.75, "thicker"), (3.05, 0.4, "still thicker"), (3.15, 0, "the bubble stops")]):
        x = 0.55 + 3.2 * k
        glass(c, x, 1.0, 2.5, 4.4, 3.95, tint(TWO, 0.86 - 0.05 * k))
        if k == 3:
            at = lattice((x + 0.12, 1.15, x + 2.38, 4.85), 5, 7, 0.12, 4)
            net(c, at, tint(TWO, 0.45), tint(TWO, 0.3), 0.06, 1.5, 0.7, 0.035)
        c.circle((x + 1.25, y), 0.27, fill="white", color=GREY, width=1.2, layer=MARK)
        if long:
            c.arrow((x + 1.95, y - 0.3), (x + 1.95, y - 0.3 + long), color="ink", width=1.4)
        words(c, x + 1.25, 0.5, says)
