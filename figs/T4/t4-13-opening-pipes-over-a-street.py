"""T4, Chapter 13: the opening figure"""

from _t4_13 import BACK, ENERGY, figure, FULL, GONE, GREY, MASS, page, pipe, says, tint, WATER, words, works

H = 2.5


@figure("t4-13-opening-pipes-over-a-street", size=(FULL, H), kind="drawing",
        alt="A street between two works. High above it a bridge of steel carries three pipes from the hall on the left to the building on the right. Below stand an adult and a child, and the adult points up.")
def f(c):
    page(c, FULL, H)
    c.segment((0.1, 1.0), (13.35, 1.0), width=1.2)
    c.polygon([(4.3, 0.55), (9.1, 0.55), (8.6, 1.0), (4.8, 1.0)], fill=tint(GREY, 0.75), color=None, layer=BACK)
    for k in range(5):
        c.segment((5.0 + 0.8 * k, 0.76), (5.4 + 0.8 * k, 0.76), color="#ffffff", width=2.0)
    works(c, 0.25, 1.0, 1.75, GREY)
    c.polygon([(9.75, 1.0), (13.2, 1.0), (13.2, 3.1), (9.75, 3.1)], fill=tint(MASS, 0.8), color=MASS, width=1.2)
    c.rounded_rect(10.2, 3.1, 11.1, 5.6, 0.3, color=MASS, width=1.2, fill=tint(MASS, 0.7))
    c.rounded_rect(11.7, 3.1, 12.6, 4.7, 0.3, color=MASS, width=1.2, fill=tint(MASS, 0.7))
    for x in (4.45, 8.95):
        for d in (-0.22, 0.22):
            c.segment((x + d, 1.0), (x + d, 4.75), color="ink", width=1.6)
        for y in (1.6, 2.5, 3.4):
            c.segment((x - 0.22, y), (x + 0.22, y + 0.6), color="ink", width=0.8)
    for y in (3.55, 4.65):
        c.segment((4.2, y), (9.2, y), color="ink", width=1.4)
    pipe(c, [(3.45, 3.85), (10.2, 3.85)], WATER, 0.14)
    pipe(c, [(3.45, 4.3), (10.2, 4.3)], ENERGY, 0.17)
    pipe(c, [(2.2, 2.75), (2.2, 4.95), (10.2, 4.95)], GONE, 0.12)
    for x in (5.7, 6.7, 7.7):
        c.segment((x, 3.55), (x, 3.7), width=1.0)
    c.circle((6.2, 2.05), 0.14, color="ink", width=1.0, fill="#ffffff")
    for a, b in (((6.2, 1.91), (6.2, 1.45)), ((6.2, 1.45), (6.05, 1.0)), ((6.2, 1.45), (6.35, 1.0)), ((6.2, 1.75), (6.45, 1.95))):
        c.segment(a, b, width=1.3)
    c.circle((7.15, 1.74), 0.11, color="ink", width=1.0, fill="#ffffff")
    for a, b in (((7.15, 1.63), (7.15, 1.3)), ((7.15, 1.3), (7.04, 1.0)), ((7.15, 1.3), (7.27, 1.0)), ((7.15, 1.52), (6.98, 1.36))):
        c.segment(a, b, width=1.2)
    words(c, 6.7, 2.9, "?")
    says(c, 13.3, 0.25, "drawn as an idea, not after a real place")
