"""A3, Chapter 14: check which is purer."""

from _a3_14 import ANALYTE, GREY, PURE, Graph, hill, model, page, words
from chb.figlib import FULL, figure


@figure("a3-14-check-which-is-purer", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Three panels with a hill on the same axes. A is high and narrow. B is low, begins early and leans to the left, and it "
            "ends a little earlier. C ends at the same place as A and has the same shape, and it is about half as high.")
def check_which_is_purer(c):
    page(c, FULL, 2.4)
    for k, (t, x, f) in enumerate((("A", 0.004, 1), ("B", 0.02, 1), ("C", 0.004, 0.55))):
        g = Graph(c, (386, 396.5), (0, 3.9), (0.4 + 4.4 * k, 1.2, 3.9, 3.7), [388, 392, 396], [], "temperature, K", "")
        c.path([g(u, f * v) for u, v in hill(x, 386)], color=ANALYTE, width=1.7)
        words(c, 0.75 + 4.4 * k, 4.65, t)
        c.segment(g(PURE, 0), g(PURE, 3.9), color=GREY, width=0.7, dash="dotted")
    words(c, 0.4, 5.55, "heat for one degree", pos="right")
    model(c, 13.3, 5.55)
