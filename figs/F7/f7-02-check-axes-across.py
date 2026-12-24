"""F7, Chapter 2, fig:knd-check-across. Two molecules for the check, with the main axis only."""

from _f7 import page
from _f7_02 import ethane, read, show

from chb.figlib import WIDE, figure


@figure("f7-02-check-axes-across", size=(WIDE, 2.2), kind="molecule-3d",
        alt="Left: flat xenon tetrafluoride with its upright axis of order 4. Right: staggered ethane with its upright axis of order 3. No axis across is drawn.")
def two(c):
    page(c, WIDE, 2.2)
    show(c, read("xenon-tetrafluoride"), (22, 24, 0.85, (2.75, 2.9)), [("a", (0, 1, 0), 4, 1.9)])
    show(c, ethane(60), (38, 18, 0.95, (8.05, 2.9)), [("a", (0, 1, 0), 3, 1.75)])
    c.segment((5.4, 0.3), (5.4, 5.4), color="light", width=0.7)
    c.text((2.75, 0.35), "xenon tetrafluoride", size="footnotesize")
    c.text((8.05, 0.35), "ethane, staggered", size="footnotesize")
