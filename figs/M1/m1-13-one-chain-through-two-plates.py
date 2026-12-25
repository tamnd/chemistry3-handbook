"""M1, Chapter 13, fig:hrd-one-chain-through-two-plates. One chain that passes a plate three times and the next one twice."""

from _m1_13 import BACK, CRYSTAL, LOOSE, ONE, chain, fold, page, plate, strand, tangle, tint, words

from chb.figlib import FULL, figure


@figure("m1-13-one-chain-through-two-plates", size=(FULL, 2.3), kind="particles",
        alt="Two upright plates with pale stripes. One thick chain comes from the left, goes through the first plate three times with two folds, runs through the tangle, goes through the second plate "
            "twice with one fold, and ends between the plates.")
def one(c):
    page(c, FULL, 2.3)
    a, b, t, y0, y1 = 3.0, 8.6, 1.9, 0.5, 5.2
    for x in (a, b):
        c.polygon([(x, y0), (x + t, y0), (x + t, y1), (x, y1)], fill=tint(CRYSTAL, 0.86), color=None, layer=BACK)
        for k in range(16):
            c.segment((x, y0 + 0.15 + 0.29 * k), (x + t, y0 + 0.15 + 0.29 * k), color=tint(CRYSTAL, 0.6), width=0.9, layer=BACK)
    for box, s in (((0.3, 0.6, 2.8, 5.1), 3), ((5.1, 0.6, 8.4, 5.1), 4), ((10.7, 0.6, 13.3, 5.1), 5)):
        tangle(c, box, 6, 50, seed=s, colour=tint(LOOSE, 0.55))
    y, g = 2.18, 0.29
    first = strand((0.7, 3.9), (a, y), 4.6, seed=12, waves=4)
    inside = fold(y, a, t, g, 3, sideways=True)
    way = strand((a + t, y + 2 * g), (b, y + 4 * g), 5.6, seed=15, waves=4)
    second = fold(y + 4 * g, b, t, g, 2, sideways=True)
    last = strand((b, y + 5 * g), (b - 1.6, y + 7.5 * g), 2.6, seed=17, waves=2)
    c.path(first + inside + way + second + last, color=ONE, width=2.4)
    words(c, a + t / 2, 5.55, "first plate", CRYSTAL)
    words(c, b + t / 2, 5.55, "second plate", CRYSTAL)
    words(c, 6.75, 5.55, "tangle", LOOSE)
