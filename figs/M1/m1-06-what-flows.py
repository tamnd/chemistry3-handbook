"""M1, Chapter 6, fig:gel-what-flows. Three glasses on their sides."""

from _m1_06 import FILL, GREY, TWO, lines, lattice, loose, mass_mean, net, page, tint, words

from chb.figlib import FULL, figure


@figure("m1-06-what-flows", size=(FULL, 2.35), kind="drawing",
        alt="Three glasses that lie on their sides on a table. At p = 0.45 the liquid has run out into a flat pool. At 0.50 a thick tongue hangs out of the glass. At 0.60 the block stays in the glass. The net has 0, 0 and 70 percent, and the loose molecules have 14.5 units, no limit, and 7.0 units.")
def what_flows(c):
    page(c, FULL, 2.35)
    for k, (p, a, b) in enumerate([("0.45", "0", "14.5"), ("0.50", "0", "no limit"), ("0.60", "70", "7.0")]):
        x, y = 0.45 + 4.4 * k, 3.5
        c.segment((x - 0.15, y - 0.04), (x + 4.0, y - 0.04), color=GREY, width=1.4)
        fill = tint(TWO, 0.72)
        if k == 0:
            c.polygon([(x + 0.05, y + 0.05), (x + 3.7, y + 0.05), (x + 3.3, y + 0.22), (x + 2.2, y + 0.3), (x + 0.05, y + 0.34)], fill=fill, color=None, layer=FILL)
        elif k == 1:
            c.polygon([(x + 0.05, y + 0.05), (x + 3.05, y + 0.02), (x + 3.15, y + 0.2), (x + 2.8, y + 0.6), (x + 2.2, y + 1.0), (x + 1.2, y + 1.35), (x + 0.05, y + 1.5)], fill=fill, color=None, layer=FILL)
        else:
            c.polygon([(x + 0.05, y + 0.05), (x + 1.75, y + 0.05), (x + 1.75, y + 1.75), (x + 0.05, y + 1.75)], fill=fill, color=None, layer=FILL)
            net(c, lattice((x + 0.15, y + 0.15, x + 1.65, y + 1.65), 4, 4, 0.06, 3), TWO, TWO, 0.05, 1.5, 0.7, 0.04)
        c.path([(x + 2.2, y + 1.8), (x, y + 1.8), (x, y), (x + 2.2, y)], color="ink", width=1.6)
        c.label((x + 1.9, 2.95), rf"p = {p}", pos="center")
        words(c, x + 1.9, 2.35, f"net: {a} percent")
        lines(c, x + 1.9, 1.45, ["mass average of the", "loose molecules:"], "mutedtext")
        words(c, x + 1.9, 0.65, b + (" units" if k != 1 else ""))
    assert round(mass_mean(0.45), 1) == 14.5 and round(100 * (1 - loose(0.6))) == 70
    # a loose unit has a link at an arm with the chance 1 - p, so the loose molecules at 0.60 are those of a mixture at 0.40
    assert round(mass_mean(1 - 0.6), 1) == 7.0
