"""A1, Chapter 3, fig:std-old-iodine. Six standardisations of one solution of iodine, one a week."""

from _a1_03 import STRUT, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

WEEKS = (50.12, 49.96, 49.83, 49.62, 49.49, 49.30)


@figure("a1-03-problem-old-iodine", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="Concentration in millimole per litre against weeks. Six points fall nearly on a straight line: 50.12, 49.96, 49.83, 49.62, 49.49 and 49.30.")
def iodine(c):
    page(c, FULL, 2.2)
    f = ph.Frame(c, (0, 5.4), (49.2, 50.2), box=(1.9, 1.05, 12.6, 4.85))
    f.axes("", "", "", "", xticks=(0, 1, 2, 3, 4, 5), yticks=(49.2, 49.4, 49.6, 49.8, 50.0, 50.2), yticklabels=("49.2", "49.4", "49.6", "49.8", "50.0", "50.2"), grid=True)
    for k, y in enumerate(WEEKS):
        c.circle(f(k, y), 0.11, n=26, fill="ink", color="ink")
    c.text((2.05, 5.15), STRUT + "iodine, mmol/L", pos="right", color="mutedtext")
    c.text((12.6, 0.3), STRUT + "weeks", pos="left", color="mutedtext")
