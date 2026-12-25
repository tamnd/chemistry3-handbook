"""O3, Chapter 5, fig:hid-check-dead-end. Three maps with one hidden substance."""

from _o3 import GREY, STRUT
from _o3_05 import page
from _o3_ideas import box, link

from chb.figlib import FULL, figure


@figure("o3-05-check-dead-end", size=(FULL, 1.85), kind="map",
        alt="Three maps. Map 1: A plus B in balance with X, and X leads to P. Map 2: X in balance with A plus B, and A plus B leads to P. Map 3: A in balance with X, and X plus B leads to P.")
def views(c):
    page(c, FULL, 1.85)
    maps = (("A + B", "X", "P"), ("X", "A + B", "P"), ("A", "X", "P"))
    for k, words in enumerate(maps):
        x0 = 0.2 + 4.4 * k
        c.rounded_rect(x0, 0.35, x0 + 4.2, 3.9, 0.12, color=GREY, width=0.8)
        c.text((x0 + 2.1, 4.25), STRUT + f"map {k + 1}")
        b = [box(c, x0 + 1.05, 3.1, 1.3, 0.75, words[0]), box(c, x0 + 1.05, 1.25, 1.3, 0.75, words[1], strong=False), box(c, x0 + 3.35, 1.25, 1.1, 0.75, words[2])]
        link(c, b[0], b[1], shift=0.09)
        link(c, b[1], b[0], shift=0.09)
        link(c, b[1], b[2], "+ B" if k == 2 else "", side=1, width=1.4)
