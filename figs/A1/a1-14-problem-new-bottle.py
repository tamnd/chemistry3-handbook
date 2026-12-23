"""A1, Chapter 14, fig:qua-new-bottle. A control sample of 50.0 mg/L chloride on 24 days, with limits from the first ten. The numbers are invented."""

from _a1_14 import NEW_BOTTLE, new_bottle_chart, page

from chb.figlib import FULL, figure


@figure("a1-14-problem-new-bottle", size=(FULL, 2.15), aspect="auto", kind="graph",
        alt="A chart of 24 days with the middle at 50.0 and the limits at 49.1 and 51.0 milligram in a litre. The first twelve points lie around the middle, the next twelve between 50.6 and 51.6, many of them above the upper limit.")
def bottle(c):
    page(c, FULL, 2.15)
    new_bottle_chart(c).points(NEW_BOTTLE, r=0.09)
