"""T2, Chapter 4, fig:mfx-fall-or-vanish. The time for a fall of 2 m and the life of a cold drop against its width, on axes in powers of ten."""

from _t2 import BACK, GREY, MARK, MOLECULES, MOMENTUM, SUGAR, page, says, tint, words
from _t2_04 import fall, graph, life, math

from chb.figlib import FULL, figure

CROSS = next(k / 1000 * 1e-3 for k in range(10, 300) if life(k / 1000 * 1e-3) > fall(k / 1000 * 1e-3))
assert 0.075 < CROSS * 1000 < 0.082


@figure("t2-04-fall-or-vanish", size=(FULL, 3.0), kind="graph",
        alt="Two lines on axes in powers of ten. The time to fall 2 metres goes down with the width, the life goes up. They cross "
            "at 0.08 millimetres and 10 seconds. Smaller drops vanish on the way, larger ones arrive.")
def views(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.7, 1.5, 9.4, 6.6), (-5, math.log10(3e-4)), (-1, 3), [], [], "width of the drop", "time")
    for d, name in ((1e-5, "10 µm"), (3e-5, "30 µm"), (1e-4, "0.1 mm"), (3e-4, "0.3 mm")):
        k = math.log10(d)
        c.segment(g(k, -1), g(k, 3), color=tint(GREY, 0.7), width=0.5, layer=BACK)
        words(c, g(k, 0)[0], 1.15, name)
    for s, name in ((0.1, "0.1 s"), (1, "1 s"), (10, "10 s"), (100, "100 s"), (1000, "1000 s")):
        c.segment(g(-5, math.log10(s)), g(math.log10(3e-4), math.log10(s)), color=tint(GREY, 0.7), width=0.5, layer=BACK)
        words(c, 1.6, g(0, math.log10(s))[1], name, pos="left")
    ks = [-5 + (math.log10(3e-4) + 5) * i / 60 for i in range(61)]
    c.path([g(k, math.log10(fall(10**k))) for k in ks if fall(10**k) < 1000], color=MOMENTUM, width=2.0)
    c.path([g(k, math.log10(life(10**k))) for k in ks if life(10**k) < 1000], color=MOLECULES, width=2.0)
    c.circle(g(math.log10(CROSS), math.log10(fall(CROSS))), 0.14, color=SUGAR, width=1.6, layer=MARK)
    words(c, 9.8, g(0, math.log10(fall(3e-4)))[1], "time to fall 2 m", pos="right", colour=MOMENTUM)
    words(c, 9.8, g(0, math.log10(life(3e-4)))[1], "life of the drop", pos="right", colour=MOLECULES)
    words(c, *g(-4.55, 0.45), "vanishes first", pos="center")
    words(c, *g(-3.85, 2.55), "arrives first", pos="center")
    says(c, 13.2, 0.4, "computed")
