"""F2, Chapter 10, fig:mel-problem-notebook. A line of a notebook that says next to nothing."""

from _f2_10 import page

from chb.figlib import WIDE, figure


@figure("f2-10-problem-notebook-line", size=(WIDE, 1.7), kind="drawing",
        alt="A page of a notebook with two lines: benzoic acid, 2nd crystals; mp ok.")
def line(c):
    c.view(-0.2, 12.2, -0.2, 4.4)
    page(c, ["benzoic acid, 2nd crystals", "mp ok"], w=12.0, h=4.2)
