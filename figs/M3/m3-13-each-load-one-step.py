"""M3, Chapter 13. One crack at four moments of its life, with a counter of loads."""

from _m3 import BACK, CRACK, FILL, GREY, LINE, MAIN, METAL, PULL, arrow, page, rect, says, tint, words
from _m3_13 import counter, loads_to

from chb.figlib import FULL, figure


@figure("m3-13-each-load-one-step", size=(FULL, 3.2), kind="drawing",
        alt="Four pictures of one wide sheet with a crack in the middle, pulled up and down. The half length of the crack is 2.5 "
            "millimetres at 0 loads, 5.1 at 154,000, 10.2 at 230,000 and 20.3 at 269,000 loads. A bar under each picture shows the "
            "share of the life that is used: 0, 53, 80 and 93 percent.")
def views(c):
    page(c, FULL, 3.2)
    end = loads_to(40.64)
    S = 0.066
    for k in range(4):
        a = 2.54 * 2**k
        n = loads_to(a)
        x = 1.75 + 3.33 * k
        rect(c, x - 1.45, 3.3, x + 1.45, 6.5, colour=METAL, width=1.0, fill=tint(METAL, 0.78), layer=BACK)
        for u in (-0.9, 0, 0.9):
            arrow(c, x + u, 6.6, x + u, 7.15, colour=PULL, width=1.6)
            arrow(c, x + u, 3.2, x + u, 2.65, colour=PULL, width=1.6)
        w = a * S
        c.polygon([(x - w, 4.9), (x, 4.9 + 0.09 + 0.05 * k), (x + w, 4.9), (x, 4.9 - 0.09 - 0.05 * k)], fill="#ffffff", color=CRACK, width=1.4, layer=MAIN)
        c.segment((x, 4.25), (x + w, 4.25), color=LINE, width=1.0)
        for u in (x, x + w):
            c.segment((u, 4.15), (u, 4.35), color=LINE, width=1.0)
        words(c, x, 3.72, f"{a:.1f} mm")
        counter(c, x, 2.15, f"{round(n, -3):,.0f}", w=2.0)
        rect(c, x - 1.45, 1.2, x + 1.45, 1.5, colour=GREY, width=0.8, fill="#ffffff", layer=BACK)
        if n:
            rect(c, x - 1.45, 1.2, x - 1.45 + 2.9 * n / end, 1.5, colour=CRACK, width=0.8, fill=tint(CRACK, 0.4), layer=FILL)
    words(c, 0.3, 0.72, "above: number of loads; below: how much of the life is used", pos="right", gap=0, colour="mutedtext")
    says(c, 13.2, 0.25, "computed, with one number fitted to a measured crack")
