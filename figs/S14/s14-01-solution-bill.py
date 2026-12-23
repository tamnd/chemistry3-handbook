"""S14, Chapter 1, fig:tie-solution-bill. The bill of H2 + F2 filled in."""

from _s14_01 import page
from _s14_01_bill import bill

from chb.figlib import WIDE, figure


@figure("s14-01-solution-bill", size=(WIDE, 1.95), kind="energy-profile",
        alt="The bill with its gap filled. From H2 and F2 the step goes up by 6.17 eV and then down by 11.84 eV for two H-F bonds, so one costs 5.92 eV. "
            "The end lies 5.67 eV below the start.")
def filled(c):
    page(c, WIDE, 1.95)
    bill(c, "-11.84", r"\text{one H--F: 5.92}")
