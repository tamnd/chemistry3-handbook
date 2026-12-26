"""I2, Chapter 3, fig:cis-check-prove. Three claims about an ion without carbon that has two hands."""

from _i2_03 import page

from chb.figlib import FULL, figure
from chb.figlib import table as tb


@figure("i2-03-check-what-does-it-prove", size=(FULL, 1.9), aspect="auto", kind="structure",
        alt="A table with three claims and an empty column. One: every complex with six neighbours has hands. Two: hands do not need carbon. Three: the middle "
            "cobalt has six oxygen neighbours, nearly at the corners of an octahedron.")
def check_what_does_it_prove(c):
    page(c, FULL, 1.9)
    tb.Table(c, [["1", "Every complex with six neighbours has two hands.", ""], ["2", "Hands do not need carbon.", ""],
                 ["3", "The middle cobalt has six O, nearly at the corners of an octahedron.", ""]],
             head=["", "claim", "does it follow?"], height=1.07, widths=[0.8, 9.4, 2.9], at=(0.12, 4.57), align=["center", "left", "center"])
