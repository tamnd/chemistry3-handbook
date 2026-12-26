"""O3, Chapter 4, fig:sup-problem-carbon. Six acids with a C-H bond, in water and in DMSO."""

from _o3_04 import DMSO, GREY, page, pka, words

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

H = 3.3
SIX = (("cyclopentadiene", 0, 0.42, "center"), ("acetone", -0.15, 0.1, "left"), ("phenylacetylene", -0.15, 0.1, "left"), ("acetonitrile", -0.15, 0.1, "left"),
       ("triphenylmethane", 0.17, -0.12, "right"), ("toluene", -0.17, 0.05, "left"))


@figure("o3-04-problem-carbon-acids", size=(FULL, H), kind="graph",
        alt="Six points, pKa in DMSO against pKa in water, with a line of equal numbers. Cyclopentadiene 15 and 18.0, acetone 19.3 and 26.5, phenylacetylene 23 and 28.8, "
            "acetonitrile 25 and 31.3, triphenylmethane 32 and 30.6, toluene 41 and 43.")
def six(c):
    page(c, FULL, H)
    f = pl.Frame(c, (10, 50), (10, 50), box=(1.4, 1.1, 12.4, 7.6))
    f.axes("", "", xticks=range(10, 51, 10), yticks=range(10, 51, 10), grid=True)
    words(c, 6.9, 0.3, r"$\mathrm{p}K_\mathrm{a}$ in water")
    words(c, 1.5, 8.0, r"$\mathrm{p}K_\mathrm{a}$(DMSO)", pos="right")
    f.curve(lambda x: x, 10, 50, color=GREY, width=0.8)
    words(c, *f.pts([47.2], [44.5])[0], "equal", GREY)
    for name, dx, dy, pos in SIX:
        x, y = f.pts([pka(name)], [pka(name, "dmso")])[0]
        c.circle((x, y), 0.09, fill=DMSO, color=DMSO, width=0.6)
        words(c, x + dx, y + dy, name, DMSO, pos)
