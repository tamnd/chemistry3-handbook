"""T3, Chapter 9, fig:dlt-check-four-fields. The four fields of the test of this chapter, filled with the thousand molecules: 80
right alarms and 20 misses among the harmful, 180 false alarms and 720 right clears among the harmless. The right cells carry a
hook, the wrong cells a cross. Invented round numbers."""

from _t3 import page, says, words
from _t3_09 import four_fields
from chb.figlib import figure


@figure("t3-09-check-four-fields", size=(5.3, 3.0), kind="drawing",
        alt="A two-by-two table. Columns: harmful, not. Rows: said harmful, said not. Top left, truly harmful and caught: 80, a "
            "hook. Top right, harmless but wrongly flagged: 180, a cross. Bottom left, harmful but missed: 20, a cross. Bottom "
            "right, harmless and cleared: 720, a hook. Invented round numbers.")
def fields(c):
    page(c, 5.3, 3.0)
    four_fields(c, 4.6, 1.8, ("harmful", "not", "said harmful", "said not"),
                counts=(720, 180, 20, 80), cell=1.8)
    words(c, 11.0, 4.0, ["hook: right", "cross: wrong"], colour="ink", pos="right", size="small")
    says(c, 13.2, 0.4, "invented round numbers for the thousand molecules")
