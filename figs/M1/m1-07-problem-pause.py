"""M1, Chapter 7: problem pause."""

import math

from _m1_07 import GREY, GROWTH, LIVES, ONE, graph, page, words

from chb.figlib import FULL, figure


H = 2.2


@figure("m1-07-problem-pause", size=(FULL, H), aspect="auto", kind="graph",
        alt="Conversion in percent against time in minutes. The grey curve climbs from zero at once. The blue one lies at zero until 40 minutes and then climbs beside it with the same slope.")
def pause(c):
    page(c, FULL, H)
    f = graph(c, (0, 240), (0, 15), (1.4, 1.15, 10.0, 4.75), (0, 40, 80, 120, 160, 200, 240), (0, 5, 10, 15), "time in minutes", "conversion in percent")
    k = GROWTH["styrene"][0] * LIVES["styrene"][0] * 60
    law = lambda t: 100 * (1 - math.exp(-k * max(0, t)))
    f.curve(law, 0, 240, color=GREY, width=1.8)
    f.curve(lambda t: law(t - 40), 0, 240, color=ONE, width=1.8, dash="dashed", n=200)
    words(c, 10.2, f(0, law(240))[1], "no inhibitor", GREY, "right")
    words(c, 10.2, f(0, law(200))[1], "some inhibitor", ONE, "right")
