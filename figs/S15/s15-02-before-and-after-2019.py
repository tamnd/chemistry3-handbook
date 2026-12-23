"""S15, Chapter 2, fig:doz-before-and-after-2019. What was fixed and what was measured."""

from _s15 import MARK, page, table

from chb.figlib import FULL, figure


@figure("s15-02-before-and-after-2019", size=(FULL, 1.9), kind="drawing",
        alt="A table with two columns. Before 20 May 2019 the mass of one mole of carbon-12 was fixed, exactly 12 g, and the number of atoms in it was measured. Since then the number is fixed, "
            "exactly 6.02214076 times ten to the 23, and the mass of one mole of carbon-12 is measured, 12 g as far as any balance can tell.")
def swap(c):
    page(c, FULL, 1.9)
    table(c, 0.05, 4.75, (3.3, 4.6, 5.4),
          [("the number", "measured", "fixed by agreement"), ("", r"$6.022\,14\ldots \times 10^{23}$", r"$6.022\,140\,76 \times 10^{23}$"),
           ("a mole of carbon-12", "fixed by agreement", "measured"), ("", "exactly 12 g", "12 g, as far as we can tell")],
          heads=("", "before 20 May 2019", "since 20 May 2019"), high=0.95, head=0.8, colours=(MARK, MARK, None, None))
