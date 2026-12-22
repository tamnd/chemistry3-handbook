"""F1, Papers, fig:f1-squared-paper. Squared paper, 13 by 8.5 squares of one centimetre with fine lines of two millimetres."""

from chb.figlib import FULL, figure

ALT = "Empty squared paper. Fine lines make small squares, and each fifth line is darker."


@figure("f1-00-squared-paper", size=(FULL, 3.55), aspect="equal", kind="graph", alt=ALT)
def paper(c):
    wide, high = 65, 42
    for k in range(wide + 1):
        c.segment((k / 5, 0), (k / 5, high / 5), color="muted" if k % 5 == 0 else "light", width=0.6 if k % 5 == 0 else 0.3)
    for k in range(high + 1):
        c.segment((0, k / 5), (wide / 5, k / 5), color="muted" if k % 5 == 0 else "light", width=0.6 if k % 5 == 0 else 0.3)
