"""P4, Chapter 4, fig:ste-opening. A page of a notebook: two N2O5 crash, and five molecules leave."""

from _p4_04 import BACK, FULL, USED, ce, mol, page, pt, tint, to

from chb.figlib import figure


@figure("p4-04-opening-pupils-drawing", size=(FULL, 2.2), kind="particles",
        alt="A page with blue lines and a red margin. Two molecules of N2O5 fly at each other and meet in a star. Four molecules of "
            "NO2 and one of O2 fly away. Under it stands the equation, and then the question: How do you know? The line after the "
            "question is empty.")
def notebook(c):
    page(c, FULL, 2.2)
    pt.conserved({"N2O5": 2}, {"NO2": 4, "O2": 1})
    c.path([(0.1, 0.1), (13.3, 0.1), (13.3, 5.5), (0.1, 5.5)], closed=True, width=0.7, color="muted")
    for i in range(9):
        c.segment((0.1, 0.55 + 0.56 * i), (13.3, 0.55 + 0.56 * i), color=tint(USED, 0.72), width=0.4)
    c.segment((1.1, 0.1), (1.1, 5.5), color=tint(BACK, 0.45), width=0.7)
    mol(c, 2.4, 3.95, "N2O5", 0.23, 8)
    mol(c, 5.6, 3.95, "N2O5", 0.23, -8)
    to(c, 3.35, 3.85, 3.95)
    to(c, 4.65, 4.15, 3.95)
    c.text((4.0, 4.8), "crash!", pos="center", color=BACK)
    to(c, 6.75, 7.75, 3.95)
    for x, y, a in ((8.75, 4.7, 20), (10.3, 4.95, -15), (8.8, 3.1, 160), (12.2, 4.6, 40)):
        mol(c, x, y, "NO2", 0.23, a)
    mol(c, 10.9, 3.4, "O2", 0.23, 25)
    c.label((6.9, 2.05), ce("2N2O5 -> 4NO2 + O2"), pos="center")
    c.text((1.4, 0.83), "How do you know?", pos="right", gap=0, color=BACK)
    c.segment((4.6, 0.62), (12.9, 0.62), color=BACK, width=0.6, dash="dashed")
