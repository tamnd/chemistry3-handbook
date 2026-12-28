"""T6, Chapter 13, section 2. A pore that is buried."""

from _t6 import LINE, STEEL, mol, page, rect, says, soft, tint, words
from _t6_13 import COKE, LIVE

from chb.figlib import FULL, MAIN, MARK, figure

H = 3.0


@figure("t6-13-coke", size=(FULL, H), kind="drawing",
        alt="Three pictures of the same pore in a grain, open at the top, with twelve pieces of green metal on its walls. Fresh, all are free. After some time black coke covers four of them. Late, a black plug closes the mouth, and the free pieces below it are cut off from the violet molecules.")
def draw(c):
    page(c, FULL, H)
    spots = [(s, 1.15 + 0.72 * k) for s in (-1, 1) for k in range(6)]
    for x, title, covered, shut in ((2.25, "fresh", (), False), (6.72, "after some time", (3, 5, 7, 10), False), (11.2, "late", (3, 4, 5, 7, 9, 10, 11), True)):
        words(c, x, 7.15, title)
        for s in (-1, 1):
            rect(c, *sorted((x + 0.85 * s, x + 2.0 * s))[:1], 1.55, sorted((x + 0.85 * s, x + 2.0 * s))[1], 5.95, colour=None, width=0, fill=tint(STEEL, 0.55))
            c.segment((x + 0.85 * s, 1.55), (x + 0.85 * s, 5.95), color=LINE, width=1.4)
        rect(c, x - 2.0, 1.2, x + 2.0, 1.55, colour=None, width=0, fill=tint(STEEL, 0.55))
        c.segment((x - 0.85, 1.55), (x + 0.85, 1.55), color=LINE, width=1.4)
        for k, (s, y) in enumerate(spots):
            free = k not in covered
            c.circle((x + 0.72 * s, 0.85 + y), 0.19, fill=LIVE if free else tint(LIVE, 0.6), color=LINE, width=0.8, layer=MAIN)
            if not free:
                c.path(soft([(x + 0.86 * s, 0.5 + y), (x + 0.4 * s, 0.6 + y), (x + 0.32 * s, 0.95 + y), (x + 0.5 * s, 1.18 + y), (x + 0.86 * s, 1.22 + y)], closed=True), closed=True, color=COKE, width=0.6, fill=COKE, layer=MARK)
        if shut:
            c.path(soft([(x - 0.9, 4.9), (x - 0.3, 4.75), (x + 0.4, 4.9), (x + 0.9, 4.8), (x + 0.9, 5.85), (x + 0.3, 6.05), (x - 0.4, 5.95), (x - 0.9, 5.9)], closed=True), closed=True, color=COKE, width=0.6, fill=COKE, layer=MARK)
        inside = () if shut else ((-0.05, 2.3), (0.1, 3.3), (-0.1, 4.3), (0.05, 5.3))
        for p, q in (*inside, (-0.9, 6.45), (0.1, 6.55), (1.1, 6.4), *(((-0.3, 6.3), (0.6, 6.35)) if shut else ())):
            mol(c, x + p, q, "A", 0.12)
    for x, what in ((2.25, "all places are free"), (6.72, "four are covered"), (11.2, "the lower ones are cut off")):
        words(c, x, 0.75, what)
    says(c, 13.35, 0.2, "drawn, not to scale")
