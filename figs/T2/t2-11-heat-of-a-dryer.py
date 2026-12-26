"""T2, Chapter 11, fig:scd-heat-of-a-dryer. The heat of the dryer of ex:scd-heat-account as bands, for 1 kg of water."""

from _t2 import GREY, HEAT, page, says, tint, words
from chb.figlib import FULL, figure


@figure("t2-11-heat-of-a-dryer", size=(FULL, 2.6), kind="graph",
        alt="A wide red band enters from the left with 4.29 megajoules. It parts into two: 2.45 megajoules leave with the vapour, "
            "and 1.84 megajoules leave as warm air.")
def views(c):
    page(c, FULL, 2.6)
    one = 0.75
    inn, vapour = 4.29, 2.45
    gone = inn - vapour
    assert round(100 * vapour / inn) == 57 and round(gone, 2) == 1.84


    def band(p, q, v, ink, k):
        h = one * v / 2
        way = [(p[0] + (q[0] - p[0]) * i / 24, p[1] + (q[1] - p[1]) * (3 * (i / 24) ** 2 - 2 * (i / 24) ** 3)) for i in range(25)]
        c.path([(x, y + h) for x, y in way] + [(x, y - h) for x, y in reversed(way)], closed=True, color=ink, width=0.6, fill=tint(ink, k))


    m = 3.3
    band((0.5, m), (4.6, m), inn, HEAT, 0.55)
    top = m + one * inn / 2
    band((4.6, top - one * vapour / 2), (9.0, 4.55), vapour, HEAT, 0.55)
    band((4.6, top - one * vapour - one * gone / 2), (9.0, 1.55), gone, GREY, 0.6)
    words(c, 2.5, m, ["heater:", "4.29 MJ"])
    words(c, 9.2, 4.55, ["the vapour takes 2.45 MJ:", "57 \\% do the job"], pos="right", colour=HEAT)
    words(c, 9.2, 1.55, ["warm air takes 1.84 MJ:", "43 \\% leave through the pipe"], pos="right", colour="mutedtext")
    c.segment((0.5, 0.45), (0.5, 0.45 + one), color="ink", width=1.0)
    for y in (0.45, 0.45 + one):
        c.segment((0.42, y), (0.58, y), color="ink", width=1.0)
    words(c, 0.7, 0.45 + one / 2, "1 MJ", pos="right")
    says(c, 13.2, 0.3, "computed")
