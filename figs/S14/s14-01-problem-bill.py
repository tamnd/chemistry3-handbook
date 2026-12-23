"""S14, Chapter 1, fig:tie-problem-bill. The bill of H2 + F2 with a gap."""

from _s14_01 import page
from _s14_01_bill import bill

from chb.figlib import WIDE, figure


@figure("s14-01-problem-bill", size=(WIDE, 1.95), kind="energy-profile",
        alt="A bill as steps. From H2 and F2 one step goes up by 6.17 eV. One long step goes down for two H-F bonds, and a question mark stands beside it. "
            "The end lies 5.67 eV below the start.")
def gap(c):
    page(c, WIDE, 1.95)
    bill(c, "-\\,?", r"\text{one H--F: ?}")
