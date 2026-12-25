"""M1, Chapter 13, fig:hrd-problem-three-drawings. Three drawings of a piece of polyethylene."""

from _m1_13 import CRYSTAL, FILL, lines, page, panel, plate, strand, tangle, tint, words

from chb.figlib import FULL, figure


@figure("m1-13-problem-three-drawings", size=(FULL, 2.6), kind="particles",
        alt="1: many straight lines side by side that run from one edge to the other. 2: folded plates, a tangle between them, and lines that go from one plate through the tangle to the next. 3: plates of short lines, a "
            "tangle of short lines between them, and no line that joins two plates.")
def three(c):
    page(c, FULL, 2.6)
    for k in range(3):
        x = 0.15 + 4.5 * k
        panel(c, x, 1.0, x + 4.25, 6.2, k=0.97)
        words(c, x + 2.12, 0.5, str(k + 1))
    for k in range(19):
        c.segment((0.45, 1.35 + 0.25 * k), (4.1, 1.35 + 0.25 * k), color=CRYSTAL, width=1.3)
    o = 4.65
    ends = [plate(c, o + x, y, 1.15, 0.21, 7, up=up) for x, y, up in ((0.45, 1.3, True), (2.45, 1.3, False), (0.45, 4.7, False), (2.45, 4.7, True))]
    for n, (a, b) in enumerate(((ends[0][-1], ends[3][0]), (ends[1][0], ends[2][-1]))):
        assert a[1] < 2.5 < 4.6 < b[1]
        c.path(strand(a, b, 3.0, seed=3 + n), color=CRYSTAL, width=1.3)
    tangle(c, (o + 0.2, 2.65, o + 4.05, 4.5), 5, 34, seed=23)
    o = 9.15
    for y in (1.3, 4.7):
        for x in (o + 0.4, o + 2.45):
            c.polygon([(x - 0.1, y), (x + 1.4, y), (x + 1.4, y + 1.15), (x - 0.1, y + 1.15)], fill=tint(CRYSTAL, 0.86), color=None, layer=FILL)
            for j in range(7):
                c.segment((x + 0.21 * j, y), (x + 0.21 * j, y + 1.15), color=CRYSTAL, width=1.3)
    tangle(c, (o + 0.2, 2.75, o + 4.05, 4.4), 17, 11, seed=25)
