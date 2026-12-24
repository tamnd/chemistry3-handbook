"""I2, Chapter 1, fig:wer-check-which. Four experiments and what the two theories foretell."""

from _i2_01 import f, page

from chb.figlib import FULL, figure
from chb.figlib import table as tb


@figure("i2-01-check-which-experiment", size=(FULL, 1.8), aspect="auto", kind="story",
        alt="A table of four experiments. A: silver nitrate with the purple chloride; chain 2 free, bracket 2 free. B: the needle with the yellow "
            "bromide; 4 ions and 4 ions. C: the needle with PtCl4.2NH3, at once; chain 2 or 3 ions, bracket none. D: the needle with the green "
            "bromide, read after a night; chain 2 ions, bracket 2 ions.")
def check_which_experiment(c):
    page(c, FULL, 1.8)
    rows = [["A", "silver nitrate, purple salt " + f("CoCl3.5NH3"), "2 free", "2 free"],
            ["B", "needle, yellow bromide " + f("CoBr3.6NH3"), "4 ions", "4 ions"],
            ["C", "needle, " + f("PtCl4.2NH3") + ", at once", "2 or 3 ions", "no ions"],
            ["D", "needle, green bromide " + f("CoBr3.4NH3") + ", after a night", "2 ions", "2 ions"]]
    tb.Table(c, rows, head=["", "experiment", "the chain", "the bracket"], height=0.8, widths=[0.9, 7.6, 2.3, 2.3], at=(0.15, 4.3),
             align=["center", "left", "center", "center"])
