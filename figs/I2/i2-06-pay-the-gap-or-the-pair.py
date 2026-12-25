"""I2, Chapter 6, fig:spn-bill. The cost of both fillings of six electrons against the price of a step, for a pair that costs 7."""

from _i2_06 import AIMS, BETWEEN, bill, frame, page, say, tint
from chb.figlib import FULL, figure


@figure("i2-06-pay-the-gap-or-the-pair", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="A graph of the cost of six electrons against the price of a step up, from 0 to 14, for a pair that costs 7. The line for spread out climbs from 7 to 35. The line for together below stays at 21. They cross at 7: to the left "
            "spread out is cheaper, to the right together below.")
def pay_the_gap_or_the_pair(c):
    page(c, FULL, 2.5)
    g = frame(c, (0, 14), (0, 36), (1.1, 1.1, 8.9, 5.7))
    c.polygon([g(0, 0), g(7, 0), g(7, 36), g(0, 36)], fill=tint(AIMS, 0.9), color=None, width=0)
    c.polygon([g(7, 0), g(14, 0), g(14, 36), g(7, 36)], fill=tint(BETWEEN, 0.9), color=None, width=0)
    g.axes("", "", xticks=(0, 4, 7, 12), yticks=(0, 7, 14, 21, 28, 35), over=0.2, grid=False)
    g.curve(([0, 14], [bill(6, "high", x, 7)[2] for x in (0, 14)]), color=AIMS)
    g.curve(([0, 14], [bill(6, "low", x, 7)[2] for x in (0, 14)]), color=BETWEEN)
    at = g(7, 21)
    c.circle(at, 0.11, fill="ink")
    say(c, 9.15, g(0, 33.8)[1], "spread out: 2 steps, 1 pair", pos="right", hue=AIMS)
    say(c, 9.15, g(0, 21)[1], "together: no step, 3 pairs", pos="right", hue=BETWEEN)
    say(c, 5.0, 0.3, "price of a step up, in coins", hue="muted")
    say(c, 1.1, 6.1, "cost in coins", pos="right", hue="muted")
    for u, words in ((3.5, "spread out wins"), (10.5, "together wins")):
        say(c, g(u, 0)[0], g(0, 3)[1], words, small=True)
