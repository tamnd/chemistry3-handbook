"""B3, Chapter 2, fig:dhm-check-add. The helices of CTTTGC and CTCTAC, two pieces of the gene of insulin."""

from _b3 import page
from _b3_01 import words
from _b3_numbers import gene, other
from _b3_strand import APART, duplex
from chb.figlib import FULL, figure


@figure("b3-02-check-add-the-steps", size=(FULL, 1.5), aspect="auto", kind="drawing",
        alt="Two short helices. P has the upper strand C T T T G C, and Q has C T C T A C. Under each letter stands its partner.")
def add_the_steps(c):
    page(c, FULL, 1.5)
    for name, letters, x in (("P", "CTTTGC", 1.75), ("Q", "CTCTAC", 8.6)):
        if letters not in gene() and other(letters) not in gene():
            raise ValueError(f"{letters} is not in the gene")
        duplex(c, x, 0.9, letters)
        words(c, x + 1.75, 0.9 + APART + 0.6, rf"\textbf{{{name}}}")
