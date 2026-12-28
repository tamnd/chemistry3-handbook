"""T2, Chapter 10, fig:abx-solvent-card. Four questions to a solvent."""

from _t2 import BACK, FILL, GREY, MAIN, MOLECULES, MOMENTUM, WRONG, page, tint, words
from _t2_10 import K, rect

from chb.figlib import FULL, figure

rows = (("Does it take much?", "$K$ small, $\\kappa$ large", "a large flow"), ("Does it take only this?", "what else is in it", "lost product"),
        ("Does it give back?", "heat for one round", "a dear loop"), ("Does it harm nobody?", "fire, poison, river", "harm at each leak"))


@figure("t2-10-solvent-card", size=(FULL, 3.2), kind="drawing",
        alt="A table with four rows. Does it take much, answered by K or kappa, else a large flow. Does it take only this, answered "
            "by the other shares, else a lost product. Does it give back, answered by the heat for one round, else a dear loop. "
            "Does it harm nobody, answered by fire, poison and river, else harm at each leak.")
def views(c):
    page(c, FULL, 3.2)
    c.rounded_rect(0.3, 0.6, 13.15, 7.5, 0.15, color=GREY, width=1.0, fill=None, layer=MAIN)
    rect(c, 0.32, 6.4, 13.13, 7.35, colour=None, fill=GREY, k=0.86, width=0, layer=BACK)
    for x, t in ((1.3, "the question"), (5.9, "what answers it"), (9.8, "if the answer is no")):
        words(c, x, 6.9, t, pos="right")
    for i, (a, b, d) in enumerate(rows):
        y = 5.65 - 1.42 * i
        if i:
            c.segment((0.3, y + 0.71), (13.15, y + 0.71), color=tint(GREY, 0.5), width=0.6)
        c.circle((0.8, y), 0.27, color=MOLECULES, width=1.0, fill=tint(MOLECULES, 0.85), layer=FILL)
        words(c, 0.8, y, str(i + 1), colour=MOLECULES)
        words(c, 1.3, y, a, pos="right")
        if b.startswith("$"):
            c.text((5.9, y), b, pos="right", gap=0)
        else:
            words(c, 5.9, y, b, pos="right", colour=MOMENTUM)
        words(c, 9.8, y, d, pos="right", colour=WRONG)
