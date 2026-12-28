"""T4, Chapter 11, fig:btx-error-built-in-steps. The wrong idea: built group by group. The plant: sort and send back."""

from _t4_11 import FULL, META, ORTHO, PARA, RIGHT, ROUND, WRONG, arrow, figure, hexa, page, rod, tint, unit, words

H = 2.9


@figure("t4-11-error-built-in-steps", size=(FULL, H), kind="drawing",
        alt="Left, on a red card: benzene, then a ring with one group, then para-xylene, with waste falling from both arrows. Right, on a green card: a stream with three kinds of xylene goes to a sorter, para-xylene leaves to the right, the others go down to a box named turn and back to the sorter.")
def draw(c):
    page(c, FULL, H)
    for x0, x1, t, ink in ((0.15, 6.55, "the wrong idea", WRONG), (6.95, 13.4, "what a plant does", RIGHT)):
        c.rounded_rect(x0, 0.15, x1, 7.2, 0.14, color=ink, width=1.1, fill=tint(ink, 0.93))
        words(c, (x0 + x1) / 2, 6.75, t, colour=ink)
    y = 4.2
    for k, x in enumerate((1.15, 3.35, 5.55)):
        at = hexa(c, x, y, 0.42, turn=30, colour="ink", width=1.4)
        for a in (90, 270)[:k]:
            c.segment(at(a), at(a, 0.35), color=PARA, width=1.8)
        if k < 2:
            arrow(c, [(x + 0.65, y), (x + 1.55, y)], colour="ink")
            arrow(c, [(x + 1.1, y - 0.25), (x + 1.1, 2.0)], colour=WRONG)
            words(c, x + 1.1, 1.5, "waste", colour=WRONG)
    y = 4.9
    for i, (dx, dy, ink, kind) in enumerate(((7.5, 5.3, PARA, "para"), (8.25, 5.3, META, "meta"), (7.5, 4.5, META, "meta"), (8.25, 4.5, ORTHO, "ortho"))):
        rod(c, dx, dy, 1.0, 90 if i % 2 else 60, ink, kind, 0.8)
    arrow(c, [(8.65, y), (9.35, y)], colour="ink")
    unit(c, 10.15, y, "sort", 1.5, 1.0)
    arrow(c, [(10.95, y), (12.0, y)], colour=PARA)
    rod(c, 12.5, y, 1.0, 90, PARA, "para", 0.9)
    words(c, 12.4, 5.85, "para", colour=PARA)
    unit(c, 10.15, 2.0, "turn", 1.5, 1.0)
    arrow(c, [(10.45, y - 0.55), (10.45, 2.55)], "round")
    arrow(c, [(9.85, 2.55), (9.85, y - 0.55)], "round")
    words(c, 10.7, 3.45, ["ortho, meta"], pos="right", colour=ROUND, gap=0)
