"""F6, Chapter 9, fig:crd-chair. The long table with one empty chair and a card without a name."""

from _f6_09 import CREAM, GREY, WEIGHT, WOOD, box, chair, figure, page, say, tint

WIDTH = 0.7 * 5.3


@figure("f6-09-empty-chair", size=(WIDTH, 2.0), aspect="auto", kind="story",
        alt="A long wooden table with papers on it and an empty chair in front. A white card stands beside the chair: weight 197.4, weighed by, and then a line with nothing on it.")
def empty_chair(c):
    page(c, WIDTH, 2.0)
    c.polygon([(0.2, 3.35), (9.2, 3.35), (8.7, 4.25), (0.7, 4.25)], color=WOOD, fill=tint(WOOD, 0.75), width=1.4)
    c.polygon([(0.2, 3.35), (9.2, 3.35), (9.2, 3.12), (0.2, 3.12)], color=WOOD, fill=tint(WOOD, 0.55), width=1.2)
    for x in (0.5, 8.9):
        c.segment((x, 3.12), (x, 0.9), color=WOOD, width=3.0)
    for x in (1.3, 2.5, 5.6, 6.8):
        c.polygon([(x, 3.6), (x + 0.75, 3.6), (x + 0.68, 4.02), (x + 0.12, 4.02)], color=GREY, fill="white", width=0.8)
        for k in (0.14, 0.26):
            c.segment((x + 0.15, 3.6 + k), (x + 0.6, 3.6 + k), color=GREY, width=0.6)
    chair(c, 3.0, 0.3, s=1.75)
    box(c, 4.5, 0.75, 8.35, 2.6, "ink", CREAM, 1.2)
    say(c, 4.75, 2.2, "atomic weight", pos="right", color=GREY)
    say(c, 8.1, 2.2, WEIGHT["Pt"], pos="left", size="small")
    say(c, 4.75, 1.2, "weighed by", pos="right", color=GREY)
    c.segment((6.5, 1.05), (8.1, 1.05), color=GREY, width=1.0, dash="dashed")
