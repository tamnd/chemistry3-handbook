"""F2, Chapter 2, fig:lbl-old-sheet. An old paper that calls itself a data sheet. Not a real one."""

from _f2_label import left

from chb.figlib import WIDE, figure

COLOURS = "real"


@figure("f2-02-old-sheet", size=(WIDE, 2.5), kind="drawing",
        alt="A yellow sheet of paper with a torn corner. Safety data sheet, acetone. Date: June 2003. 1 Name: acetone. 2 Supplier: empty. 3 Danger: burns "
            "easily, may be dangerous. 4 Fire: extinguisher. 5 Health: empty. 6 Storage: cool. 7 Transport: see bottle. End of the sheet.")
def old(c):
    c.view(0, 10.7, 0, 6.3)
    c.path([(0.6, 0.1), (0.6, 6.2), (9.2, 6.2), (9.55, 5.8), (9.75, 5.75), (10.1, 5.3), (10.1, 0.1)], closed=True, fill="#F4EACB", color="#A08C50", width=1.0)
    left(c, 1.1, 5.7, "SAFETY DATA SHEET", size="normalsize")
    left(c, 6.6, 5.7, "June 2003")
    c.segment((1.1, 5.3), (9.6, 5.3), width=0.6)
    for i, (a, b) in enumerate((("1. Name", "acetone"), ("2. Supplier", ""), ("3. Danger", "burns easily, may be dangerous"), ("4. Fire", "extinguisher"),
                                ("5. Health", ""), ("6. Storage", "cool"), ("7. Transport", "see bottle"))):
        y = 4.85 - 0.6 * i
        left(c, 1.1, y, a)
        left(c, 4.2, y, b)
        if not b:
            c.segment((4.2, y - 0.15), (9.4, y - 0.15), color="muted", width=0.5, dash="dotted")
    left(c, 1.1, 0.5, "End of the sheet", color="muted")
