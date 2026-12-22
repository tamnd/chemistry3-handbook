"""F1, Chapter 5, fig:are-same-amount. The concentration of a drug after an injection and after a tablet, with the same area."""

from _f1_05 import CURVE, THIRD, injected, swallowed

from chb.figlib import WIDE, figure, tint
from chb.figlib import physics as ph


@figure("f1-05-same-amount", size=(WIDE, 2.8), kind="graph",
        alt="The concentration of a drug in milligrams per litre against the time in hours. After the injection it starts at 12.5 and "
            "falls to half in 4 hours. After the tablet it climbs from zero to a top of 8.4 after about 2 hours, crosses the first curve "
            "and then stays above it. Both areas are 72.")
def same_amount(c):
    f = ph.Frame(c, (0, 24), (0, 13.6), box=(0, 0, 11.6, 6.0))
    ts = [0.1 * i for i in range(241)]
    top = max(ts, key=swallowed)
    assert 2 < top < 2.5 and round(swallowed(top), 1) == 8.4
    for g, hue in ((injected, CURVE), (swallowed, THIRD)):
        c.polygon([f(0, 0), *(f(t, g(t)) for t in ts), f(24, 0)], fill=tint(hue, 0.8), color="none", width=0)
    f.axes("", "", "", "", xticks=(0, 4, 8, 12, 16, 20, 24), yticks=(0, 5, 10), over=0.3)
    c.curve([f(t, injected(t)) for t in ts], color=CURVE, width=1.7)
    c.curve([f(t, swallowed(t)) for t in ts], color=THIRD, width=1.7)
    c.text(f(1.6, 11.6), "injection", pos="right", color=CURVE, gap=0)
    c.text(f(6.2, 6.4), "tablet", pos="right", color=THIRD, gap=0)
    c.text((0.1, 6.6), "concentration (mg/L)", pos="right", gap=0)
    c.text((11.6, -1.25), "time (h)", pos="left", gap=0)
