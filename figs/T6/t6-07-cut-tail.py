"""T6, Chapter 7, section 3. A record that ends too early: the share that is seen and the mean. The moving form shifts the end."""

from _t6 import GREY, TANK, WRONG, curve, page, plot, says, under, words
from _t6_07 import FULL, cut, figure, same, tanks_e

H = 2.8
END = 2
same(cut(END)[0], 0.865, 3)
same(cut(END)[1], 0.687, 3)


@figure("t6-07-cut-tail", size=(FULL, H), kind="graph",
        alt="The curve of a stirred tank, which falls from one, with time in units of the space time. The record ends at two. The part up to there is shaded, it holds 86 percent of the pulse, and its mean stands at 0.69. The tail after two is open, and the true mean stands at one.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.4, 12.4, 5.8), (0, 5), (0, 1.05), (0, 1, 2, 3, 4, 5), (0, 0.5, 1), r"time in units of $\tau$", r"$\tau E(t)$")
    f = lambda t: tanks_e(1, t)  # noqa: E731
    under(c, at, f, 0, END, TANK, share=0.72)
    curve(c, at, f, 0, END, colour=TANK, width=2.4)
    curve(c, at, f, END, 5, colour=GREY, width=1.6, dash="dashed")
    c.segment(at(END, 0), at(END, 0.95), color=WRONG, width=1.6)
    words(c, *at(END + 0.08, 0.9), "the record ends here", pos="right", colour=WRONG)
    m = cut(END)[1]
    c.segment(at(m, 0), at(m, 0.97), color=TANK, width=1.2, dash="dashed")
    words(c, *at(m + 0.03, 0.9), "mean seen: 0.69", pos="right", colour=TANK)
    c.segment(at(1, 0), at(1, 0.62), width=1.2, dash="dashed")
    words(c, *at(1.03, 0.57), "true mean: 1", pos="right")
    words(c, *at(0.33, 0.25), r"86 \%")
    words(c, *at(2.9, 0.23), r"14 \% come later", pos="right", colour="mutedtext")
    says(c, 13.3, 0.3, "computed, stirred tank")
