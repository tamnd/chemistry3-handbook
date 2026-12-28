"""Q2, Chapter 3, fig:bas-check-ethanol. A table with empty places for the check question."""
from _q2_03 import FULL, figure, page, printed


@figure("q2-03-check-count-for-ethanol", size=(FULL * 0.95, 1.6), kind="drawing",
        alt="A table of the functions of ethanol with empty places. STO-3G: 15 on the three heavy atoms, empty on the six hydrogens, 21 together. 6-31G*: empty, 12, empty. cc-pVDZ: 42, empty, empty. cc-pVTZ: empty, 84, empty.")
def ethanol(c):
    page(c, FULL * 0.95, 1.6)
    body = [("STO-3G", "15", "?", "21"), ("6-31G*", "?", "12", "?"), ("cc-pVDZ", "42", "?", "?"), ("cc-pVTZ", "?", "84", "?")]
    printed(c, 0.1, 3.9, (2.4, 3.8, 3.8, 2.4), ("set", "on 2 C and 1 O", "on 6 H", "together"), body, step=0.72)
