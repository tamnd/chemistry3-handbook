"""E1, Chapter 5, fig:tea-cold-brew. Caffeine in cold and in hot brew of four powders (Fuller and Rao 2017), mg in one litre."""

from _e1_05 import AMBER, BLUE, lines, page, say, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS = (("medium roast,", "medium grind", (1180, 90), (1040, 70)), ("medium roast,", "coarse grind", (1230, 60), (970, 70)),
        ("dark roast,", "medium grind", (1080, 70), (1060, 70)), ("dark roast,", "coarse grind", (990, 30), (840, 10)))


@figure("e1-05-warm-and-cold-brew", size=(FULL, 2.55), kind="graph",
        alt="Caffeine in milligrams per litre for four coffees, made cold in 24 hours and hot in 6 minutes. Medium roast, medium grind: 1180 and 1040. Medium roast, coarse grind: "
            "1230 and 970. Dark roast, medium grind: 1080 and 1060. Dark roast, coarse grind: 990 and 840.")
def brew(c):
    page(c, FULL, 2.55)
    f = ph.Frame(c, (0, 4), (0, 1400), box=(1.2, 1.35, 13.2, 5.4))
    f.axes("", "", xticks=(), yticks=(0, 500, 1000))
    say(c, 1.4, 5.9, "milligrams of caffeine in one litre", pos="right")
    for i, (a, b, cold, hot) in enumerate(ROWS):
        for x, (v, e), colour in ((i + 0.31, cold, BLUE), (i + 0.69, hot, AMBER)):
            p, q = f(x - 0.17, 0), f(x + 0.17, v)
            c.path([p, (q[0], p[1]), q, (p[0], q[1])], closed=True, color=colour, width=0.9, fill=tint(colour, 0.45))
            for s in (-1, 1):
                c.segment((f(x - 0.06, 0)[0], f(0, v + s * e)[1]), (f(x + 0.06, 0)[0], f(0, v + s * e)[1]), width=0.9)
            c.segment(f(x, v - e), f(x, v + e), width=0.9)
            say(c, f(x, 0)[0], f(0, 330)[1], f"{v}")
        lines(c, f(i + 0.5, 0)[0], 0.98, (a, b), step=0.4)
    say(c, 9.35, 5.9, "cold, 24 h", BLUE, "right")
    say(c, 11.35, 5.9, "hot, 6 min", AMBER, "right")
