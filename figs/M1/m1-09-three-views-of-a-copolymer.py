"""M1, Chapter 9, fig:cop-three-views. A clear plastic of styrene and methyl methacrylate as a thing, as a chain and as a formula."""

from _m1_09 import (
    GREY,
    ONE,
    STYRENE,
    brackets,
    draw_chain,
    key,
    page,
    panel,
    string,
    tint,
    unit,
    words,
)
from chb.figlib import FULL, figure, molecules


@figure("m1-09-three-views-of-a-copolymer", size=(FULL, 2.35), aspect="auto", kind="three-views",
        alt="Three panels. Left: a clear box with a lid. Middle: a chain of full and open beads without an order. Right: the unit of styrene, the letters co and the unit of methyl methacrylate between two brackets.")
def three_views_of_a_copolymer(c):
    page(c, FULL, 2.35)
    for x0, x1, title in ((0.1, 3.3, "what you see"), (3.55, 8.0, "what is in it"), (8.25, 13.35, "what we write")):
        panel(c, x0, 0.1, x1, 5.25, k=0.97)
        words(c, x0 + 0.05, 5.6, title, pos="right")
    front, back = [(0.65, 1.3), (2.35, 1.3), (2.35, 3.0), (0.65, 3.0)], (0.45, 0.45)
    for p in front:
        c.segment(p, (p[0] + back[0], p[1] + back[1]), color=GREY, width=1.0)
    c.polygon([(x + back[0], y + back[1]) for x, y in front], fill=tint(ONE, 0.93), color=GREY, width=1.0)
    c.polygon(front, fill=tint(ONE, 0.88), color=GREY, width=1.3)
    c.polygon([(0.55, 3.05), (2.45, 3.05), (2.95, 3.55), (1.05, 3.55)], fill=tint(ONE, 0.8), color=GREY, width=1.3)
    words(c, 1.7, 0.65, "a clear box")
    text = draw_chain(34, 0.5, *STYRENE, 12)
    spots = [(4.0 + 0.36 * (k % 10 if (k // 10) % 2 == 0 else 9 - k % 10) + 0.0, 4.2 - 0.62 * (k // 10) - 0.09 * (k % 2)) for k in range(34)]
    string(c, spots, text, r=0.12, width=0.9)
    key(c, 4.0, 1.25, "styrene", "", 1.9)
    words(c, 6.12, 1.25, "the other", pos="right")
    words(c, 5.75, 0.6, "both kinds in each chain", colour=GREY)
    a = unit(c, molecules.structure("structures/styrene.yaml"), (9.3, 2.35), n="", bond=0.52)
    b = unit(c, molecules.structure("structures/methyl-methacrylate.yaml"), (11.35, 2.35), n="", bond=0.52)
    words(c, (a[1][0] + b[0][0]) / 2, 1.45, "co")
    brackets(c, 8.75, 1.7, 13.0, 4.75, n="")
    words(c, 10.8, 0.65, "“co”: both, no order said", colour=GREY)
