"""F3, Chapter 9, fig:fit-lab-bubble. The residuals of the ten simulated fills, without and with a bubble in the one at 6 mL."""

from _f3_09 import REST, dots, drops, frame, near
from _f3_09_lab import MARKS, TEN_FILLS, WITH_BUBBLE

from chb.figlib import FULL, figure

assert near(TEN_FILLS.u, 0.057, 3) and near(WITH_BUBBLE.u, 0.081, 3) and near(TEN_FILLS.b - WITH_BUBBLE.b, 0.002, 3)
assert min(WITH_BUBBLE.d) == WITH_BUBBLE.d[5] and near(WITH_BUBBLE.d[5], -0.18, 2)


@figure("f3-09-lab-bubble", size=(FULL, 2.3), panels=2, cols=2, kind="graph",
        alt="Two graphs of ten residuals against the mark. In (a) all lie within 0.1 grams of zero, in no order. In (b) the point at 6 "
            "millilitres lies at -0.18 grams, and most of the others have moved a little above zero.")
def bubble(*cs):
    for c, fit_, name in zip(cs, (TEN_FILLS, WITH_BUBBLE), ("ten good fills", "one with a bubble"), strict=True):
        f = frame(c, (0, 10.6), (-0.22, 0.14), (0, 0, 5.6, 3.4), x="x", y="d", xunit="mL", yunit="g", xticks=(0, 2, 4, 6, 8, 10),
                  yticks=(-0.2, -0.1, 0, 0.1), xat=-0.22)
        c.segment(f(0, 0), f(10.6, 0), width=0.8)
        drops(f, MARKS, fit_.d, 0, 0, width=0.7)
        dots(f, MARKS, fit_.d, color=REST, r=2.2)
        c.caption = name
