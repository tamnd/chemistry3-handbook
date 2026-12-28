"""T6, Chapter 6, fig:rwy-report-three. The six layers in the sheet on Flixborough."""

from _t6 import page
from _t6_06 import report

from chb.figlib import FULL, figure


@figure("t6-06-report-three", size=(FULL, 2.55), kind="drawing",
        alt="Six rows, one for each layer. Know the danger: missing, a change without a calculation. Small amount: missing, far "
            "more than allowed. For cooling, alarm, the way out for the pressure and the people outside the report does not say.")
def views(c):
    page(c, FULL, 2.55)
    report(c, "Flixborough", ("a change, no test", "more than allowed", "", "", "", ""), y0=0.75, step=0.95)
