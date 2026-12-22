"""F1, Chapter 11, fig:cha-one-place. The mean as a balance of areas for one place, and its spread for each chance."""

from _f1_11 import HEAVY, LIGHT, MARK

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl

Q = 0.25


@figure("f1-11-one-place", size=(FULL, 2.4), aspect="auto", panels=2, share=False, kind="graph",
        alt="Left: the count of one place over the share of the cases. For three fourths of the cases it is 0, and for the last fourth it is "
            "1. A line at one fourth is the mean. The area between the line and the count is the same below and above it. Right: p "
            "times 1 minus p over p. The curve starts at 0, reaches 0.25 at one half, and is 0 again at 1.")
def one_place(a, b):
    a.caption = "the count of one place"
    pl.plot_frame(a, 0, 1, 0, 1.1, x=r"\text{share of the cases}", y=r"\text{count}", xticks=(0, 0.25, 0.5, 0.75, 1), yticks=(0, 0.25, 1),
                  yticklabels=("0", r"\text{¼}", "1"), grid=False)
    a.polygon([(0, 0), (1 - Q, 0), (1 - Q, Q), (0, Q)], fill=tint(LIGHT, 0.6), color="none", width=0)
    a.polygon([(1 - Q, Q), (1, Q), (1, 1), (1 - Q, 1)], fill=tint(HEAVY, 0.6), color="none", width=0)
    assert (1 - Q) * Q == Q * (1 - Q) and (1 - Q) * Q ** 2 + Q * (1 - Q) ** 2 == Q * (1 - Q)
    a.segment((0, Q), (1, Q), color=MARK, width=1.4, dash="dashed")
    a.path([(0, 0), (1 - Q, 0), (1 - Q, 1), (1, 1)], width=1.8)
    a.text((0.36, Q), "mean", pos="above", gap=3, color=MARK)
    b.caption = "square of its spread"
    pl.plot_frame(b, 0, 1, 0, 0.3, x="p", y=r"\sigma_1^2", xticks=(0, 0.25, 0.5, 0.75, 1), yticks=(0, 0.1, 0.2))
    b.path([(i / 100, i / 100 * (1 - i / 100)) for i in range(101)], color=LIGHT, width=1.8)
    b.points([(0.5, 0.25), (Q, Q * (1 - Q))], color=HEAVY, r=3)
    b.text((0.5, 0.25), "fair coin", pos="above", gap=5, color=HEAVY)
    b.text((Q, Q * (1 - Q)), "as in (a)", pos="below right", gap=5, color=HEAVY)
