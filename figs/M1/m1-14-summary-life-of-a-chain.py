"""M1, Chapter 14: the life of a chain with the chapters that tell about it."""

from _m1_14 import GREY, ONE, RIGHT, THREE, TWO, WRONG, arrow, box, link, page, words

from chb.figlib import FULL, figure

H = 2.75


@figure("m1-14-summary-life-of-a-chain", size=(FULL, H), aspect="auto", kind="story",
        alt="Boxes with arrows. Born by steps, Chapter 4, by chains, Chapter 7, or from rings, Chapter 12. Then a crowd with a mean and a "
             "spread, Chapters 3 and 5. In use: hard, soft or stretchy, Chapter 13, or a net, Chapter 6. Then cut by light, water and the "
             "screw, this chapter. From there three ways: the chain stays, the chain is opened, the carbon is burnt. From the opened chain "
             "an arrow leads back to the birth, Chapter 8.")
def life(c):
    page(c, FULL, H)
    born = box(c, 1.75, 5.6, 3.1, 2.0, ("born", "by steps (4), by", "chains (7), from", "rings (12)"), ONE)
    crowd = box(c, 5.35, 5.6, 2.7, 2.0, ("a crowd", "with a mean", "and a spread", "(3, 5)"), ONE)
    use = box(c, 8.65, 5.6, 2.7, 2.0, ("in use", "hard, soft (13),", "a net (6)"), THREE)
    cut = box(c, 11.85, 5.6, 2.5, 2.0, ("cut", "by light, water", "and the screw"), WRONG, True)
    stays = box(c, 8.65, 2.9, 2.7, 1.0, ("the chain stays",), RIGHT)
    box(c, 4.4, 2.9, 3.5, 1.0, ("the chain is opened", "(8, 12)"), TWO)
    box(c, 12.1, 2.9, 1.9, 1.0, ("the carbon", "is burnt"), GREY)
    link(c, born, crowd)
    link(c, crowd, use)
    link(c, use, cut)
    link(c, stays, use, colour=RIGHT)
    arrow(c, (12.1, 4.55), (12.1, 3.45))
    c.segment((10.85, 4.6), (10.85, 1.6), color="ink", width=1.0)
    arrow(c, (10.85, 2.9), (10.05, 2.9))
    c.path([(10.85, 1.6), (4.4, 1.6), (4.4, 2.35)], color="ink", width=1.0, arrow="->")
    c.path([(2.65, 2.9), (1.2, 2.9), (1.2, 4.55)], color=TWO, width=1.0, arrow="->")
    words(c, 1.35, 3.9, "monomer again", TWO, "right")
    words(c, 0.2, 0.4, "(4): the chapter of this volume", "mutedtext", "right")
