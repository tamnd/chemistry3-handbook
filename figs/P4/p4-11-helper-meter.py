"""P4, Chapter 11, fig:hel-helper-meter. B against the time in A = B with K = 4, for three amounts of a helper."""

from _p4_11 import FULL, NEW, OLD, frame, math, page

from chb.figlib import figure

K, KF = 4, 0.010                                       # and the constant forward without a helper, 1/s
AMOUNTS = ((0, "no helper", OLD, "dashed"), (4, "helper 1", NEW, "solid"), (19, "helper 4.75", NEW, "solid"))
END = 100 * K / (1 + K)
assert END == 80


def b(t, more):
    """Percent of B. more is k_c[C]/k_0."""
    k = KF * (1 + more) * (1 + 1 / K)
    return END * (1 - math.exp(-k * t))


assert round(b(math.log(2) / 0.0125, 0), 6) == 40


@figure("p4-11-helper-meter", size=(FULL, 2.75), kind="graph",
        alt="The percent of B against the time from 0 to 250 seconds. Three curves start at zero. With much helper the curve is at 80 percent after "
            "20 seconds, with less after about 80, and without a helper it has 76 percent after 250. A dashed line at 80 percent is the end of "
            "all three.")
def meter(c):
    page(c, FULL, 2.75)
    f = frame(c, (0, 250), (0, 100), (1.1, 1.0, 10.4, 6.0))
    f.axes("t", "\\mathrm{B}", "s", "\\%", xticks=range(0, 251, 50), yticks=range(0, 101, 20), over=0.3)
    c.segment(f(0, END), f(250, END), color="ink", width=0.8, dash="dashed")
    for more, _, colour, dash in AMOUNTS:
        f.curve(lambda t, m=more: b(t, m), color=colour, dash=dash, n=400)
    c.text((10.6, f(0, 82)[1]), "the end, for all", pos="right", gap=0)
    c.text(f(11, 84), "much helper", pos="above right", gap=1, color=NEW)
    c.text(f(47, 63), "some helper", pos="right", gap=4, color=NEW)
    c.text(f(100, 49), "no helper", pos="right", gap=4, color=OLD)
