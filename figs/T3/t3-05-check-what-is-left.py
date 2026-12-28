"""T3, Chapter 5, fig:cbr-check-left. Four cards with formulas of reagents."""

from _t3 import GREY, box, page

from chb.figlib import figure


@figure("t3-05-check-what-is-left", size=(5.3, 1.25), kind="story",
     alt="Four cards side by side with the formulas NaBH4, H2O2, MnO2 and H2.")
def cards(c):
    page(c, 5.3, 1.25)
    for i, (f, t) in enumerate((("NaBH₄", "gives hydrogen"), ("H₂O₂", "takes electrons"), ("MnO₂", "takes electrons"), ("H₂", "gives hydrogen"))):
        box(c, 1.85 + 3.25 * i, 1.58, 2.9, 2.2, [f, t], GREY, line=0.7)
