"""T3, Chapter 1, fig:www-delays-side-by-side. Four cases: from the use to the sign, and from the sign to the rule."""

from _t3 import GONE, page, words
from _t3_01 import VOICE, rect
from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("t3-01-delays-side-by-side", size=(FULL, 2.75), kind="graph",
        alt="Four bars on an axis from 1920 to 1990. The ochre part is the time from the first use to the first sign, the grey part"
            " the time from the sign to the rule. The canal: 1942, 1954, 1980. Lead in petrol: 1923, 1924, 1973. The cooling gas: "
            "1930, 1974, 1987. DDT: the 1940s with a dashed edge, 1962, 1972. The grey part of the lead is the longest.")
def views(c):
    page(c, FULL, 2.75)
    f = ph.Frame(c, (1920, 1990), (0, 4), box=(3.3, 1.2, 12.9, 5.6))
    f.axes("", "", xticks=range(1920, 1991, 10), yticks=(), over=0.2)
    cases = [("the canal", 1942, 1954, 1980), ("lead in petrol", 1923, 1924, 1973), ("the cooling gas", 1930, 1974, 1987), ("DDT", 1944, 1962, 1972)]
    for i, (name, use, sign, rule) in enumerate(cases):
        lo, hi = f(use, 3.22 - i), f(sign, 3.78 - i)
        end = f(rule, 3.78 - i)
        rough = name == "DDT"
        rect(c, lo[0], lo[1], hi[0], hi[1], None if rough else GONE, GONE, 0.55, 0 if rough else 0.9)
        if rough:
            c.path([(hi[0], lo[1]), (lo[0], lo[1])], color=GONE, width=0.9)
            c.path([(hi[0], hi[1]), (lo[0], hi[1])], color=GONE, width=0.9)
            c.path([(lo[0], lo[1]), (lo[0], hi[1])], color=GONE, width=1.4, dash="dashed")
        rect(c, hi[0], lo[1], end[0], end[1], VOICE, VOICE, 0.55, 0.9)
        words(c, 0.3, (lo[1] + hi[1]) / 2, name, pos="right")
        words(c, (hi[0] + end[0]) / 2, (lo[1] + hi[1]) / 2, str(rule - sign))
        if sign - use > 4 and not rough:
            words(c, (lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, str(sign - use))
    rect(c, 3.4, 6.2, 3.75, 6.5, GONE, GONE, 0.55, 0.9)
    words(c, 3.9, 6.35, "use to sign, years", pos="right", colour=GONE)
    rect(c, 8.2, 6.2, 8.55, 6.5, VOICE, VOICE, 0.55, 0.9)
    words(c, 8.7, 6.35, "sign to rule, years", pos="right", colour=VOICE)
