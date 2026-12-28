"""A3, Chapter 14: label and reading."""

from _a3_14 import ANALYTE, WRONG, Graph, page, rect, words
from chb.figlib import FULL, figure


@figure("a3-14-label-and-reading", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="An axis of milligrams of quinine per litre from 58 to 82 with an upright line at the label, 65. Above: one reading at "
            "70 with a thick bar from 66.8 to 73.2 and a thin line from 60.4 to 79.6, which crosses the label. Below: the mean of "
            "four at 70 with a thick bar from 68.4 to 71.6 and a thin line from 65.2 to 74.8, which does not reach the label.")
def label_and_reading(c):
    page(c, FULL, 2.2)
    g = Graph(c, (58, 82), (0, 1), (3.5, 1.25, 9.6, 3.1), [60, 65, 70, 75, 80], [], "quinine, mg/L", "")
    c.segment(g(65, 0), g(65, 1.05), color=WRONG, width=1.5, dash="dashed")
    words(c, g(65, 0)[0], 4.8, "label: 65", WRONG)
    for y, t, u in ((0.72, "one reading", 3.2), (0.28, "mean of four", 1.6)):
        c.segment(g(70 - 3 * u, y), g(70 + 3 * u, y), color=ANALYTE, width=0.9)
        a, b = g(70 - u, y), g(70 + u, y)
        rect(c, a[0], a[1] - 0.09, b[0], b[1] + 0.09, ANALYTE, ANALYTE, 0.5)
        c.circle(g(70, y), 0.15, fill="white", color=ANALYTE, width=1.6, layer=4)
        words(c, 3.3, g(0, y)[1], t, pos="left")
