"""F2, Chapter 2, fig:lbl-sheet-page-one. The top of a safety data sheet, drawn for the book. The supplier is not a real one."""

from _f2_label import SAY, card, left, number, pictures

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-02-sheet-page-one", size=(FULL, 3.2), kind="drawing",
        alt="The top of page 1 of 11 of a safety data sheet. Mark 1: the name, acetone, 99.5 %. Mark 2: the date, revised on 12 March 2026. Mark 3: the "
            "telephone number for an emergency. Mark 4: Section 2 with the flame, the exclamation mark, the word Danger and the sentences H225, H319 "
            "and H336.")
def page_one(c):
    c.view(0, 13.4, 0, 8.1)
    c.path([(0.6, 0.1), (0.6, 8.0), (12.9, 8.0), (12.9, 0.1)], fill="white", width=1.0)
    left(c, 1.1, 7.5, "SAFETY DATA SHEET", size="normalsize")
    left(c, 7.0, 7.5, "Revised: 12 March 2026", size="small")
    left(c, 10.65, 7.5, "page 1 of 11", size="footnotesize")
    c.segment((1.1, 7.1), (12.4, 7.1), width=0.6)
    left(c, 1.1, 6.7, "1. Name and supplier", size="normalsize")
    for y, a, b in ((6.1, "Product", r"Acetone, 99.5 \%, CAS 67-64-1"), (5.55, "Use", "solvent for laboratories; not for the skin"),
                    (5.0, "Supplier", "Blue Door Laboratory Supply, 1 Example Street"), (4.45, "Emergency", "the telephone number, day and night")):
        left(c, 1.5, y, a, color="muted")
        left(c, 3.9, y, b)
    c.segment((1.1, 3.95), (12.4, 3.95), width=0.6)
    left(c, 1.1, 3.55, "2. Hazards", size="normalsize")
    pictures(c, 1.35, 2.0, 0.95, ["GHS02", "GHS07"])
    left(c, 6.0, 2.75, "Danger", size="large")
    for i, k in enumerate(("H225", "H319", "H336")):
        left(c, 6.0, 2.05 - 0.5 * i, k, color="muted")
        left(c, 7.1, 2.05 - 0.5 * i, SAY[k])
    for p, n in (((0.6, 6.1), 1), ((6.7, 7.5), 2), ((0.6, 4.45), 3), ((0.6, 3.55), 4)):
        number(c, p, n)
