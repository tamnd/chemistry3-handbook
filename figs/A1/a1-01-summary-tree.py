"""A1, Chapter 1, fig:qst-summary. Four questions before the balance, and what to do when the answer is no."""

from _a1 import ANALYTE, RIGHT, TITRANT, page
from _a1_ideas import box, link

from chb.figlib import FULL, figure

STEPS = ((("Is there an analyte,", "a limit, a decision?"), ("ask the person", "again")), (("Has each grain", "the same chance?"), ("another plan:", "place, hour")),
         (("Are there enough", "rare grains in it?"), ("more grains,", "or a mill")), (("Is the scatter", "small enough?"), ("work on the", "larger scatter")))


@figure("a1-01-summary-tree", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="Four questions in a row with arrows for yes. Is there an analyte, a limit, a decision? Has each grain the same chance? Are there enough rare grains in it? Is the "
            "scatter small enough? Below each is what to do for no: ask the person again; another plan; more grains or a mill; work on the larger scatter. "
            "After the last yes stands: now weigh.")
def summary(c):
    page(c, FULL, 2.1)
    last = None
    for k, (asks, helps) in enumerate(STEPS):
        x = 1.55 + 3.42 * k
        q = box(c, x, 3.1, 2.8, 1.15, asks, colour=ANALYTE, strong=True)
        h = box(c, x, 0.75, 2.5, 1.15, helps, colour=TITRANT)
        link(c, q, h, "no", side=1)
        if last:
            link(c, last, q)
        last = q
    link(c, last, box(c, 11.81, 4.78, 2.4, 0.7, "now weigh", colour=RIGHT, strong=True), "yes", side=-1)
