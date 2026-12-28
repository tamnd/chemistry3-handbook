"""T2, Chapter 10, fig:abx-bottle-backwards. Gas out of a drink, and gas into water."""

from _t2 import BACK, GREY, MOLECULES, WATER, page, words
from _t2_10 import dots, random, rect, under

from chb.figlib import FULL, figure


@figure("t2-10-bottle-backwards", size=(FULL, 3.1), kind="particles",
        alt="Two glasses. On the left the water has many molecules of carbon dioxide and the air above hardly any, and arrows point "
            "up. On the right the water is clean, the gas above is rich, and arrows point down.")
def views(c):
    page(c, FULL, 3.1)
    rng = random.Random(3)
    for x, low, high, t in ((1.0, 24, 1, "an open drink"), (7.6, 2, 20, "clean water under a rich gas")):
        rect(c, x, 1.2, x + 4.8, 3.9, colour=None, fill=WATER, k=0.76, width=0, layer=BACK)
        rect(c, x, 3.9, x + 4.8, 6.6, colour=None, fill=GREY, k=0.94, width=0, layer=BACK)
        c.segment((x, 3.9), (x + 4.8, 3.9), color=WATER, width=1.4)
        dots(c, rng, (x + 0.1, 1.3, x + 4.7, 3.55), low, apart=0.38, r=0.075)
        dots(c, rng, (x + 0.1, 4.8, x + 4.7, 6.5), high, apart=0.33, r=0.075)
        c.path([(x, 6.6), (x, 1.2), (x + 4.8, 1.2), (x + 4.8, 6.6)], color="ink", width=1.4)
        words(c, x + 2.4, 7.2, t)
    for dx in (0.7, 2.7, 4.2):
        c.arrow((1.0 + dx, 3.62), (1.0 + dx, 4.65), color=MOLECULES, width=1.6)
        c.arrow((7.6 + dx, 4.65), (7.6 + dx, 3.55), color=MOLECULES, width=1.6)
    words(c, 3.4, 0.65, "more than at rest: out", colour=MOLECULES)
    words(c, 10.0, 0.65, "less than at rest: in", colour=MOLECULES)
