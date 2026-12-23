"""P3, Chapter 12, fig:ext-depth-of-the-valley. How far the Gibbs energy of CO and steam falls, and by what."""

from _p3_12 import GIBBS, GREY, dot, page, ph, road, shift, words

from chb.figlib import FULL, figure

COLOURS = "real"
X = 0.5453
MIX, LOW, END = road(0), road(X), road(1)
assert (round(MIX, 1), round(LOW, 1), round(MIX - LOW, 1), round(END, 1), round(shift(1000), 1)) == (-11.5, -24.6, 13.1, -14.5, -3.0)


@figure("p3-12-depth-of-the-valley", size=(FULL, 3.0), kind="graph",
        alt="The Gibbs energy in kJ against the extent, counted from unmixed carbon monoxide and steam. An arrow at the left goes from 0 to "
            "minus 11.5: the gases mix. The curve falls from there by 13.1 to minus 24.6 at 0.545 mol: they react. It climbs again to minus 14.5 at the right end. "
            "The unmixed products lie at minus 3.0.")
def depth(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (0, 1), (-29, 1), box=(3.3, 0.9, 10.4, 7.0))
    f.axes("\\xi", "G_\\mathrm{sys}", "mol", "kJ", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=(-25, -20, -15, -10, -5, 0))
    f.curve(road, 0, 1, color=GIBBS, width=2.0, n=400)
    c.segment(f(0, 0), f(1, shift(1000)), color=GREY, width=1.0, dash="dashed")
    words(c, f(0.5, -1.4), "each gas in its own box", pos="below", color="mutedtext", gap=6)
    for x, y in ((0, 0), (0, MIX), (1, shift(1000)), (1, END), (X, LOW)):
        dot(c, f(x, y))
    c.arrow(f(0.035, -0.4), f(0.035, MIX + 0.2), color=GIBBS, width=1.4)
    words(c, f(0.05, -7.6), "mix: −11.5", pos="right", color=GIBBS, gap=2)
    c.segment(f(0, MIX), f(X, MIX), color="muted", width=0.7, dash="dotted")
    c.arrow(f(X, MIX), f(X, LOW + 0.5), color=GIBBS, width=1.4)
    words(c, f(X, -17.5), "react: −13.1", pos="right", color=GIBBS, gap=4)
    words(c, f(X, LOW), "−24.6", pos="below", gap=4)
    words(c, f(1, shift(1000)), "−3.0", pos="right", gap=4)
    words(c, f(1, END), "−14.5", pos="right", gap=4)
