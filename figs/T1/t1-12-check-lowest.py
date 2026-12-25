"""T1, Chapter 12, Section 4, for question 1. The sum of both costs before a change and after two changes. In A the gas costs twice as
much, in B the pumping; the page does not say so."""

from _t1 import page
from _t1_12 import BILL, GREY, LAND, best, costs, dot, line, plot, words

from chb.figlib import FULL, figure

H = 3.2


def total(gas, pump):
    return lambda a: gas * costs(a / 100, 0.01 * pump / gas)[0] + gas * costs(a / 100, 0.01 * pump / gas)[1]


CURVES = [("before", 1, 1, GREY, 33), ("A", 2, 1, BILL, 41), ("B", 1, 2, LAND, 25)]


@figure("t1-12-check-lowest", size=(FULL, H), kind="graph",
        alt="Three curves with a lowest point each, against the percent of argon in the purge. The grey curve, before, is lowest at 33 percent with 7.8. Curve A is lowest at 41 percent with 9.5. Curve B is lowest at 25 percent with 13.2.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.2, 12.4, 6.75), (0, 60), (0, 24), range(0, 61, 10), range(0, 25, 4), xlabel="argon in the purge, percent",
              ylabel="sum of both costs", grid=True)
    for name, gas, pump, colour, low in CURVES:
        f = total(gas, pump)
        a = 100 * best(0.01 * pump / gas)
        assert round(a) == low and f(a) < min(f(a - 1), f(a + 1))
        line(c, at, f, 4, 60, top=23.8, color=colour, width=2.0)
        p = at(a, f(a))
        c.segment(at(a, 0), p, color=colour, width=0.8)
        dot(c, p, colour, 0.11)
        q = at(60, f(60))
        words(c, q[0] + 0.12, q[1] + (0.16 if name == "A" else -0.16 if name == "before" else 0), name, pos="right", gap=1, colour=colour if name != "before" else "mutedtext")
