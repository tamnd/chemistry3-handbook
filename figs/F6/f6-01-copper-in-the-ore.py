"""F6, Chapter 1, fig:fcm-ore. The mass of ore for one kilogram of copper: 1 / (0.575 * share), with no loss."""

from _f6_01 import SOURCE, WIDE, figure, page, say

from chb.figlib import physics as ph

SHARE = 2 * 63.55 / 221.1
ore = lambda p: 100 / (SHARE * p)
assert round(ore(5), 1) == 34.8 and round(ore(100), 2) == 1.74


@figure("f6-01-copper-in-the-ore", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="A curve that falls steeply. At 3 percent of malachite one kilogram of copper needs 58 kilograms of ore, at 5 percent 34.8, at 20 percent 8.7, at 50 percent 3.5.")
def copper(c):
    page(c, WIDE, 2.5)
    f = ph.Frame(c, (0, 50), (0, 60), box=(1.1, 0.95, 9.9, 5.35))
    f.axes("", "", xticks=range(0, 51, 10), yticks=range(0, 61, 10))
    f.curve(ore, 2.9, 50)
    p = f(5, ore(5))
    c.circle(p, 0.1, color=SOURCE, fill=SOURCE, width=0.4)
    c.path([(p[0] + 0.12, p[1] + 0.04), (p[0] + 0.75, p[1] + 0.3)], color=SOURCE, width=0.8)
    say(c, p[0] + 0.85, p[1] + 0.35, ["5 percent of malachite:", "34.8 kg of ore"], pos="right", color=SOURCE)
    say(c, 5.5, 0.2, "malachite in the ore, in percent of the mass")
    say(c, 0.7, 5.95, "ore for 1 kg of copper, in kg", pos="right")
