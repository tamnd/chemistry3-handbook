"""P7, Chapter 10, fig:duk-ask-and-give. The lack climbs, one over the length falls, and the current is the product."""

from _p7 import STRUT, page
from _p7_10 import D, F, duck, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CURVE, N = duck()
XS = [p[0] for p in CURVE[:N]]
LACK = [1 / (1 + 2.718281828459045 ** (-x / 25.693)) for x in XS]
LENGTH = [1e6 * F * D * s / (10 * p[1]) for s, p in zip(LACK, CURVE[:N], strict=True)]                   # micrometres
FIRST = LENGTH[40]
assert abs(FIRST - 13.4) < 0.3 and abs(LENGTH[-1] - 64.4) < 1, (FIRST, LENGTH[-1])
TOP = max(p[1] for p in CURVE[:N])


@figure("p7-10-ask-and-give", size=(FULL, 3.1), kind="graph",
        alt="Three curves against the potential from minus 200 to 200 millivolts, each as a part of its largest value. The lack at the metal climbs like a step from 0 to 1 around the middle. One over the length stays at 1 "
            "until minus 50 millivolts and then falls to about 0.2. The current, a thick curve, climbs with the first and falls with the second; its peak is at 28 millivolts.")
def ask(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (-200, 200), (0, 1.1), box=(1.3, 1.25, 12.9, 6.8))
    f.axes("", "", "", "", xticks=(-200, -100, 0, 100, 200), yticks=(0, 0.5, 1), over=0.12)
    names(c, f, "potential past the middle, mV", "part of the largest value", down=0.85, up=0.2)
    f.curve((XS, LACK), color="ink", width=1.8)
    f.curve((XS[8:], [min(1, FIRST / a) for a in LENGTH[8:]]), color="ink", width=1.8, dash="dashed")
    f.curve((XS, [p[1] / TOP for p in CURVE[:N]]), color="accent", width=2.8)
    c.segment(f(28.5, 0), f(28.5, 1), color="muted", width=0.8, dash="dotted")
    c.text(f(142, 0.985), STRUT + "lack at the metal", pos="below", gap=3)
    c.text(f(-120, 1.0), STRUT + "one over the length", pos="below", gap=5)
    c.text(f(120, 0.65), STRUT + "current", pos=45, gap=4, color="accent")
