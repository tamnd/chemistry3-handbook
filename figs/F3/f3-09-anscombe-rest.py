"""F3, Chapter 9, fig:fit-anscombe-rest. What the line leaves over in the first three sets of Anscombe."""

from _f3_09 import ANSCOMBE, FOUR, REST, dots, drops, frame, near

from chb.figlib import FULL, figure

assert near(max(FOUR[2].d), 3.24, 2) and near(FOUR[1].d[7], -1.90, 2)


@figure("f3-09-anscombe-rest", size=(FULL, 2.0), panels=3, cols=3, kind="graph",
        alt="Three graphs of residuals against x. Set 1: points above and below zero in no order. Set 2: a clean arch, below "
            "zero at both ends and above zero in the middle. Set 3: ten points on a falling line and one far above, at 3.2.")
def anscombe_rest(*cs):
    for k, (c, (xs, _), g) in enumerate(zip(cs, ANSCOMBE[:3], FOUR[:3], strict=True)):
        f = frame(c, (3, 15), (-2.5, 3.5), (0, 0, 3.9, 3.2), x="", y="d", xticks=(5, 10, 15), yticks=(-2, 0, 2), xat=-2.5)
        c.segment(f(3, 0), f(15, 0), width=0.8)
        drops(f, xs, g.d, 0, 0, width=0.7)
        dots(f, xs, g.d, r=2.0, color=REST)
        c.caption = f"set {k + 1}"
