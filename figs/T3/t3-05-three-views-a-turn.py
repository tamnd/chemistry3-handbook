"""T3, Chapter 5, fig:cbr-three-views. A tube with grains, a molecule on a crumb of metal, and a counter."""

from _t3 import GREY, ROUND, arrow, page, tint, words
from _t3_05 import hydrogen, metal, molecule

from chb.figlib import figure


@figure("t3-05-three-views-a-turn", size=(5.3, 2.7), kind="three-views",
     alt="Three panels. First a tube filled with grey grains, with an arrow in and an arrow out. Second a row of grey balls of metal with a molecule on it that leaves two white atoms of hydrogen behind. Third a counter that goes from 0999 to 1000, and the line: metal 1, product 1000.")
def views(c):
    page(c, 5.3, 2.7)
    for x, t in ((2.2, "what you see"), (6.75, "what the molecules do"), (11.25, "what one counts")):
        words(c, x, 6.5, t)
    for x in (4.35, 9.1):
        c.segment((x, 0.4), (x, 6.6), color="light", width=0.8)
    x, w = 2.2, 0.75
    c.path([(x - w, 5.2), (x - w, 1.5)], color="ink", width=1.4)
    c.path([(x + w, 5.2), (x + w, 1.5)], color="ink", width=1.4)
    for j in range(11):
        n = 5 - j % 2
        for i in range(n):
            c.circle((x - (n - 1) * 0.145 + 0.29 * i, 2.0 + 0.25 * j), 0.13, fill=tint(GREY, 0.4 if (i * 7 + j * 3) % 5 else 0.15), color=GREY, width=0.5)
    c.segment((x - w, 1.82), (x + w, 1.82), color="ink", width=1.0, dash="dotted")
    arrow(c, [(x, 5.9), (x, 5.0)])
    arrow(c, [(x, 1.6), (x, 0.7)])
    metal(c, 6.75, 2.0, 7, 0.27, 2)
    molecule(c, 5.7, 2.98, True, w=1.1, h=0.55)
    hydrogen(c, 7.02, 2.38)
    hydrogen(c, 7.56, 2.38)
    molecule(c, 7.7, 4.5, False, w=1.1, h=0.55)
    arrow(c, [(7.3, 3.0), (7.55, 4.0)])
    arrow(c, [(5.5, 4.7), (5.62, 3.5)])
    words(c, 5.5, 5.0, "comes")
    words(c, 7.7, 5.2, "goes")
    for i, d in enumerate("1000"):
        c.rounded_rect(9.85 + 0.72 * i, 3.9, 10.45 + 0.72 * i, 4.85, 0.08, color="ink", width=1.0, fill=tint(GREY, 0.9))
        words(c, 10.15 + 0.72 * i, 4.38, d)
    words(c, 11.25, 5.35, "turns", colour=ROUND)
    words(c, 11.25, 2.5, ["product 1000", "metal 1"], line=0.6)
