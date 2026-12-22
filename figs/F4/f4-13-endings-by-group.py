"""F4, Chapter 13, fig:wor-endings. The ending of the name of a new element by its column, after koppenol2016."""

from _f4_world import COUNT, MINUS, PLUS, pale

from chb.figlib import FULL, figure
from chb.figlib import elements as el
from chb.figlib.ptable import cell, group, ptable

HUE = {**dict.fromkeys(range(1, 17), PLUS), 17: COUNT, 18: MINUS}


@figure("f4-13-endings-by-group", size=(FULL, 2.6), kind="periodic-table",
        alt="The periodic table with three colours. Columns 1 to 16 and the two rows below: new names end in -ium. Column 17: -ine. "
            "Column 18: -on.")
def endings_by_group(c):
    ptable(c, colours={s: pale(HUE[group(s) or 3], 0.82) for s in el.SYMBOLS})
    x, y = cell("Ti")
    c.text((x + 3.0, -1.0), "columns 1 to 16: \\emph{-ium}", color=PLUS)
    c.text((x + 3.0, -1.95), "column 17: \\emph{-ine}", color=COUNT)
    c.text((x + 3.0, -2.9), "column 18: \\emph{-on}", color=MINUS)
