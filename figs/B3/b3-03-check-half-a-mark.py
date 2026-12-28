"""B3, Chapter 3, fig:pkg-check-half. Four pieces of four pairs with marks; all four texts stand in the gene of insulin."""

from _b3 import page
from _b3_01 import panel, words
from _b3_03 import pair_marks
from chb.figlib import FULL, figure
from _b3_numbers import gene

FOUR = (("A", "ACGC", (1,), (2,)), ("B", "GCGG", (1,), ()), ("C", "CCGA", (), ()), ("D", "ACAG", (1,), ()))


@figure("b3-03-check-half-a-mark", size=(FULL, 1.35), aspect="auto", kind="drawing",
        alt="Four short double strands. A has the letters ACGC with a dot on the C before G on both strands. B has GCGG with a dot on the upper strand only. C has CCGA without a dot. D has ACAG with a dot on the upper C, which stands before an A.")
def half(c):
    page(c, FULL, 1.35)
    for k, (name, text, up, down) in enumerate(FOUR):
        if text not in gene():
            raise ValueError(text)
        x = 0.1 + 3.35 * k
        panel(c, x, 0.1, x + 3.2, 3.3)
        words(c, x + 0.35, 2.95, rf"\textbf{{{name}}}")
        pair_marks(c, x + 1.7, 1.6, text, up, down, "tb")
