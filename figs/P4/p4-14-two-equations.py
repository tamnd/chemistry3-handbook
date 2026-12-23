"""P4, Chapter 14, fig:osc-two-equations. A feeds X, X feeds Y, and Y goes away."""

from _p4_14 import BRAKE, FORMED, FORWARD, FULL, HIDDEN, USED, ball, page

from chb.figlib import figure


@figure("p4-14-two-equations", size=(FULL, 1.9), kind="mechanism",
        alt="Four balls in a row: A, X, Y and P, with arrows from one to the next. A bent arrow over X leads back to X and says that X makes more X from "
            "A. A bent arrow over Y leads back to Y and says that Y makes more Y from X. The last arrow, from Y to P, is plain.")
def row(c):
    page(c, FULL, 1.9)
    y = 1.75
    for x, w, colour in ((1.0, "A", USED), (4.8, "X", HIDDEN), (8.6, "Y", BRAKE), (12.4, "P", FORMED)):
        ball(c, x, y, "\\mathrm{" + w + "}", colour, 0.45)
    for x, k in ((1.65, "k_1"), (5.45, "k_2"), (9.25, "k_3")):
        c.path([(x, y), (x + 2.5, y)], width=1.4, color=FORWARD, arrow="->")
        c.label((x + 1.25, y + 0.32), k, pos="center", color=FORWARD)
    for x, colour, words in ((4.8, HIDDEN, "X makes X from A"), (8.6, BRAKE, "Y makes Y from X")):
        c.path([(x - 0.3, y + 0.6), (x - 0.65, y + 1.3), (x, y + 1.7), (x + 0.65, y + 1.3), (x + 0.3, y + 0.6)], color=colour, width=1.1,
               arrow="->", smooth=True)
        c.text((x, y + 2.15), words, pos="center", color=colour)
    for x, words in ((1.0, "fuel"), (4.8, "grazes on A"), (8.6, "hunts X"), (12.4, "goes away")):
        c.text((x, y - 0.95), words, pos="center", color="muted")
