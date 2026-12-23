"""A1, Chapter 14, fig:qua-signals. Four signals of a chart, each with a usual cause. The numbers are invented."""

from _a1_14 import Chart, page, words

from chb.figlib import FULL, figure

CHARTS = (("one point outside", "a slip on one day", (0.6, -0.9, 0.3, 1.2, -0.4, -1.1, 3.6, 0.2, -0.7, 0.9, -0.3, 0.5)),
          ("a jump", "something was replaced", (0.4, -0.8, 0.9, -0.3, -1.0, 0.5, 2.1, 1.4, 2.6, 1.7, 2.3, 1.5)),
          ("a slope", "something grows old", (-0.9, 0.2, -0.6, 0.5, -0.1, 0.9, 0.4, 1.4, 1.0, 1.9, 1.6, 2.5)),
          ("a wider scatter", "something has become loose", (0.4, -0.6, 0.2, 0.7, -0.5, -0.2, 2.3, -2.6, 1.7, -1.9, 2.8, -2.4)))


@figure("a1-14-four-signals", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Four charts of twelve days. One point above the upper limit, and peace after it: a slip on one day. A jump upwards after day six: something was replaced. A slope: something grows old. A scatter that becomes four "
            "times as wide around the same middle: something has become loose.")
def signals(c):
    page(c, FULL, 3.1)
    for k, (head, why, values) in enumerate(CHARTS):
        x, y = 0.1 + 6.75 * (k % 2), 4.45 - 3.95 * (k // 2)
        Chart(c, (x, y, x + 6.5, y + 2.7), 12).points(values, r=0.085)
        words(c, (x + 3.25, y + 3.0), r"\textbf{" + head + "}")
        words(c, (x + 3.25, y - 0.25), why, colour="mutedtext")
