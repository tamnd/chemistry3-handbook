"""F3, Chapter 11, fig:man-answer-changed-method. What six laboratories miss with two methods in two known samples."""

from _f3_11 import BOTH, IN, KNOWN, mean, near, stdev

from chb.figlib import FULL, figure

OLD = {80: (78, 83, 75, 85, 81, 79), 40: (39.2, 41.1, 37.4, 42.6, 40.8, 39.5)}
NEW = {80: (74.5, 76.0, 73.8, 76.4, 75.3, 74.8), 40: (34.9, 35.6, 34.6, 36.0, 35.2, 34.9)}


@figure("f3-11-answer-changed-method", size=(FULL, 2.3), kind="graph",
        alt="Four columns of six dots on an axis of result minus known value, from -8 to 6. The old method spreads around zero in both samples. The new "
            "method stands near -4.9 and -4.8, with narrow columns.")
def answer_changed_method(c):
    def y(d):
        return 2.3 * (d + 8) / 14
    assert near(mean(NEW[80]) - 80, -4.9, 1) and near(mean(NEW[40]) - 40, -4.8, 1) and near(stdev(OLD[80]), 3.6, 1) and near(stdev(NEW[80]), 1.0, 1)
    c.segment((0, y(-8)), (0, y(6)), width=0.6)
    for t in (-8, -4, 0, 4):
        c.tick((0, y(t)), direction=(1, 0))
        c.label((0, y(t)), str(t), pos="left", size="footnotesize", tick=True, gap=3)
    c.text((0, y(6.4)), "result minus known value, mg in 1 kg", pos="above right", gap=0)
    c.segment((0, y(0)), (5.6, y(0)), color=KNOWN, width=1.2)
    c.text((5.6, y(0)), "known", pos="right", gap=3, color=KNOWN)
    for x, known, data, color, name in ((0.8, 80, OLD, IN, "old"), (1.9, 80, NEW, BOTH, "new"), (3.7, 40, OLD, IN, "old"), (4.8, 40, NEW, BOTH, "new")):
        for k, v in enumerate(data[known]):
            c.point((x + 0.07 * (k - 2.5), y(v - known)), color=color, r=2.6)
        m = mean(data[known]) - known
        c.segment((x - 0.32, y(m)), (x + 0.32, y(m)), color=color, width=1.4)
        c.text((x, y(-8) - 0.1), name, pos="center", color=color)
    c.text((1.35, y(-8) - 0.36), "80 in the sample", pos="center")
    c.text((4.25, y(-8) - 0.36), "40 in the sample", pos="center")
