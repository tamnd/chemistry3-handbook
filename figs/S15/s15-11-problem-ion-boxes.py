"""S15, Chapter 11, fig:bur-problem-ion-boxes. Eight units of HCl, and two empty boxes for the reader."""

from _s15 import page
from _s15_11 import ion_box

from chb.figlib import FULL, figure


@figure("s15-11-problem-ion-boxes", size=(FULL, 2.3), kind="particles",
        alt="Three boxes. The first one, at the start, has eight hydrogen ions with the sign plus and eight chloride ions. The second one, after four units of NaOH, and the third one, at the end, are empty.")
def f(c):
    page(c, FULL, 2.3)
    things = ["H+", "Cl-"] * 2 + ["Cl-", "H+"] * 2
    for x, t, name in ((0.1, things * 2, "at the start"), (4.6, [], "after 4 units of NaOH"), (9.1, [], "at the end")):
        ion_box(c, x, 0.75, 4.25, 4.9, t, 4, name, dy=1.1)
