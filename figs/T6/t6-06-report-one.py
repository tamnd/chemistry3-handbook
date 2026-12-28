"""T6, Chapter 6, fig:rwy-report-one. The six layers in the report on T2 Laboratories."""

from _t6 import page
from _t6_06 import report

from chb.figlib import FULL, figure


@figure("t6-06-report-one", size=(FULL, 2.55), kind="drawing",
        alt="Six rows, one for each layer. Know the danger: missing, not recognised. Small amount, slow feed: the report does not "
            "say. Cooling with a second source: too small, no second source. Alarm and watch: the report does not say. A way out "
            "for the pressure: too small for a runaway. People outside who know: the report does not say.")
def views(c):
    page(c, FULL, 2.55)
    report(c, "T2 Laboratories", ("not recognised", "", "no second source", "", "for a runaway", ""), y0=0.75, step=0.95)
