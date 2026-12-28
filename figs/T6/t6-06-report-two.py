"""T6, Chapter 6, fig:rwy-report-two. The six layers in the sheet on Seveso."""

from _t6 import page
from _t6_06 import report

from chb.figlib import FULL, figure


@figure("t6-06-report-two", size=(FULL, 2.55), kind="drawing",
        alt="Six rows, one for each layer. Know the danger: too small, known but not used. Small amount, slow feed: the report does "
            "not say. Cooling with a second source: too small, it had to be started by hand. Alarm and watch: missing. A way out "
            "for the pressure: there, but it led to the open air. People outside who know: missing.")
def views(c):
    page(c, FULL, 2.55)
    report(c, "Seveso", ("known, not used", "", "started by hand", "no alarm, no watch", "it led outdoors", "no one had told"), y0=0.75, step=0.95)
