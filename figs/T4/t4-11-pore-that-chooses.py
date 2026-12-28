"""T4, Chapter 11, fig:btx-pore-that-chooses. A narrow pore that lets one in, and a wide pore that holds one longer."""

from _t4_11 import FULL, META, ORTHO, PARA, arrow, cross, figure, page, rod, tint, words

H = 2.95
SOLID = "#B8A98C"


@figure("t4-11-pore-that-chooses", size=(FULL, H), kind="drawing",
        alt="Two solids with pores. On the left the pore is narrow: slim molecules lie in it, broad ones stay outside. On the right the pore is wide: all kinds are in it, and slim ones sit close at the wall "
            "while broad ones move on and leave at the right end.")
def draw(c):
    page(c, FULL, H)
    for x0, title in ((0.2, "a narrow pore: who gets in?"), (6.95, "a wide pore: who stays?")):
        words(c, x0 + 3.2, 7.1, title)
    # narrow
    c.polygon([(2.3, 1.2), (6.4, 1.2), (6.4, 6.4), (2.3, 6.4)], fill=tint(SOLID, 0.45), color=None, width=0)
    for y in (2.3, 3.8, 5.3):
        c.polygon([(2.28, y - 0.33), (6.42, y - 0.33), (6.42, y + 0.33), (2.28, y + 0.33)], fill="#ffffff", color=None, width=0)
        for s in (-1, 1):
            c.segment((2.3, y + 0.33 * s), (6.4, y + 0.33 * s), color=SOLID, width=1.6)
    for y, xs in ((2.3, (3.1, 5.0)), (3.8, (4.1, 5.7)), (5.3, (3.3,))):
        for x in xs:
            rod(c, x, y, turn=0, colour=PARA, s=1.1)
    arrow(c, [(1.0, 5.3), (2.1, 5.3)], colour=PARA)
    rod(c, 0.75, 3.95, turn=100, colour=META, kind="meta", s=1.1)
    rod(c, 1.3, 2.35, turn=20, colour=ORTHO, kind="ortho", s=1.1)
    cross(c, 1.75, 3.65, 0.14)
    words(c, 3.4, 0.6, "the slim one", colour=PARA)
    # wide
    c.polygon([(6.95, 1.2), (13.35, 1.2), (13.35, 2.0), (6.95, 2.0)], fill=tint(SOLID, 0.45), color=None, width=0)
    c.polygon([(6.95, 5.6), (13.35, 5.6), (13.35, 6.4), (6.95, 6.4)], fill=tint(SOLID, 0.45), color=None, width=0)
    for y in (2.0, 5.6):
        c.segment((6.95, y), (13.35, y), color=SOLID, width=1.6)
    for x in (7.8, 9.2, 10.6):
        rod(c, x, 2.42, turn=0, colour=PARA, s=1.1)
        rod(c, x + 0.35, 5.18, turn=0, colour=PARA, s=1.1)
    for x, k, a, ink in ((8.5, "meta", 70, META), (10.3, "ortho", 10, ORTHO), (12.0, "meta", 200, META)):
        rod(c, x, 3.8, turn=a, colour=ink, kind=k, s=1.1)
    arrow(c, [(12.55, 3.8), (13.4, 3.8)], colour=META)
    words(c, 9.2, 0.6, "held at the wall", colour=PARA)
    words(c, 12.35, 0.6, "goes on", colour=META)
